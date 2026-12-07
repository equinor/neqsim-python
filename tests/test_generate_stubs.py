import ast
import os
import subprocess
import sys
from pathlib import Path

import pytest

from scripts.generate_stubs import (
    MAX_STUB_PATH_LENGTH,
    compact_stub_paths,
    sanitize_python_local_references,
)

pytestmark = pytest.mark.ci


def test_sanitize_python_local_references(tmp_path):
    stub = tmp_path / "example.pyi"
    stub.write_text(
        "from jneqsim.display import register.<locals>._StreamDisplay\n"
        "import typing\n\n"
        "class Stream(JavaBase, register.<locals>._StreamDisplay): ...\n"
        "class DisplayOnly(register.<locals>._StreamDisplay): ...   \n\n",
        encoding="utf-8",
    )

    sanitize_python_local_references(tmp_path)

    content = stub.read_text(encoding="utf-8")
    assert "<locals>" not in content
    assert "class Stream(JavaBase): ..." in content
    assert "class DisplayOnly(typing.Protocol): ..." in content
    assert content.endswith("...\n")
    compile(content, str(stub), "exec")


def test_compact_stub_paths_preserves_references_and_exports(tmp_path):
    root = tmp_path / "jneqsim-stubs"
    package = root / "example"
    child_name = "long_package_name_" * 5
    child = package / child_name
    child.mkdir(parents=True)
    (root / "__init__.pyi").write_text("import jneqsim.example\n", encoding="utf-8")
    parent = package / "__init__.pyi"
    parent.write_text(
        f"import jneqsim.example.{child_name}\n"
        "class Existing: ...\n"
        "CONSTANT: int\n"
        f"def get() -> jneqsim.example.{child_name}.Value: ...\n"
        f'def forward() -> "jneqsim.example.{child_name}.Value": ...\n',
        encoding="utf-8",
    )
    (child / "__init__.pyi").write_text(
        f'"""Java package jneqsim.example.{child_name}."""\n'
        "import jneqsim.example\n"
        "class Value:\n"
        "    def get(self) -> float: ...\n"
        "    def parent(self) -> jneqsim.example.Existing: ...\n",
        encoding="utf-8",
    )

    compact_stub_paths(root)

    flat = next(root.glob("_p_*.pyi"))
    assert len(list(root.rglob("*.pyi"))) == 3
    assert not child.exists()
    assert (
        "from jneqsim import example as example" in (root / "__init__.pyi").read_text()
    )
    assert f"from jneqsim import {flat.stem} as {child_name}" in parent.read_text()
    assert f"def get() -> jneqsim.{flat.stem}.Value:" in parent.read_text()
    assert f"'jneqsim.{flat.stem}.Value'" in parent.read_text()
    exports = ast.literal_eval(ast.parse(parent.read_text()).body[-1].value)
    assert set(exports) == {"Existing", "CONSTANT", "get", "forward", child_name}
    assert f"Java package jneqsim.example.{child_name}." in flat.read_text()
    assert "-> jneqsim.example.Existing" in flat.read_text()
    before = {p.relative_to(root): p.read_bytes() for p in root.rglob("*.pyi")}
    compact_stub_paths(root)
    assert before == {p.relative_to(root): p.read_bytes() for p in root.rglob("*.pyi")}


def test_compact_stub_paths_handles_relocated_parent_and_child(tmp_path):
    root = tmp_path / "neqsim-stubs"
    parent_name = "long_package_" * 6
    parent = root / parent_name
    child = parent / "child"
    child.mkdir(parents=True)
    (root / "__init__.pyi").write_text(
        f"import jneqsim.{parent_name}\n", encoding="utf-8"
    )
    (parent / "__init__.pyi").write_text(
        f"import jneqsim.{parent_name}.child\n", encoding="utf-8"
    )
    (child / "__init__.pyi").write_text(
        f"import jneqsim.{parent_name}\n"
        "class Value:\n"
        "    def get(self) -> int: ...\n",
        encoding="utf-8",
    )

    compact_stub_paths(root)

    assert len(list(root.glob("_p_*.pyi"))) == 2
    for path in root.rglob("*.pyi"):
        assert len(f"jneqsim-stubs/{path.relative_to(root).as_posix()}") <= 80
        compile(path.read_text(encoding="utf-8"), str(path), "exec")
    assert any(" as child\n" in p.read_text() for p in root.glob("_p_*.pyi"))


def test_shipped_stub_paths_fit_windows_user_site():
    root = Path(__file__).resolve().parents[1] / "src"
    windows_site = (
        "C:\\Users\\ExampleUser\\AppData\\Local\\Packages\\"
        "PythonSoftwareFoundation.Python.3.13_qbz5n2kfra8p0\\"
        "LocalCache\\local-packages\\Python313\\site-packages\\"
    )
    stubs = list((root / "jneqsim-stubs").rglob("*.pyi"))
    assert stubs
    for stub in stubs:
        relative = stub.relative_to(root).as_posix()
        assert len(relative) <= MAX_STUB_PATH_LENGTH, relative
        assert len(windows_site + relative.replace("/", "\\")) < 260, relative


def test_compact_stub_typing_is_consumed_by_mypy(tmp_path):
    root = tmp_path / "jneqsim"
    child_name = "long_package_" * 6
    child = root / child_name
    child.mkdir(parents=True)
    (root / "__init__.pyi").write_text(
        f"import jneqsim.{child_name}\n", encoding="utf-8"
    )
    (child / "__init__.pyi").write_text(
        "class Value:\n" "    def get(self, index: int) -> float: ...\n",
        encoding="utf-8",
    )
    compact_stub_paths(root)
    probe = tmp_path / "probe.py"
    probe.write_text(
        "import jneqsim\n"
        f"value = jneqsim.{child_name}.Value()\n"
        "reveal_type(value.get(0))\n"
        "value.get('invalid')\n",
        encoding="utf-8",
    )
    config = tmp_path / "mypy.ini"
    config.write_text("[mypy]\n", encoding="utf-8")

    result = subprocess.run(
        [sys.executable, "-m", "mypy", "--config-file", str(config), str(probe)],
        cwd=tmp_path,
        env={**os.environ, "MYPYPATH": str(tmp_path)},
        capture_output=True,
        text=True,
        check=False,
    )

    assert result.returncode == 1, result.stdout + result.stderr
    assert 'Revealed type is "float"' in result.stdout, result.stdout
    assert result.stdout.count(": error:") == 1, result.stdout
    assert "[arg-type]" in result.stdout, result.stdout
