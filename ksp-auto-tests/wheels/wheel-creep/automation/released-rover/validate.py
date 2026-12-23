"""Validates the results of "Checking the culprit: a rover rolling in a hollow", from the Markdown of extract.py alone.

    python extract.py released-rover-fix.txt released-rover-fix.log.gz > out.md
    python validate.py out.md --install fix

--install names the install the run was played in, and so the claims checked:

    stock     without this mod: the rover does not stay on its six tyres
    fix-off   with this mod, this fix turned off: the rover stays on its six tyres, which carry its weight; released, it
              turns by more than 5 degrees in 25 s, more than one of them as it goes through rest
    fix       with this mod as installed: the rover stays on its six tyres, which carry its weight; released, it never
              turns by more than one degree, and does not turn as it goes through rest

One PASS or FAIL per claim, exit code 0 when every claim passes. The claims marked (fix) are what this mod promises: the
results of a run without it, checked with --install fix, fail on those only. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import wheelcreep as wc  # noqa: E402
from construction import first  # noqa: E402

# The trial of 2026-12-23, twice on each install. Six tyres on the ground: 10 % of the samples on stock, all of them
# with this mod. Turned in 25 s: 8.6 degrees without this fix, 0.5 at the most with it.
ON_GROUND_MIN = 99
THROWN_MAX = 50
CARRIED = (95, 105)
TURNS_MIN = 5
TURNS_MAX = 1
REST_TURNS_MIN = 1
REST_TURNS_MAX = 0.1


def validate(checks, stages, install, tables):
    rows = list(stages.values())
    detail = lambda column: ", ".join("%s: %s" % (r["stage"], r[column]) for r in rows) or "not read"  # noqa: E731
    ground = [first(r["all tyres on the ground"]) for r in rows]
    if install == "stock":
        checks.check("the six tyres on the ground in less than %d %% of the samples, at both stages" % THROWN_MAX,
                     len(ground) == 2 and all(g is not None and g < THROWN_MAX for g in ground),
                     detail=detail("all tyres on the ground"))
        return
    fixed = install in wc.WITH_THIS_MOD
    checks.check("the six tyres on the ground in %d %% of the samples at least, at both stages" % ON_GROUND_MIN,
                 len(ground) == 2 and all((g or 0) >= ON_GROUND_MIN for g in ground), fix=fixed,
                 detail=detail("all tyres on the ground"))
    checks.check("the tyres carry %d to %d %% of the weight, at both stages" % CARRIED,
                 len(rows) == 2 and all(CARRIED[0] <= (first(r["weight carried by the tyres"]) or 0) <= CARRIED[1]
                                        for r in rows), fix=fixed, detail=detail("weight carried by the tyres"))
    rest = (tables.get("Going through rest", [[]])[0] or [{}])[0]
    most, through = [rest.get(c) for c in ("turned at the most", "turned in the %d s around it" % (2 * wc.REST_S))]
    told = "%s at the most, %s through rest" % (most, through)
    most, through = first(most), first(through)
    if fixed:
        checks.check("released, never turns by more than %g°" % TURNS_MAX, most is not None and most <= TURNS_MAX,
                     fix=True, detail=told)
        checks.check("turns by less than %g° as it goes through rest" % REST_TURNS_MAX,
                     through is not None and abs(through) < REST_TURNS_MAX, fix=True, detail=told)
        return
    checks.check("released, turns by more than %g°" % TURNS_MIN, most is not None and most > TURNS_MIN, detail=told)
    checks.check("turns by more than %g° as it goes through rest" % REST_TURNS_MIN,
                 through is not None and abs(through) > REST_TURNS_MIN, detail=told)


if __name__ == "__main__":
    wc.validate_main(__doc__.splitlines()[0], wc.ROVER, validate)
