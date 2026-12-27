"""Validates the results of "Integration: a base on the Mun", from the Markdown of extract.py alone.

    python extract.py mun-base-fix.txt mun-base-fix.log.gz > out.md
    python validate.py out.md --install fix

What it checks, at each of the three stages (loaded, after time warp, loaded again): this mod running, no part lost,
nothing exploded, no exception; the base at rest; its shape kept; its root part not slid on the ground; its robotic
parts where they were; its legs neither on their end-stops nor stretched out, no warning; its Suspensions window
listing only the pieces with something to set. One PASS or FAIL per claim, exit code 0 when every claim passes. An
integration test plays this mod only. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import integration as it  # noqa: E402

# The limits, above what the run gave (2026-12-21): a top speed of 34 mm/s (the tanker rocking on its arm, a Clamp-O-Tron
# Jr. of 20 kg between pieces of tens of tonnes, which the physics holds badly: known, left alone), the rest of the base
# within 42 mm of its first shape, its root part within 0.0 mm, its robotic parts within 0.004 m and 0.00°, its legs
# between 30 and 49 %. Played five times more (2026-12-26), the two 1P4 pistons of the tanker's arm, which rock with it,
# stood up to 0.013 m from the first load: they have a limit of their own.
ARM_PISTONS = (2774659958, 1351438824)
LIMITS = dict(top_speed=60, shape=60, slide=1, piston=0.01, angle=0.5, compression=(20, 70), pieces=(25, 3),
              swinging={part: 0.03 for part in ARM_PISTONS})

if __name__ == "__main__":
    it.validate_main(__doc__.splitlines()[0], it.MUN_BASE, LIMITS)
