# Project: DADS-VIZ

Manim-based visualization repository for comparing RTMA/URMA operational surface-analysis behavior and DADS HRRR-DA.

## Environment

This project uses **uv** for dependency management and execution.

### Setup
```bash
uv sync --dev
```

### Running commands
```bash
uv run python <script.py>
uv run manim --help
```

### Rendering
```bash
./scripts/render.sh -ql dads_viz/scenes/scene01_terrain.py Scene01Terrain
uv run manim -qh dads_viz/scenes/full_deck.py FullDeck
```

## Dependency Notes

- `manim` is sourced from local path `../manim` via `[tool.uv.sources]`.
- Do not use `pip` directly; use `uv add` / `uv sync`.

## Repo Structure

- `dads_viz/`: Python package for scenes and reusable mobjects
- `scripts/`: render helpers and utility scripts
- `assets/`: static art/image assets for visualization
- `data/`: packaged scene input data (JSON/parquet)
- `docs/`: implementation plans and narrative notes

## Code Quality

Run before commits when code changes are non-trivial:

```bash
uv run ruff check .
uv run ruff format .
```

## Cautions

- Do not commit generated outputs under `media/`.
- Do not commit `.venv/`.
- If using `MathTex` or `Tex`, ensure system `latex` and `dvisvgm` are installed (`uv run manim checkhealth`).
- Keep Scene 2 framing explicit: RTMA/URMA view is a conceptual comparator sketch, not a full GSI reimplementation.

## Git

- Keep commit messages short and specific.
- Commit from this repo directly; do not write to sibling repos.
- Push to `origin main` once remote is configured.
