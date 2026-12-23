#!/usr/bin/env bash
# Blender (official bpy package, CPU render) in its own venv: /opt/blender-py. Safe to re-run. ~400 MB, needs pypi.org.
set -e
V=/opt/blender-py
if ! "$V/bin/python" -c "import bpy" 2>/dev/null; then
  PY=""; for p in python3.13 python3.12 python3.11 python3; do command -v $p >/dev/null && $p -c "import venv" 2>/dev/null && PY=$p && break; done
  command -v uv >/dev/null || pip install -q uv 2>/dev/null || true
  BPYPY="${BPY_PYTHON:-3.13}"
  uv venv -q --clear --python "$BPYPY" "$V" 2>/dev/null || $PY -m venv --clear "$V"
  uv pip install -q --python "$V/bin/python" bpy numpy 2>/dev/null || "$V/bin/python" -m pip install -q bpy numpy
fi
"$V/bin/python" -c "import bpy; print('  ok  Blender', bpy.app.version_string)"
