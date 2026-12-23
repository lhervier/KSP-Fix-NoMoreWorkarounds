"""Validates the results of "A lone wheel on the Mun", from the Markdown of extract.py alone.

    python extract.py lone-wheel-mun-fix.txt lone-wheel-mun-fix.log.gz > out.md
    python validate.py out.md --install fix

--install names the install the run was played in. With this mod, both wheels lie still where they were saved. Without
it, the wheels are thrown at the load by the mass the game adds to a part lying alone, which is not what this test is
about: only the protocol is checked.

One PASS or FAIL per claim, exit code 0 when every claim passes. The claims marked (fix) are what this mod promises: the
results of a run without it, checked with --install fix, fail on those only. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import suspensioncolliders as sc  # noqa: E402

# With this mod, 0.2 to 3.0 mm/s at most over the last 15 s; one load out of three, a wheel creeps on its bracket by
# 4 mm in 60 s, 1.1 mm of it over the last 15 s (2026-12-23): it does not hop.
STILL_MAX, STILL_SPEED_MAX = 3, 5
# How far from where it was saved a wheel ends, and how high above it goes, in millimetres.
MOVED_MAX = 10


def validate(checks, rows, fixed):
    checks.check("both wheels read at each load", len(rows) == sc.LOADS * 2, detail="%d rows" % len(rows))
    if not fixed:
        return
    sc.every(checks, "at the end, the wheels go up and down by less than %g mm" % STILL_MAX, rows,
             "goes up and down by", lambda v: v < STILL_MAX, fix=True)
    sc.every(checks, "at the end, never over %g mm/s" % STILL_SPEED_MAX, rows, "top vertical speed",
             lambda v: v < STILL_SPEED_MAX, fix=True)
    sc.every(checks, "never over %g mm above where they were loaded" % MOVED_MAX, rows, "highest",
             lambda v: v < MOVED_MAX, fix=True)
    sc.every(checks, "they end within %g mm of where they were loaded" % MOVED_MAX, rows, "moved",
             lambda v: abs(v) < MOVED_MAX, fix=True)


if __name__ == "__main__":
    sc.validate_main(__doc__.splitlines()[0], sc.MUN, validate)
