# Agent context — sphinx-vhs

A Sphinx extension that renders [VHS](https://github.com/charmbracelet/vhs)
`.tape` files into terminal GIFs (or WebM, MP4) during a docs build. It
adds the `vhs` and `vhs-inline` directives; tapes are rendered in parallel
after the environment is read, cached by tape content, and the VHS binary is
resolved or downloaded through the [`vhs`](https://github.com/taminomara/python-vhs)
package. The public surface is `setup()` and the `vhs_*` config values.

## Tooling

- Python 3.15 for development (pinned in `.python-version`). The project
  supports 3.12+; the tox matrix exercises every supported version.
- Dependencies managed by `uv add` / `uv sync`, never `pip install`. Avoid hand-editing;
  if you must, pin dependencies by a major-bounded range (`>=X.Y.Z,<X+1`).
- Test orchestration: `tox` (with `tox-uv`). Envs defined in `tox.toml`: per-Python test envs (`3.12` … `3.15`),
  `lint`, `type`, `type-runtime` (`src/` against the runtime deps alone),
  plus `coverage-clean` / `coverage-combine` helpers.
- Task wrapper: `poe` — recommended convenience layer. Tasks in `poe_tasks.toml` mostly delegate to tox envs.
- Lint/pre-commit: `prek` (a pre-commit-compatible runner).
- Tests render real tapes, so they need VHS 2.x and ffmpeg: on Linux the `vhs`
  package downloads both from GitHub; elsewhere, install them yourself. Downloads
  authenticate with `GITHUB_TOKEN`, which tox passes through; without it, GitHub's
  API rate limit can fail them.

## Common commands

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

# Docs
uv run poe doc
uv run poe doc-watch
```

Extra args to poe `test` / `test-all` reach pytest through `PYTEST_ADDOPTS`. With
tox, pass them as posargs: `uv run tox -e 3.15 -- -k test_app`.

Gotcha: prek skips untracked files. Track them first using `git add -N`.

## Configs and references

- `.github/workflows/ci.yaml`: lint, type and test on every PR; build and
  publish on a `v*` tag;
- `.pre-commit-config.yaml`: prek/linting config;
- `.cl-keeper.yaml`: changelog linting and release bumping;
- `.readthedocs.yaml`: docs build on Read the Docs;
- `conftest.py`: Sybil collection of examples in docs and docstrings;
- `poe_tasks.toml`: shortcuts for saving time;
- `pyproject.toml`: main python config;
- `pytest.toml`: pytest options; pytest ignores `[tool.pytest]` in `pyproject.toml`;
- `renovate.json`: renovate config — add custom matchers and policies here,
  ensure all dependencies self-update;
- `ruff.base.toml`: shared ruff policy — don't edit it, add project rules to
  `[tool.ruff.lint]` in `pyproject.toml`;
- `tox.toml`: main testing entry point;
- `README.md`: documentation for users of this project;
- `CONTRIBUTING.md`: documentation for maintainers of this project.

## Releases

A pushed `vX.Y.Z` tag releases: CI builds the distribution, publishes it to
PyPI through trusted publishing, and creates a GitHub Release from the matching
`CHANGELOG.md` section. `uv run poe release` bumps the changelog, commits and
tags. `CONTRIBUTING.md` has the procedure.

`setuptools_scm` sources the version from git tags into the distribution
metadata. `sphinx_vhs.__version__` reads it back with `importlib.metadata`; the
working tree carries no version literal and no generated version module.

## Conventions worth knowing

- All public symbols should be listed in `__all__`; the `test_public_exports.py` test
  enforces this. Modules that start with underscore are exempt from this check.
- Don't bypass pre-commit hooks (`--no-verify`, etc.) — CI runs the same
  `prek` config, so anything you skip locally fails there.
- SDD-related documents (superpowers, gsd, han) live in
  `docs/plans/{feature-name}/{spec|plan|...}.md`.
