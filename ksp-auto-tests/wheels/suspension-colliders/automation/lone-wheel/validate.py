"""Validates the results of "Checking the culprit: a lone wheel on the runway", from the Markdown of extract.py alone.

    python extract.py lone-wheel-fix.txt lone-wheel-fix.log.gz > out.md
    python validate.py out.md --install fix

--install names the install the run was played in, and so the claims checked:

    stock   without this mod: the wheel on the game's springs trembles by a few millimetres, the one on springs set
            by hand hops without end
    fix     with this mod as installed: both lie still

One PASS or FAIL per claim, exit code 0 when every claim passes. The claims marked (fix) are what this mod promises: the
results of a run without it, checked with --install fix, fail on those only. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import suspensioncolliders as sc  # noqa: E402

# Without this mod: 23 to 24 mm at 220 mm/s on the springs set by hand, 3 mm at 42 to 54 mm/s on the game's
# (2026-12-23).
HOP_MIN, HOP_SPEED_MIN = 10, 100
TREMBLE_MAX, TREMBLE_SPEED_MAX = 10, 100
# With this mod, 0.1 to 1.3 mm at 2.8 to 8.2 mm/s at most (2026-12-23).
STILL_MAX, STILL_SPEED_MAX = 2.5, 20


def validate(checks, rows, fixed):
    checks.check("both wheels read at each load", len(rows) == sc.LOADS * 2, detail="%d rows" % len(rows))
    if fixed:
        sc.every(checks, "the wheels go up and down by less than %g mm" % STILL_MAX, rows, "goes up and down by",
                 lambda v: v < STILL_MAX, fix=True)
        sc.every(checks, "never over %g mm/s" % STILL_SPEED_MAX, rows, "top vertical speed",
                 lambda v: v < STILL_SPEED_MAX, fix=True)
        return
    loaded = [r for r in rows if r["springs in the save"] == sc.GAMES]
    by_hand = [r for r in rows if r["springs in the save"] == sc.BY_HAND]
    sc.every(checks, "on the game's springs, the wheel goes up and down by less than %g mm" % TREMBLE_MAX, loaded,
             "goes up and down by", lambda v: v < TREMBLE_MAX)
    sc.every(checks, "on the game's springs, never over %g mm/s" % TREMBLE_SPEED_MAX, loaded, "top vertical speed",
             lambda v: v < TREMBLE_SPEED_MAX)
    sc.every(checks, "on the springs set by hand, the wheel hops by more than %g mm" % HOP_MIN, by_hand,
             "goes up and down by", lambda v: v > HOP_MIN)
    sc.every(checks, "on the springs set by hand, over %g mm/s" % HOP_SPEED_MIN, by_hand, "top vertical speed",
             lambda v: v > HOP_SPEED_MIN)


if __name__ == "__main__":
    sc.validate_main(__doc__.splitlines()[0], sc.RUNWAY, validate)
