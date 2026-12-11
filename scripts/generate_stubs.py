"""
Script to generate Python type stubs for neqsim Java classes using stubgenj.

This enables IDE autocompletion and type checking for the neqsim Java library
accessed via JPype.

The Java package 'neqsim' is exposed as 'jneqsim' in Python to avoid naming
conflicts with the Python 'neqsim' package. The stubs are generated accordingly.

Usage:
    python scripts/generate_stubs.py

The stubs will be generated in src/jneqsim-stubs, with long package paths
relocated to short internal modules for Windows compatibility.
"""

import ast
import hashlib
import io
import re
import shutil
import sys
import tokenize
from pathlib import Path

MAX_STUB_PATH_LENGTH = 80

# Add src to path
src_path = Path(__file__).parent.parent / "src"
sys.path.insert(0, str(src_path))


def rename_package_in_stubs(stubs_dir: Path, old_name: str, new_name: str):
    """
    Rename all references from old_name to new_name in stub files.
    This handles the neqsim -> jneqsim renaming to avoid conflicts
    with the Python neqsim package.
    """
    for pyi_file in stubs_dir.rglob("*.pyi"):
        content = pyi_file.read_text(encoding="utf-8")

        # Replace import statements and type references
        # Match 'neqsim.' but not 'jneqsim.' (negative lookbehind)
        new_content = re.sub(rf"(?<!j){old_name}\.", f"{new_name}.", content)

        if new_content != content:
            pyi_file.write_text(new_content, encoding="utf-8")


def sanitize_python_local_references(stubs_dir: Path):
    """Remove Python mixin implementation details from generated Java stubs.

    Rich notebook display is registered through local Python mixin classes such
    as ``register.<locals>._StreamDisplay``. JPype exposes those runtime bases
    to stubgenj, but their qualified names are not valid Python syntax and must
    not be written to ``.pyi`` files.

    Args:
        stubs_dir: Directory containing generated stub files.
    """
    local_type = r"register\.<locals>\.[A-Za-z_][A-Za-z0-9_]*"
    local_import = rf"^from [A-Za-z0-9_.]+ import {local_type}\n"

    for pyi_file in stubs_dir.rglob("*.pyi"):
        content = pyi_file.read_text(encoding="utf-8")
        new_content = re.sub(local_import, "", content, flags=re.MULTILINE)
        new_content = re.sub(rf",\s*{local_type}", "", new_content)
        new_content = re.sub(rf"{local_type},\s*", "", new_content)
        new_content = re.sub(local_type, "typing.Protocol", new_content)
        # Fix stubgenj string-subscript forward references like 'Class'[T] -> 'Class[T]'
        new_content = re.sub(
            r"'([A-Za-z0-9_.]+)'\[([^\]]+)\]", r"'\1[\2]'", new_content
        )
        new_content = (
            "\n".join(line.rstrip() for line in new_content.splitlines()).rstrip()
            + "\n"
        )

        if new_content != content:
            pyi_file.write_text(new_content, encoding="utf-8")


def compact_stub_paths(stubs_dir: Path) -> None:
    """Relocate long Java stub paths, preserving chained package access.

    Paths are limited to 80 characters relative to site-packages, leaving room
    for Windows user-site prefixes under MAX_PATH. Relocated packages are
    reexported by their parents; direct imports of their old paths are not
    supported by type checkers. Runtime JPype packages are unaffected.
    """
    files = {
        ".".join(("jneqsim", *path.relative_to(stubs_dir).parts[:-1])): path
        for path in sorted(stubs_dir.rglob("__init__.pyi"))
    }
    relocated = {
        name: f"jneqsim._p_{hashlib.sha256(name.encode()).hexdigest()[:12]}"
        for name, path in files.items()
        if len((Path("jneqsim-stubs") / path.relative_to(stubs_dir)).as_posix())
        > MAX_STUB_PATH_LENGTH
    }
    if not relocated:
        return

    destinations = {
        name: stubs_dir / f"{short_name.rsplit('.', 1)[1]}.pyi"
        for name, short_name in relocated.items()
    }
    if len(set(destinations.values())) != len(destinations) or any(
        path.exists() for path in destinations.values()
    ):
        raise ValueError("Compacted stub module names collide with existing files")

    def replace_reference(match: re.Match[str]) -> str:
        parts = match.group().split(".")
        for length in range(len(parts), 1, -1):
            name = ".".join(parts[:length])
            if name in relocated:
                return ".".join((relocated[name], *parts[length:]))
        return match.group()

    reference = re.compile(r"\bjneqsim(?:\.[A-Za-z_]\w*)+")
    for name, path in files.items():
        content = path.read_text(encoding="utf-8")
        exports = []
        for child in files:
            parent, _, attribute = child.rpartition(".")
            if parent == name and (
                child in relocated
                or any(moved.startswith(child + ".") for moved in relocated)
            ):
                short_name = relocated.get(child, child)
                import_parent, _, import_name = short_name.rpartition(".")
                content, count = re.subn(
                    rf"^import {re.escape(child)}$",
                    f"from {import_parent} import {import_name} as {attribute}\n"
                    f"import {short_name}",
                    content,
                    flags=re.MULTILINE,
                )
                if count and child in relocated:
                    exports.append(attribute)

        # Rewrite code and forward annotations, not Java names in docstrings.
        lines = content.splitlines(keepends=True)
        offsets = [0]
        for line in lines:
            offsets.append(offsets[-1] + len(line))
        edits = []
        tokens = list(tokenize.generate_tokens(io.StringIO(content).readline))
        for token in tokens:
            if token.type == tokenize.NAME and token.string == "jneqsim":
                start = offsets[token.start[0] - 1] + token.start[1]
                match = reference.match(content, start)
                if match:
                    edits.append((start, match.end(), replace_reference(match)))
            elif token.type == tokenize.STRING:
                value = ast.literal_eval(token.string)
                if isinstance(value, str) and reference.fullmatch(value):
                    start = offsets[token.start[0] - 1] + token.start[1]
                    end = offsets[token.end[0] - 1] + token.end[1]
                    edits.append(
                        (start, end, repr(reference.sub(replace_reference, value)))
                    )
        for start, end, replacement in reversed(edits):
            content = content[:start] + replacement + content[end:]

        if exports:
            # Mypy requires __all__ for differently named module reexports.
            tree = ast.parse(content)
            exports.extend(
                child.rsplit(".", 1)[1]
                for child in files
                if child.rpartition(".")[0] == name
            )
            exports.extend(
                node.name
                for node in tree.body
                if isinstance(
                    node, (ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)
                )
            )
            for node in tree.body:
                targets = (
                    node.targets
                    if isinstance(node, ast.Assign)
                    else [node.target] if isinstance(node, ast.AnnAssign) else []
                )
                exports.extend(
                    target.id for target in targets if isinstance(target, ast.Name)
                )
            content += f"\n__all__ = {sorted(set(exports))!r}\n"
        destination = destinations.get(name, path)
        if destination != path or content != path.read_text(encoding="utf-8"):
            destination.write_text(content, encoding="utf-8")

    for name in destinations:
        files[name].unlink()
    for directory in sorted(stubs_dir.rglob("*"), reverse=True):
        if directory.is_dir() and not any(directory.iterdir()):
            directory.rmdir()


