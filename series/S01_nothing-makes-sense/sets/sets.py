# SERIES 1 — RECURRING SETS (Blender). Written ONCE here, used by every episode of this series.
# Same style and helpers as blender/parts/d_sets_*.py (a_lib.py / b_props.py functions).
# Each set has a fixed key and X offset; story.js of every episode must use the SAME key + offset.
# NOTE: hooking this file into the Blender build per episode is done after the current test-lottery
# render finishes (blender/ is not touched while it runs). Until then this is the source of truth for names/offsets.

SERIES_SETS = {
    # 'kunci_tempat': {'x': 120, 'desc': 'deskripsi singkat'},   # placeholder until the sets are designed
}
