"""Validates the results of "Integration: a rover on a truck", from the Markdown of extract.py alone.

    python extract.py rover-on-a-truck-fix.txt rover-on-a-truck-fix.log.gz > out.md
    python validate.py out.md --install fix

--install names the install the run was played in: stock (without this mod) or fix (with it). The claims marked (fix)
are what this mod promises: how far the rover may slide straight on (it slides back as the truck sets off). At rest,
after time warp and in the turn, stock KSP holds it as well. A run in stock KSP fails on those only; any other failing
means the protocol is broken. One PASS or FAIL per claim, exit code 0 when every claim passes. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import rovertruck as rt  # noqa: E402

# The limits, above what the runs gave (2026-12-27). Two with this mod: 0.0 cm at rest and after time warp, 8.1 and 8.4 cm
# straight on, 63 and 100 cm in the turn, on a circle of 29.7 and 29.3 m. Three in stock KSP: 0.2 to 1.1 cm at rest, 21.1 cm
# straight on, 76 to 78 cm in the turn, on a circle of 26.6 to 26.9 m. The rover leaves the deck about 190 cm out.
LIMITS = dict(slide={rt.PARKED: 2, rt.WARPED: 2, rt.STRAIGHT: 15, rt.TURN: 150},
              speeds={rt.STRAIGHT: 11, rt.TURN: 9}, radius=(24, 33))

if __name__ == "__main__":
    rt.validate_main(__doc__.splitlines()[0], LIMITS)
