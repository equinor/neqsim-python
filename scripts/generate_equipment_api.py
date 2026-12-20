"""Build the offline method index from the bundled engine's exact release tag.

Run with a JDK and JPype: python scripts/generate_equipment_api.py ENGINE_REPO
The local equinor/neqsim clone must contain the v<project.version> tag.
"""

import gzip
import io
import json
import re
import subprocess
import sys
import tomllib
import zipfile
from pathlib import Path

import jpype

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = "neqsim.process.equipment."
PREFIXES = tuple(PACKAGE + p + "." for p in ("compressor", "powergeneration", "util"))
SOURCE = "src/main/java/"
UNIT = re.compile(
    r"(?<![\w/])(kJ/kWh|kJ/kg|J/kg|kW|MW|W|rpm|RPM|m3/hr|m3/h|m3/s|"
    r"Sm3/day|Sm3/hr|kg/hr|kg/s|bara|barg|bar|Pa|MPa|kPa|K|°C|%)(?![\w/])"
)


def source_files(repo, tag):
    """Read committed sources, not the current checkout or local edits."""
    paths = [
        "neqsim/process/equipment",
        "neqsim/process/ProcessElementInterface.java",
        "neqsim/process/design/AutoSizeable.java",
        "neqsim/process/ml/StateVectorProvider.java",
        "neqsim/process/SimulationBaseClass.java",
        "neqsim/process/SimulationInterface.java",
        "neqsim/util/NamedBaseClass.java",
        "neqsim/util/NamedInterface.java",
    ]
    archive = subprocess.check_output(
        ["git", "-C", repo, "archive", "--format=zip", f"refs/tags/{tag}"]
        + [SOURCE + p for p in paths],
        creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0),
    )
    dest = ROOT / "build" / tag
    with zipfile.ZipFile(io.BytesIO(archive)) as sources:
        return [
            sources.extract(name, dest)
            for name in sorted(sources.namelist())
            if name.endswith(".java")
        ]


def unit(text, java_type):
    """Report only unambiguous units; retain the source prose in all cases."""
    if java_type.rstrip("[]") not in {
        "double",
        "int",
        "long",
        "float",
        "java.lang.Double",
    }:
        return None
    units = {u.replace("RPM", "rpm") for u in UNIT.findall(text)}
    if len(units) == 1:
        return units.pop()
    if not units and re.search(r"\bfraction\b|dimensionless", text, re.IGNORECASE):
        return "1"
    return None


def documentation(elements, method):
    """Follow inherited comments through overridden superclass/interface methods."""
    comment = (elements.getDocComment(method) or "").strip()
    if comment and comment != "{@inheritDoc}":
        return comment
    owner = method.getEnclosingElement()
    for parent in [owner.getSuperclass(), *owner.getInterfaces()]:
        if str(parent.getKind()) != "DECLARED":
            continue
        for candidate in elements.getAllMembers(parent.asElement()):
            if (
                candidate.getSimpleName() == method.getSimpleName()
                and str(candidate.getKind()) == "METHOD"
                and elements.overrides(method, candidate, owner)
            ):
                inherited = documentation(elements, candidate)
                if inherited:
                    return inherited
    return ""


def entry(elements, method):
    """Keep overloads distinct and preserve units, bounds and caveats verbatim."""
    comment = documentation(elements, method)
    body, *tags = re.split(r"(?m)^\s*@", comment)
    descriptions = {}
    result = ""
    for tag in tags:
        text = " ".join(tag.split())
        if text.startswith("param "):
            name, _, description = text[6:].partition(" ")
            descriptions[name] = description
        elif text.startswith("return "):
            result = text[7:]
    owner = str(method.getEnclosingElement())
    name = str(method.getSimpleName())
    params = []
    for p in method.getParameters():
        key = str(p.getSimpleName())
        description = descriptions.get(key, "")
        # 3.32.0 documents rpm on Compressor.speed, not on its setter.
        if (
            owner == PACKAGE + "compressor.Compressor"
            and name == "setSpeed"
            and key == "speed"
        ):
            description = "Compressor speed in rpm"
        java_type = str(p.asType())
        params.append(
            {
                "name": key,
                "type": java_type,
                "description": description,
                "unit": unit(description, java_type),
            }
        )
    return_type = str(method.getReturnType())
    sentences = re.split(r"(?<!e\.g)(?<!i\.e)\. ", " ".join(body.split()), maxsplit=1)
    return {
        "declaring_class": owner,
        "name": name,
        "summary": sentences[0].rstrip("."),
        "parameters": params,
        "returns": {
            "type": return_type,
            "description": result,
            "unit": unit(result, return_type),
        },
    }


