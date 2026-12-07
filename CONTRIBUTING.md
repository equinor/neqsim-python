# Contributing

When contributing to this repository, please first discuss the change you wish to make via issue,
email, or any other method with the owners of this repository before making a change.

Please note we have a code of conduct, please follow it in all your interactions with the project.

## Pull Request Process

1. Ensure any install or build dependencies are removed before the end of the layer when doing a build.
2. Update the README.md with details of changes to the interface, this includes new environment variables, exposed ports, useful file locations and container parameters.
3. Increase the version numbers in any examples files and the README.md to the new version that this
   Pull Request would represent. The versioning scheme we use is [SemVer](http://semver.org/).
4. You may merge the Pull Request in once you have the sign-off of two other developers, or if you do not have permission to do that, you may request the second reviewer to merge it for you.

## Development Checks

Before opening a PR, run the same checks CI runs:

```bash
uv sync --locked
uv run black --check --include '\.py$' src/neqsim tests   # required — CI fails on violations
uv run mypy src/neqsim                                     # advisory — CI reports but does not block
uv run pytest -p no:faulthandler                            # full test suite
```

Always run Black from the repository root with `uv run black`, not `black`
directly, to use the project's pinned Black version and shared configuration.
For formatting, use `uv run black --include '\.py$' src/neqsim tests`.
Type stubs (`*.pyi`) must not be formatted with Black; the `force-exclude`
setting in `pyproject.toml` excludes them even when passed explicitly.
The exclusion comes from this configuration, not from `uv run` itself.

CI requires the Python 3.10-3.14 test matrix to pass; only the mypy check remains
advisory. Workflows use setup-uv's default uv version and install development
dependencies from `uv.lock`.
The Windows wheel job builds and installs the distribution into a separate
environment, checks installed paths against the legacy 260-character limit,
checks dependency consistency, and runs a Java-backed TP flash with Temurin 21.

The Windows CI job also installs the built wheel and NeqSim toolkit into a
145-character user-site path, checks the installed stubs against the wheel, and
smoke-tests the API and CLI. It checks the legacy path budget even when Windows
long-path support is enabled. This installation integration test downloads
dependencies but needs no credentials. To reproduce it, build a wheel and run
`python scripts/check_user_site_install.py <wheel> <neqsim-checkout>/devtools`
with Python 3.13 and Java available.

## Release Process

1. Update the release version in `pyproject.toml` and `conda/meta.yaml`.
2. For an engine upgrade, update the bundled NeqSim JAR file at `src/neqsim/lib/neqsim-<engine-version>.jar` (Java 17+ only). For a Python-only patch, retain the existing JAR and engine checksum and explicitly document the engine version in the release notes. Use a non-`release/**` branch for Python-only patches: pushes to `release/**` automatically download an engine matching the Python package version.
3. Draft the GitHub release body from `.github/RELEASE_TEMPLATE.md`, keeping the installation and quick-start sections in the release notes.
4. Use GitHub's generated release notes to include categorized pull requests. The categories are configured in `.github/release.yml`.
5. Publish the GitHub release only when ready. A published release triggers the PyPI publishing workflow and the Java stub generation workflow.
6. Confirm the published PyPI source archive SHA-256 matches `conda/meta.yaml` before submitting the conda recipe.
