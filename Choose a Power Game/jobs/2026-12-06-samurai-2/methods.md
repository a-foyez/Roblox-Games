# Methods: Samurai power

Procedures that get repeated, as exact numbered steps (e.g. Rojo sync, playtesting, Blender export).

## Blender katana build (fill in as it is built)
0. Copy reference/models/assets/battle-axe/build-battle-axe.py to jobs/2026-12-06-samurai-2/assets/build-katana.py; set HERE to that assets folder (absolute path on this PC), keep reset/material/Mesh/preview/camera/export code, replace build_axe() with the katana + saya parts (F8).
   Run in Blender via execute_blender_code: `p = r"<abs path>\build-katana.py"; exec(compile(open(p, encoding="utf-8").read(), p, "exec"), {"__name__": "__main__"})`; read back the `result` dict (tris, smooth_faces must be 0, sizes).
1. Write every bpy step into this file and keep the script as `jobs/2026-12-06-samurai/assets/build-katana.py`; rebuild from the script, never hand-edit (design-philosophy 3 Process).