def index(elements, classes):
    """Store each declaration once, including methods inherited by many classes."""
    declarations = {}
    members = {}
    public = jpype.JClass("javax.lang.model.element.Modifier").PUBLIC
    pending = list(classes)
    while pending:
        cls = pending.pop()
        if not cls.getModifiers().contains(public):
            continue
        pending.extend(
            jpype.JClass("javax.lang.model.util.ElementFilter").typesIn(
                cls.getEnclosedElements()
            )
        )
        name = str(cls.getQualifiedName())
        keys = set()
        for method in elements.getAllMembers(cls):
            if str(method.getKind()) != "METHOD" or not method.getModifiers().contains(
                public
            ):
                continue
            owner = str(method.getEnclosingElement())
            if not owner.startswith("neqsim."):
                continue
            key = f"{owner}.{method}"
            if key not in declarations:
                declarations[key] = entry(elements, method)
            keys.add(key)
        members[name] = sorted(keys)
    ids = {key: i for i, key in enumerate(sorted(declarations))}
    return {
        "classes": {name: [ids[k] for k in keys] for name, keys in members.items()},
        "methods": [declarations[key] for key in ids],
    }


def generate(repo):
    version = tomllib.loads((ROOT / "pyproject.toml").read_text("utf-8"))["project"][
        "version"
    ]
    tag = "v" + version
    files = source_files(repo, tag)
    jar = ROOT / "src" / "neqsim" / "lib" / f"neqsim-{version}.jar"
    with zipfile.ZipFile(jar) as engine:
        names = sorted(
            p[:-6].replace("/", ".")
            for p in engine.namelist()
            if p.endswith(".class")
            and "$" not in p
            and "-" not in p
            and p.replace("/", ".").startswith(PREFIXES)
        )
    jpype.startJVM(convertStrings=True)
    compiler = jpype.JClass("javax.tools.ToolProvider").getSystemJavaCompiler()
    diagnostics = jpype.JClass("javax.tools.DiagnosticCollector")()
    array = jpype.java.util.ArrayList
    with compiler.getStandardFileManager(None, None, None) as manager:
        task = compiler.getTask(
            None,
            manager,
            diagnostics,
            array(["-proc:none", "-encoding", "UTF-8", "-classpath", str(jar)]),
            None,
            manager.getJavaFileObjectsFromStrings(array(files)),
        )
        task.parse()
        task.analyze()
        for diagnostic in diagnostics.getDiagnostics():
            if str(diagnostic.getKind()) == "ERROR":
                message = diagnostic.getMessage(jpype.java.util.Locale.ENGLISH)
                # Source-only SpotBugs annotations aren't distributed in the engine.
                if (
                    "SuppressFBWarnings" not in message
                    and "edu.umd.cs.findbugs.annotations" not in message
                ):
                    raise ValueError(str(diagnostic))
        elements = task.getElements()
        data = index(elements, (elements.getTypeElement(n) for n in names))
    if not all(any(n.startswith(p) for n in data["classes"]) for p in PREFIXES):
        raise ValueError("Missing equipment package")
    data.update(schema="neqsim-equipment-api/1", version=version)
    out = ROOT / "src" / "neqsim" / "data" / "equipment_api.json.gz"
    with gzip.GzipFile(str(out), "wb", mtime=0) as stream:
        stream.write(json.dumps(data, sort_keys=True, separators=(",", ":")).encode())
    print(f"{len(data['classes'])} classes, {len(data['methods'])} methods: {out}")


if __name__ == "__main__":
    generate(sys.argv[1])
