"""Terrain profile helpers for cross-section scenes."""

from __future__ import annotations

import numpy as np
from manim import Polygon, VMobject

from dads_viz.config import (
    ELEVATION_MAX_M,
    ELEVATION_MIN_M,
    ELEVATION_Y_MAX,
    ELEVATION_Y_MIN,
    TERRAIN_BASE_Y,
)
from dads_viz.coordinates import lerp
from dads_viz.palette import TERRAIN_TEAL


def elevation_to_y(elevation_m: float) -> float:
    """Map elevation meters to scene y-coordinate."""
    return lerp(
        value=elevation_m,
        src_min=ELEVATION_MIN_M,
        src_max=ELEVATION_MAX_M,
        dst_min=ELEVATION_Y_MIN,
        dst_max=ELEVATION_Y_MAX,
    )


def make_terrain_profile(
    control_points: list[tuple[float, float]],
) -> tuple[VMobject, Polygon]:
    """
    Build a smooth terrain line and filled polygon below it.

    Args:
        control_points: List of (x, elevation_m) pairs ordered west->east.
    """
    if len(control_points) < 3:
        raise ValueError("control_points must contain at least 3 points")

    profile_points = [
        np.array([x, elevation_to_y(elev), 0.0]) for x, elev in control_points
    ]

    line = VMobject()
    line.set_points_smoothly(profile_points)
    line.set_stroke(color=TERRAIN_TEAL, width=3.0, opacity=0.95)

    fill_points = [
        *profile_points,
        np.array([profile_points[-1][0], TERRAIN_BASE_Y, 0.0]),
        np.array([profile_points[0][0], TERRAIN_BASE_Y, 0.0]),
    ]
    fill = Polygon(*fill_points, stroke_width=0)
    fill.set_fill(color=TERRAIN_TEAL, opacity=0.16)
    return line, fill
