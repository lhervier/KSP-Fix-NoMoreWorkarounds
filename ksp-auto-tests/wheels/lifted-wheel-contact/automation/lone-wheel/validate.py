"""Validates the results of "Checking the culprit: a lone wheel on the Mun", from the Markdown of extract.py alone.

    python extract.py lone-wheel-fix.txt lone-wheel-fix.log.gz > out.md
    python validate.py out.md --install fix

--install names the install the run was played in, and so the claims checked:

    stock   without this mod: a wheel lying on its bracket alone is SUB_ORBITAL, and saved so
    fix     with this mod as installed: it is LANDED but for the few steps its tyre leaves the ground, and saved so

One PASS or FAIL per claim, exit code 0 when every claim passes. The claims marked (fix) are what this mod promises: the
results of a run without it, checked with --install fix, fail on those only. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import liftedwheelcontact as lwc  # noqa: E402

# On stock, the wheels are thrown up at the load, and one may still be in the air 30 s later: at each load, one of the
# two at least must have lain on its bracket for a second (50 steps). Measured: 643 to 1032 steps, all SUB_ORBITAL; in a
# trial, 6 for a wheel thrown up 111 m.
ALONE_STOCK, WRONG_STOCK = 50, 99
# With this mod: 1454 to 1456 steps out of 1502 on the bracket, 4 or 5 of them SUB_ORBITAL, as the tyre left the ground
# twice.
ALONE_FIX, WRONG_FIX = 1000, 20


def validate(checks, rows, fixed):
    checks.check("both wheels read at each load", len(rows) == lwc.LOADS * 2, detail="%d rows" % len(rows))
    lwc.every(checks, "the tyre of each wheel touches the ground, then leaves it", rows, "tyre left the ground",
              lambda v: v >= 1)
    if fixed:
        lwc.every(checks, "each wheel lies on its bracket alone for %d steps at least" % ALONE_FIX, rows,
                  "steps on its bracket alone", lambda v: v >= ALONE_FIX, fix=True)
        lwc.every(checks, "of which %d SUB_ORBITAL at most" % WRONG_FIX, rows, "read SUB_ORBITAL",
                  lambda v: v <= WRONG_FIX, fix=True)
        checks.check("each wheel saved landed", bool(rows) and
                     all(lwc.saved_as(r) == "LANDED, landed True" for r in rows), fix=True,
                     detail="; ".join(map(lwc.saved_as, rows)))
        return
    long = [r for r in rows if lwc.first(r["steps on its bracket alone"]) >= ALONE_STOCK]
    checks.check("at each load, a wheel lies on its bracket alone for %d steps at least" % ALONE_STOCK,
                 len({r["load"] for r in long}) == lwc.LOADS,
                 detail=", ".join(r["steps on its bracket alone"] for r in rows))
    lwc.every(checks, "SUB_ORBITAL %d %% of those steps at least" % WRONG_STOCK, long, "share",
              lambda v: v >= WRONG_STOCK)
    checks.check("a wheel at least saved SUB_ORBITAL while the game holds it landed",
                 any(lwc.saved_as(r) == "SUB_ORBITAL, landed True" for r in rows),
                 detail="; ".join(map(lwc.saved_as, rows)))


if __name__ == "__main__":
    lwc.validate_main(__doc__.splitlines()[0], lwc.LONE, validate)
