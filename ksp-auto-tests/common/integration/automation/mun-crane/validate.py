"""Validates the results of "Integration: a crane on the Mun", from the Markdown of extract.py alone.

    python extract.py mun-crane-fix.txt mun-crane-fix.log.gz > out.md
    python validate.py out.md --install fix

What it checks, at each of the three stages (loaded, after time warp, loaded again): this mod running, no part lost,
nothing exploded, no exception; the crane at rest; its shape kept; its root part not slid on the ground (but the few
centimetres its 1P4 piston moves it); its robotic parts where they were (but the 1P4 piston); its legs and wheels
neither on their end-stops nor stretched out, no warning. One PASS or FAIL per claim, exit code 0 when every claim
passes. An integration test plays this mod only. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import integration as it  # noqa: E402

# The limits, above what the run gave (2026-12-21): a top speed of 5.5 mm/s, the crane but its 1P4 piston and what lies
# beyond it within 12.3 mm of its first shape, its robotic parts within 0.003 m and 0.00°, its root part within
# 54 mm. Its legs and wheels within the bounds of the warnings: in automatic, the crane is set for itself, not for the
# tanker its docking port holds, and its wheels stand at 59 to 81 % of their travel (2026-12-28). The 1P4 piston, unlocked, pulled by the tanker of 19.5 t through a
# Clamp-O-Tron Jr. (a light part between two heavy ones, which the physics holds badly: known, left alone), stands at
# 0.061 m or at 0.003 m from one load to the next, and the crane's root part, on the tanker, moves with it by about
# 6 cm.
PISTON_1P4 = 1748300280
LIMITS = dict(top_speed=20, shape=30, slide=80, piston=0.01, angle=0.5, compression=(15, 90), pieces=(2, 2),
              left_alone=(PISTON_1P4,))

if __name__ == "__main__":
    it.validate_main(__doc__.splitlines()[0], it.MUN_CRANE, LIMITS)
