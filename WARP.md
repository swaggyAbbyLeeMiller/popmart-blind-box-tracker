# WARP.md

This file provides guidance to WARP (warp.dev) when working with code in this repository.

## Commands and development workflow

This repository is a small, pure-Python package with no packaging, linting, or test tooling configured yet. The commands below reflect the current state.

### Python environment

- Verify Python 3 is available:
  - `python --version`
- (Optional) Create and activate a virtual environment:
  - Create venv: `python -m venv .venv`
  - Activate (Windows PowerShell): `./.venv/Scripts/Activate.ps1`
  - Activate (Unix-like shells): `source .venv/bin/activate`

### Running and experimenting with the models

There is no CLI or app yet; interact with the package via the Python interpreter or your own scripts:

- Start a REPL and import the core models:
  - `python`
  - In the REPL:
    - `from tracker import BlindBox, Collection`

Use this to manually construct `BlindBox` instances, add them to a `Collection`, and exercise methods like `owned_characters`, `duplicates`, and `count_by_character`.

### Build, lint, and tests

- Build: No packaging configuration (e.g., `pyproject.toml`, `setup.cfg`) exists yet, so there is no build command.
- Linting: No linters are configured (no config files for `ruff`, `flake8`, etc.). If you introduce linting, document the chosen tool and commands here.
- Tests: There is currently no test suite or test runner configured (`tests/` directory is absent). Once a test framework (e.g., `pytest`) is added, add the canonical "run all tests" and "run a single test" commands here.

## Project structure and architecture

### High-level layout

- `README.md` — Project overview and planned components.
- `tracker/` — Core Python package containing the domain model for the Popmart blind box tracker.
  - `__init__.py` — Exposes the public API surface for the package.
  - `models.py` — Domain entities and collection logic.
  - `storage.py` (planned) — Persistence layer for saving/loading collections.
  - `cli.py` (planned) — Command-line interface for interacting with collections.

### Domain model (`tracker.models`)

The current implementation focuses entirely on the domain model; persistence and UI are not yet implemented.

- `BlindBox`
  - Dataclass representing a single Popmart blind box / figure.
  - Key fields: `series`, `character`, `rarity` (e.g. `"normal"`, `"hidden"`), optional purchase metadata (`purchased_on`, `price`, `store`), and a boolean `is_duplicate` flag.
  - This class is intentionally simple and value-like; it carries data but no collection-wide behavior.

- `Collection`
  - Dataclass representing a collection of `BlindBox` instances, typically corresponding to a specific series.
  - Fields: `name` and `boxes` (a list of `BlindBox`, defaulting to an empty list).
  - Core behaviors:
    - `add_box(box)` — Appends a `BlindBox` to the collection.
    - `owned_characters()` — Returns a sorted list of distinct character names present in the collection.
    - `duplicates()` — Returns all `BlindBox` instances with `is_duplicate=True`, providing the basis for future trading/selling features.
    - `count_by_character(character)` — Counts how many boxes in the collection match a given character.

### Public package API (`tracker.__init__`)

- `tracker/__init__.py` re-exports `BlindBox` and `Collection` via `__all__`, making `from tracker import BlindBox, Collection` the intended import style.
- Treat `BlindBox` and `Collection` as the primary public API for downstream code, including any future CLI, storage, or UI layers.

### Planned layering (from README)

The README outlines a future modular structure:

- `tracker.models` — Source of truth for domain entities and collection behavior (already implemented).
- `tracker.storage` (planned) — A persistence layer responsible for reading/writing collections (likely JSON/CSV based). When implemented, it should depend on the domain model but avoid embedding domain logic.
- `tracker.cli` (planned) — A user-facing command-line interface that orchestrates `Collection` and `BlindBox` operations and uses the storage layer for persistence.

Future changes should aim to keep domain logic concentrated in `models.py`, with I/O and user interaction handled by `storage.py` and `cli.py` respectively.
