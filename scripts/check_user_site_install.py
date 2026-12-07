"""Install a built wheel and the NeqSim toolkit into a long user-site path."""

import argparse
import os
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("wheel", type=Path)
    parser.add_argument("toolkit", type=Path)
    args = parser.parse_args()
    wheel = args.wheel.resolve(strict=True)
    toolkit = args.toolkit.resolve(strict=True)

    with tempfile.TemporaryDirectory(prefix="neqsim-install-") as directory:
        root = Path(directory)
        env = os.environ.copy()
        env.pop("PYTHONPATH", None)
        env.pop("PYTHONHOME", None)
        env.pop("PYTHONNOUSERSITE", None)
        base = root / "u"
        env["PYTHONUSERBASE"] = str(base)
        site_probe = (
            "import site; "
            "assert site.ENABLE_USER_SITE, 'user site is disabled'; "
            "print(site.getusersitepackages())"
        )
        user_site = subprocess.check_output(
            [sys.executable, "-c", site_probe], env=env, cwd=root, text=True
        ).strip()
        padding = 145 - len(user_site)
        if padding < 0:
            raise RuntimeError(
                f"Temporary user-site path already exceeds 145: {user_site}"
            )
        env["PYTHONUSERBASE"] = str(root / ("u" * (padding + 1)))
        user_site = Path(
            subprocess.check_output(
                [sys.executable, "-c", site_probe], env=env, cwd=root, text=True
            ).strip()
        )
        if len(str(user_site)) != 145:
            raise RuntimeError(f"Unexpected user-site path length: {user_site}")

        with zipfile.ZipFile(wheel) as archive:
            stubs = {
                name: archive.read(name)
                for name in archive.namelist()
                if name.startswith("jneqsim-stubs/") and name.endswith(".pyi")
            }
        if not stubs:
            raise RuntimeError("The wheel contains no Java type stubs")
        for name in stubs:
            installed = user_site.joinpath(*name.split("/"))
            if len(str(installed)) >= 260:
                raise RuntimeError(
                    f"Stub exceeds legacy Windows path limit: {installed}"
                )

        source = Path(__file__).resolve().parents[1] / "src"
        source_stubs = {
            path.relative_to(source).as_posix(): path.read_bytes()
            for path in (source / "jneqsim-stubs").rglob("*.pyi")
        }
        if stubs != source_stubs:
            raise RuntimeError("The wheel's Java stubs differ from the source stubs")

        subprocess.run(
            [
                sys.executable,
                "-m",
                "pip",
                "install",
                "--user",
                "--ignore-installed",
                str(wheel),
                str(toolkit),
            ],
            env=env,
            cwd=root,
            check=True,
        )
        for name, content in stubs.items():
            installed = user_site.joinpath(*name.split("/"))
            if installed.read_bytes() != content:
                raise RuntimeError(f"Installed stub differs from wheel: {name}")

        probe = """
import pathlib
import site
import neqsim
import neqsim_cli
from neqsim import jneqsim

root = pathlib.Path(site.getusersitepackages()).resolve()
assert root in pathlib.Path(neqsim.__file__).resolve().parents
assert root in pathlib.Path(neqsim_cli.__file__).resolve().parents
fluid = jneqsim.thermo.system.SystemSrkEos(298.15, 10.0)
fluid.addComponent("methane", 1.0)
fluid.setMixingRule("classic")
jneqsim.thermodynamicoperations.ThermodynamicOperations(fluid).TPflash()
assert abs(fluid.getPressure() - 10.0) < 1e-6
"""
        subprocess.run([sys.executable, "-c", probe], env=env, cwd=root, check=True)
        subprocess.run(
            [sys.executable, "-m", "neqsim_cli", "--help"],
            env=env,
            cwd=root,
            check=True,
        )
        print(f"Installed and verified {len(stubs)} stubs under {user_site}")


if __name__ == "__main__":
    main()
