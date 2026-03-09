"""Station node helpers for cross-section and plan-view scenes."""

from __future__ import annotations

from dataclasses import dataclass

from manim import DOWN, Dot, Text, VGroup

from dads_viz.palette import STATION_AMBER


@dataclass(frozen=True)
class StationSpec:
    fid: str
    elevation_m: int
    x: float


def make_station_node(
    spec: StationSpec,
    y: float,
    *,
    is_anchor: bool = False,
    label_direction=DOWN,
) -> VGroup:
    """Create a station marker with a compact label."""
    radius = 0.07 if is_anchor else 0.05
    node_color = STATION_AMBER if is_anchor else "#EAEAEA"
    dot = Dot(point=[spec.x, y, 0], radius=radius, color=node_color)
    dot.set_stroke(width=1.5, color="#FFFFFF", opacity=0.65)

    label_text = f"{spec.fid}\n{spec.elevation_m} m"
    label_size = 20 if is_anchor else 16
    label = Text(label_text, font_size=label_size, color="#F3F3F3", line_spacing=0.85)
    label.next_to(dot, label_direction, buff=0.12)

    return VGroup(dot, label)
