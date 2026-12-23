"""Validates the results of "Kerbal Planetary Base Systems: landing legs", from the Markdown of extract.py alone.

    python extract.py landing-legs-kpbs-fix.txt landing-legs-kpbs-fix.log.gz > out.md
    python validate.py out.md --install kpbs-fix

--install names the install the run was played in: on both, the landers stand on their four legs, the collider of no
foot touching the ground; with this mod (kpbs-fix), those colliders are held still, and the landers do not move.

One PASS or FAIL per claim, exit code 0 when every claim passes. The claims marked (fix) are what this mod promises: the
results of a run without it, checked with --install kpbs-fix, fail on those only. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import suspensioncolliders  # noqa: E402

if __name__ == "__main__":
    suspensioncolliders.validate_legs_main(__doc__.splitlines()[0])
