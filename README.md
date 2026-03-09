# dads-viz

Standalone repository for the DADS visualization deck (RTMA/URMA comparator vs DADS HRRR-DA), implemented with Manim.

## Scope

- Scene-based animation pipeline (Scenes 1-9)
- Reusable visualization mobjects (feature strips, edge strips, influence fields)
- Data/asset packaging for the July 15, 2024 case study

## Quick Start

```bash
# Run Manim in this repo's own uv environment
uv run manim --help

# Example render command (once scenes exist)
uv run manim -ql dads_viz/scenes/scene01_terrain.py Scene01Terrain
```

## Repository Layout

```text
docs/
scripts/
  render.sh
assets/
data/
dads_viz/
  mobjects/
  scenes/
manim.cfg
```
