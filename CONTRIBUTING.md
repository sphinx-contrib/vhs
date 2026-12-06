# Contributing to Sphinx VHS

## Development

This repo uses [`uv`](https://docs.astral.sh/uv/) for dependency management,
[`tox`](https://tox.wiki/) (via `tox-uv`) for the test matrix, and
[`prek`](https://github.com/j178/prek) (a pre-commit-compatible runner) for
linting. [`poe`](https://poethepoet.natn.io/) is an optional task wrapper.
Install `uv` first, then:

```sh
# Install / sync the dev environment; commit the uv.lock it writes
uv sync

# Run the hooks on every commit
uv run prek install

# Lint (ruff + standard hygiene hooks)
uv run poe lint     # or: uv run tox -e lint

# Type check (ty)
uv run poe type     # or: uv run tox -e type,type-runtime

# Tests on Python 3.15 with combined coverage
uv run poe test     # or: uv run tox -e coverage-clean,3.15,coverage-combine

# Full Python matrix + lint + type + coverage combine
uv run poe test-all # or: uv run tox p

# Extra args go to pytest
uv run poe test -k test_app -v
uv run poe test-all -x --lf
```

Extra args to poe `test` / `test-all` reach pytest through `PYTEST_ADDOPTS`. With
tox, pass them as posargs: `uv run tox -e 3.15 -- -k test_app`.

Gotcha: prek skips untracked files. Track them first using `git add -N`.

Tests render real tapes, so they need [`VHS`] too; see below.


## Build docs

To build docs, you'll need to install a latest [`VHS`] release.
If you run linux, [`vhs`] (the python wrapper) will download the binaries for you,
otherwise you will have to install it yourself. Note that if you're running WSL
or other system that doesn't have a browser,
you might need to install additional packages:

```shell
sudo apt-get update
sudo apt-get install -y \
    libnss3 libatk1.0-0 libatk-bridge2.0-0 libcups2 \
    libxkbcommon0 libxdamage1 libgbm1 libpango1.0-0 libasound2
```

After that, use `poe` commands:

```shell
uv run poe doc  # Build HTML.
uv run poe doc-watch  # Run sphinx-autobuild.
```

The first build will take a couple of minutes to record terminal GIFs.

[`VHS`]: https://github.com/charmbracelet/vhs?tab=readme-ov-file#installation
[`vhs`]: https://github.com/taminomara/python-vhs


## Release

1. Update `CHANGELOG.md`.

   Changelog *must* have a section for the new release, otherwise the build
   will fail.

2. Push a git tag. You'll need a repository admin role to do so.

   All tags should start with prefix `v`, and follow semantic versioning guidelines.
   This, among other things, means that tags for beta-, post-, etc. releases
   should have form `v1.0.0-beta0` instead of Python's `v1.0.0b0`.

   You can use `uv run poe release` to bump the version, create the release commit,
   and tag it in one step.

3. From here, release happens automatically. PyPi package will be uploaded from
   CI job, and documentation will be updated by Read the Docs build.
