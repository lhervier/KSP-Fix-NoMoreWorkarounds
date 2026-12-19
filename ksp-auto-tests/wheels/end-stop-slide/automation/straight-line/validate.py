"""Validates the results of "A rover driving in a straight line", from the Markdown of extract.py alone.

    python extract.py straight-line-fix.txt straight-line-fix.log.gz > out.md
    python validate.py out.md --install fix

--install names the install the run was played in, and so the claims checked:

    stock   without this mod: the rover keeps its line within a degree, every wheel on the ground
    fix     with this mod as installed: the same

One PASS or FAIL per claim, exit code 0 when every claim passes. The claims marked (fix) are what this mod promises:
the results of a run without it, checked with --install fix, fail on those only; any other failing means the protocol
is broken. Python 3 alone.
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import endstopslide as ess  # noqa: E402
from endstopslide import ksptest  # noqa: E402

# Set off from standstill, the rover turned by 0.05 to 0.14 degrees in 30 s, with this mod or without it, reaching
# 25.8 to 25.9 m/s, every wheel on the ground (2026-11-25).
TURNED_MAX = 1.0
SPEED_MIN = 20


def validate(checks, tables, fixed, install):
    ess.check_common(checks, tables, install, 1, [ess.SECONDS[ess.STRAIGHT]])
    r = ess.row(tables, "Set off in a straight line")
    checks.check("set off", r is not None, detail="not read" if r is None else "")
    if r is None:
        return
    end = ess.metres(r["speed at the end"])
    checks.check("it reaches %g m/s" % SPEED_MIN, end is not None and end > SPEED_MIN, detail=r["speed at the end"])
    turned = ess.first(r["turned in %d s" % ess.SECONDS[ess.STRAIGHT]])
    checks.check("it keeps its line: turned under %g degree" % TURNED_MAX,
                 turned is not None and abs(turned) < TURNED_MAX, fix=fixed,
                 detail=r["turned in %d s" % ess.SECONDS[ess.STRAIGHT]])
    checks.check("every wheel stays on the ground", ess.share(r["a wheel off the ground"]) == 0, fix=fixed,
                 detail=r["a wheel off the ground"])


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("markdown", help="what extract.py wrote")
    parser.add_argument("--install", required=True, choices=sorted(ess.INSTALLS))
    options = parser.parse_args()
    tables = ess.read_markdown(options.markdown)
    checks = ksptest.Checks()
    validate(checks, tables, options.install in ess.WITH_THIS_MOD, options.install)
    checks.exit()


if __name__ == "__main__":
    main()
