# Wrapper: render a BVH/FBX/glTF at an ABSOLUTE frame number (not fraction).
# Usage: blender -b --python render_frame.py -- <infile> <outfile> <frame> [action]
import sys
sys.argv = sys.argv[:sys.argv.index("--")+1] + ["__frame_mode__"] + sys.argv[sys.argv.index("--")+1:]
import importlib.util
spec = importlib.util.spec_from_file_location("rp", "render_preview.py")
# render_preview reads argv itself; patch by rewriting argv to fraction form is messy.
# Instead: monkeypatch via env: we compute fraction from frame range by pre-importing BVH header.