def generate_stubs():
    """Generate type stubs for neqsim Java classes."""
    import jpype
    import jpype.imports  # Enable Java imports
    import stubgenj

    # Start JVM if not already started
    if not jpype.isJVMStarted():
        # Import neqsim to start JVM with correct classpath
        import neqsim  # noqa: F401

    # Import the neqsim Java package to get JPackage reference
    from neqsim.neqsimpython import jneqsim

    # Temporary output directory (stubgenj will create 'neqsim-stubs')
    temp_output_dir = src_path / "temp-stubs"
    if temp_output_dir.exists():
        shutil.rmtree(temp_output_dir)
    temp_output_dir.mkdir(exist_ok=True)

    print("Generating stubs...")

    # Generate stubs for the neqsim package (pass JPackage objects)
    stubgenj.generateJavaStubs(
        parentPackages=[jneqsim],  # The neqsim JPackage
        useStubsSuffix=True,  # Creates neqsim-stubs folder structure
        outputDir=str(temp_output_dir),
        jpypeJPackageStubs=True,  # Include jpype stubs
        includeJavadoc=True,  # Include javadoc in stubs
    )

    # Rename neqsim -> jneqsim in all stub files to avoid conflict
    # with Python neqsim package
    neqsim_stubs = temp_output_dir / "neqsim-stubs"
    if neqsim_stubs.exists():
        print("Renaming 'neqsim' -> 'jneqsim' in stubs to avoid naming conflict...")
        rename_package_in_stubs(temp_output_dir, "neqsim", "jneqsim")
        sanitize_python_local_references(temp_output_dir)
        compact_stub_paths(neqsim_stubs)

        # Clean up existing jneqsim-stubs output
        jneqsim_stubs_out = src_path / "jneqsim-stubs"
        if jneqsim_stubs_out.exists():
            shutil.rmtree(jneqsim_stubs_out)

        # Move jpype-stubs as-is (it's at temp_output_dir/jpype-stubs)
        jpype_stubs = temp_output_dir / "jpype-stubs"
        if jpype_stubs.exists():
            jpype_stubs_out = src_path / "jpype-stubs"
            if jpype_stubs_out.exists():
                shutil.rmtree(jpype_stubs_out)
            shutil.move(str(jpype_stubs), str(jpype_stubs_out))

        # Move stubs from temp directory to final output directory
        # (must keep -stubs suffix for uv discovery)
        shutil.move(str(neqsim_stubs), str(jneqsim_stubs_out))

        # Clean up temp directory
        shutil.rmtree(temp_output_dir)

    print(f"Stubs generated successfully in {jneqsim_stubs_out}")
    print("\n" + "=" * 60)
    print("USAGE INSTRUCTIONS")
    print("=" * 60)
    print("\nThe Java 'neqsim' package stubs are available as 'jneqsim'")
    print("to avoid conflicts with the Python 'neqsim' package.")
    print("\nFor VS Code with Pylance, add to settings.json:")
    print('  "python.analysis.extraPaths": ["src"]')
    print("\nFor mypy, add to pyproject.toml:")
    print("  [tool.mypy]")
    print('  mypy_path = "src"')


if __name__ == "__main__":
    generate_stubs()
