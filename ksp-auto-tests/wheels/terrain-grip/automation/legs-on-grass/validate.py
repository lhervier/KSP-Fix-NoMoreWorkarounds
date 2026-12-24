"""Validates the results of "Checking the culprit: a rocket on its legs, on grass", from the Markdown of extract.py
alone.

    python extract.py legs-on-grass-fix.txt legs-on-grass-fix.log.gz > out.md
    python validate.py out.md --install fix

--install names the install the run was played in, and so the claims checked, at each of the two loads:

    both      the vessel keeps its 41 parts, its four legs are on the ground at the end and carry all its
              weight, and Valentina does not move
    stock     without this mod: it slides by more than 5 m in a minute, and still slides at the end
    fix       with this mod: it moves by less than 5 cm, and lies still at the end

One PASS or FAIL per claim, exit code 0 when every claim passes. The claims marked (fix) are what this mod promises:
the results of a run without it, checked with --install fix, fail on those only. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import terraingrip as tg  # noqa: E402


def validate(checks, rows, install):
    if install in tg.WITH_THIS_MOD:
        tg.check_holds(checks, rows, 0.05, fix=True)
    else:
        tg.check_slides(checks, rows)


if __name__ == "__main__":
    tg.validate_main(__doc__.splitlines()[0], tg.GRASS, validate)
