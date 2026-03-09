from __future__ import annotations

from manim import (
    DOWN,
    LEFT,
    RIGHT,
    UP,
    Create,
    FadeIn,
    Line,
    Scene,
    Text,
    VGroup,
    smooth,
)

from dads_viz.mobjects.station_node import StationSpec, make_station_node
from dads_viz.mobjects.terrain_profile import elevation_to_y, make_terrain_profile
from dads_viz.palette import EDGE_CYAN


class Scene01Terrain(Scene):
    """Scene 1: establish valley-ridge geometry in cross-section view."""

    def _station_specs(self) -> dict[str, StationSpec]:
        return {
            "MTM77": StationSpec("MTM77", 1121, -3.8),
            "MTM04": StationSpec("MTM04", 1094, -3.4),
            "KHRF": StationSpec("KHRF", 1096, -3.0),
            "G4768": StationSpec("G4768", 1186, -2.6),
            "COVM": StationSpec("COVM", 1094, -2.2),
            "TT701": StationSpec("TT701", 1206, -1.5),
            "DALM8": StationSpec("DALM8", 1871, 1.8),
            "GPRM8": StationSpec("GPRM8", 2042, 2.4),
            "DEEM8": StationSpec("DEEM8", 2073, 3.2),
            "SKAM8": StationSpec("SKAM8", 2251, 3.9),
        }

    def _terrain_controls(self) -> list[tuple[float, float]]:
        # Stylized Bitterroot -> Flint Creek transect for visual storytelling.
        return [
            (-6.2, 1420),
            (-5.2, 1280),
            (-4.2, 1140),
            (-3.3, 1090),
            (-2.2, 1095),  # Valley floor near COVM
            (-1.0, 1260),
            (0.3, 1600),
            (1.4, 1840),
            (2.4, 2040),  # Ridge near GPRM8
            (3.8, 2230),
            (5.4, 1880),
            (6.2, 1710),
        ]

    def _build_edges(self, nodes: dict[str, VGroup]) -> VGroup:
        edge_pairs = [
            ("COVM", "MTM77"),
            ("COVM", "MTM04"),
            ("COVM", "KHRF"),
            ("COVM", "G4768"),
            ("COVM", "TT701"),
            ("COVM", "GPRM8"),
            ("GPRM8", "DALM8"),
            ("GPRM8", "SKAM8"),
            ("GPRM8", "DEEM8"),
            ("GPRM8", "TT701"),
        ]
        edges = VGroup()
        for left_id, right_id in edge_pairs:
            p1 = nodes[left_id][0].get_center()
            p2 = nodes[right_id][0].get_center()
            edge = Line(p1, p2, color=EDGE_CYAN, stroke_width=1.8, stroke_opacity=0.62)
            edges.add(edge)
        return edges

    def construct(self):
        title = Text(
            "Bitterroot Valley vs Flint Creek Ridge", font_size=34, color="#F2F2F2"
        )
        title.to_edge(UP, buff=0.3)

        subtitle = Text(
            "Cross-section station geometry (July 15, 2024)",
            font_size=22,
            color="#CFCFCF",
        )
        subtitle.next_to(title, DOWN, buff=0.15)

        terrain_line, terrain_fill = make_terrain_profile(self._terrain_controls())

        station_specs = self._station_specs()
        nodes: dict[str, VGroup] = {}
        for fid, spec in station_specs.items():
            label_dir = DOWN
            if fid in {"DALM8", "DEEM8", "SKAM8"}:
                label_dir = UP + RIGHT * 0.2
            if fid == "GPRM8":
                label_dir = UP + LEFT * 0.2
            if fid == "TT701":
                label_dir = DOWN + LEFT * 0.1

            nodes[fid] = make_station_node(
                spec,
                elevation_to_y(spec.elevation_m),
                is_anchor=fid in {"COVM", "GPRM8"},
                label_direction=label_dir,
            )

        valley_cluster = VGroup(
            nodes["MTM77"],
            nodes["MTM04"],
            nodes["KHRF"],
            nodes["G4768"],
            nodes["TT701"],
        )
        high_cluster = VGroup(nodes["DALM8"], nodes["DEEM8"], nodes["SKAM8"])
        covm = nodes["COVM"]
        gprm8 = nodes["GPRM8"]
        edges = self._build_edges(nodes)

        context_note = Text(
            "Most GPRM8 neighbors sit far below ridge elevation",
            font_size=22,
            color="#DCDCDC",
        )
        context_note.to_edge(DOWN, buff=0.35)

        self.play(
            FadeIn(title, shift=UP * 0.2),
            FadeIn(subtitle, shift=UP * 0.2),
            run_time=0.9,
        )
        self.play(
            FadeIn(terrain_fill), Create(terrain_line), run_time=2.2, rate_func=smooth
        )

        self.play(FadeIn(covm, shift=UP * 0.1), run_time=0.7)
        self.play(FadeIn(gprm8, shift=UP * 0.1), run_time=0.7)

        self.play(
            FadeIn(valley_cluster, lag_ratio=0.08),
            FadeIn(high_cluster, lag_ratio=0.08),
            run_time=1.4,
        )
        self.play(Create(edges, lag_ratio=0.1), run_time=1.8)

        self.play(FadeIn(context_note, shift=UP * 0.1), run_time=0.7)
        self.wait(1.4)
