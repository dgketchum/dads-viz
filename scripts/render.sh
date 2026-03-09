#!/usr/bin/env bash
set -euo pipefail

if [[ $# -lt 2 ]]; then
  echo "Usage: $0 <quality:-ql|-qm|-qh> <scene_file.py> [SceneClass]"
  exit 1
fi

QUALITY="$1"
SCENE_FILE="$2"
SCENE_CLASS="${3:-}"

if [[ -n "$SCENE_CLASS" ]]; then
  uv run manim "$QUALITY" "$SCENE_FILE" "$SCENE_CLASS"
else
  uv run manim "$QUALITY" "$SCENE_FILE"
fi
