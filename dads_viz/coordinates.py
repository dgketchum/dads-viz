"""Coordinate transforms between geo/elevation and Manim frame coordinates."""

from __future__ import annotations


def lerp(
    value: float, src_min: float, src_max: float, dst_min: float, dst_max: float
) -> float:
    if src_max == src_min:
        raise ValueError("source range cannot be zero")
    frac = (value - src_min) / (src_max - src_min)
    return dst_min + frac * (dst_max - dst_min)
