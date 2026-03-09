# DADS Viz Manim Implementation Plan

## Scope

Build the full 3-4 minute animation in the repo-local `uv` runtime, implementing Scenes 1-9 from `/home/dgketchum/code/dads/notes/dads_viz_concept.md` with balanced RTMA/URMA vs DADS framing.

This plan assumes:

- We do **not** modify `../manim` source.
- We implement all visualization code in this repo (`/home/dgketchum/code/dads-viz`).
- We keep Scene 2 explicitly labeled as a conceptual RTMA/URMA comparator sketch.

## Environment Gate

Current status from local checks:

- `uv`: available
- `ffmpeg`: available
- `manim`: available through `uv run manim`
- `latex`: missing (required for `MathTex`)

Action before Scene 5 polish:

1. Install a LaTeX toolchain (`latex` + `dvisvgm`) or temporarily replace `MathTex` with `Text`.
2. Validate with:
   `uv run manim checkhealth`

## Proposed Project Layout

Create a dedicated visualization package:

```text
manim.cfg
scripts/
  render.sh
data/
  stations_2024-07-15.json
  feature_vectors_29d.json
  edge_vectors_7d.json
  neighborhoods.json
assets/
  bitterroot_relief.png
  pnw_relief.png
  logos/
dads_viz/
  __init__.py
  config.py
  palette.py
  timings.py
  data_models.py
  data_loader.py
  coordinates.py
  transitions.py
  mobjects/
    __init__.py
    terrain_profile.py
    contour_map.py
    station_node.py
    feature_strip.py
    edge_strip.py
    influence_field.py
    correction_field.py
    attention_panel.py
    strength_cards.py
  scenes/
    __init__.py
    scene01_terrain.py
    scene02_rtma_pipeline.py
    scene02b_rtma_strengths.py
    scene03_feature_vectors.py
    scene04_edge_features.py
    scene05_attention.py
    scene06_correction_field.py
    scene07_wind_rotation.py
    scene08_regime_cycle.py
    scene09_coda.py
    full_deck.py
```

## Data and Asset Preparation

Implement once, then reuse across all scenes.

1. Build `data/stations_2024-07-15.json`
   - IDs, lat/lon, elevation, role labels (`ridge`, `valley`, `neighbor`).
2. Build `data/feature_vectors_29d.json`
   - Include both raw and normalized values for block rendering.
3. Build `data/edge_vectors_7d.json`
   - Directed edges for both target views (e.g., `COVM->GPRM8`, `GPRM8->COVM`).
4. Build `data/neighborhoods.json`
   - Ordered neighborhood lists for Scene 5 ranking.
5. Build `assets/bitterroot_relief.png`
   - Low-detail shaded relief with visible ridge boundary.
6. Build `assets/pnw_relief.png`
   - Simplified regional background for Scene 9.

## Core Reusable Components

Implement reusable factories first to minimize scene-specific code.

1. `FeatureStripFactory` (`feature_strip.py`)
   - 29-block strip, group palette, optional labels, value-to-opacity mapping.
2. `EdgeStripFactory` (`edge_strip.py`)
   - 7-block directed edge strip with signed-value styling.
3. `StationNode` (`station_node.py`)
   - Dot + label + optional elevation badge and state flags (`active`, `rejected`, `governed`).
4. `ContourMap` (`contour_map.py`)
   - Relief image + coordinate transforms + ridge overlay helpers.
5. `InfluenceField` (`influence_field.py`)
   - RTMA/URMA conceptual radial footprint (red gradient, caption support).
6. `CorrectionField` (`correction_field.py`)
   - Terrain-following anisotropic halo for DADS correction.
7. `AttentionPanel` (`attention_panel.py`)
   - Bars, softmax normalization, and dynamic edge opacity mapping.
8. `TransitionKit` (`transitions.py`)
   - Cross-section to plan, plan to abstract, abstract to plan transitions.

## Scene-by-Scene Build Plan

### Phase 1: Scaffolding and Static Validation

1. Add `manim.cfg` (dark background, 16:9, 30 fps default).
2. Implement coordinate transforms in `coordinates.py`.
3. Render static frames (`-s`) for cross-section, plan view, abstract layout.

Exit criteria:

- Station positions are stable across view transitions.
- Cross-section elevation mapping matches concept ranges.

### Phase 2: Scene 1-2B (Comparator Setup)

1. `scene01_terrain.py`
   - Terrain draw, station placement, neighbor edges in cross-section.
2. `scene02_rtma_pipeline.py`
   - Pipeline text, conceptual spread field, QC/use-reject animation.
3. `scene02b_rtma_strengths.py`
   - Three strength cards interlude.

Exit criteria:

- RTMA/URMA sketch is clearly marked conceptual.
- Balanced framing appears before DADS internals.

### Phase 3: Scene 3-5 (DADS Operator Core)

1. `scene03_feature_vectors.py`
   - Dot-to-strip transforms, feature family sweep, cadence callouts.
2. `scene04_edge_features.py`
   - Forward/reverse directed edges with wind-relative contrast.
3. `scene05_attention.py`
   - Concat -> MLP -> softmax -> aggregation -> merge -> output animation.

Exit criteria:

- Directional asymmetry is visually obvious.
- Attention weights control both bar heights and edge opacity consistently.

### Phase 4: Scene 6-8 (Spatial Effects and Regimes)

1. `scene06_correction_field.py`
   - Map re-entry, DADS correction halos, RTMA/URMA flash contrast.
2. `scene07_wind_rotation.py`
   - Wind rotation via `ValueTracker`, live edge updates.
3. `scene08_regime_cycle.py`
   - Seasonal surface shift + brief inversion cross-section insert.

Exit criteria:

- Correction boundary follows ridge/valley separation.
- Wind-only perturbation changes weights without changing station geometry.

### Phase 5: Scene 9 + Assembly + Final Render

1. `scene09_coda.py`
   - Three-landscape comparison with compact feature snippets.
2. `full_deck.py`
   - Ordering, transition pacing, title/coda wrappers.
3. Add `scripts/render.sh`
   - Preview, section render, and final production commands.

Exit criteria:

- Total runtime 3-4 minutes.
- All scene transitions are smooth, no abrupt cuts.

## Render and Iteration Workflow

Use the repo-local `uv` environment:

```bash
# Fast iteration (single scene)
uv run manim -ql dads_viz/scenes/scene03_feature_vectors.py Scene03FeatureVectors

# Final quality per scene
uv run manim -qh dads_viz/scenes/scene05_attention.py Scene05Attention

# End frame checks
uv run manim -s -qh dads_viz/scenes/scene06_correction_field.py Scene06CorrectionField
```

If CLI behavior differs by manim version, use explicit subcommand form:

```bash
uv run manim render -qh <file.py> <SceneClass>
```

## QA Checklist

1. Content integrity
   - Scene 2 caveat text present: conceptual comparator sketch.
   - Scene 2B strengths retained (balanced framing).
2. Visual consistency
   - Palette matches concept doc constants.
   - Line weights and animation pacing are consistent.
3. Technical correctness
   - Directed edges reverse signs correctly (`delta_elev`, `upwind` terms).
   - Softmax bars sum to 1 in Scene 5.
4. Narrative continuity
   - View transitions preserve station identity and relative placement.
5. Deliverables
   - Per-scene MP4 outputs + stitched full deck + still frames for slides.

## Suggested Delivery Sequence

1. Deliver Scenes 1-2B first for narrative sign-off.
2. Deliver Scenes 3-5 next for operator math sign-off.
3. Deliver Scenes 6-8 for spatial/regime sign-off.
4. Finish Scene 9 and full-deck timing polish.
