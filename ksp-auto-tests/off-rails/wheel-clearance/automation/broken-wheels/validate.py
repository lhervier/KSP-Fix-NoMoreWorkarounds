"""Validates the results of "A rover with broken wheels", from the Markdown of extract.py alone.

    python extract.py broken-wheels-restock-fix.txt broken-wheels-restock-fix.log.gz > out.md
    python validate.py out.md --install restock-fix

--install names the install the run was played in. The claims are the same on both, this being a non-regression test:
the rover is set down at the same height, on its broken wheels, and is not thrown. With this mod, KSP.log also tells
that it left the broken wheels out, and raised nothing.

One PASS or FAIL per claim, exit code 0 when every claim passes. The claims marked (fix) are what this mod writes: the
results of a run without it, checked with --install restock-fix, fail on those only. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import wheelclearance as wc  # noqa: E402

# Moved up 0.569 m, with one broken wheel as with four; 0.04 and 0.19 m/s at most with this mod.
UP, UP_MARGIN = 0.57, 0.02
SPEED_MAX, RISE_MAX = 0.5, 0.1


def validate(checks, tables, fixed):
    for save, rows in tables.items():
        name = save[len("wheel-clearance-"):]
        checks.check("%s: %d loads" % (name, wc.TRIALS), len(rows) == wc.TRIALS, detail="%d" % len(rows))
        wc.every(checks, "%s: moved up %g m, within %g m" % (name, UP, UP_MARGIN), rows, "`KSP.log`: moved up",
                 lambda v: abs(v - UP) <= UP_MARGIN)
        checks.check("%s: not raised by this mod" % name, all(r["raised by this mod"] == "no" for r in rows),
                     detail=", ".join(r["raised by this mod"] for r in rows))
        wc.every(checks, "%s: never over %g m/s" % (name, SPEED_MAX), rows, "top speed", lambda v: v < SPEED_MAX)
        wc.every(checks, "%s: never rises by %g m" % (name, RISE_MAX), rows, "rises by", lambda v: v < RISE_MAX)
        wc.every(checks, "%s: its %d parts still there" % (name, wc.PARTS), rows, "parts", lambda v: v == wc.PARTS)
        if fixed:
            broken = wc.BROKEN_WHEELS[save]
            wc.every(checks, "%s: KSP.log: %d wheel(s) left out" % (name, broken), rows, "wheels left out",
                     lambda v: v == broken, fix=True)


if __name__ == "__main__":
    wc.validate_main(__doc__.splitlines()[0], wc.BROKEN, validate)
