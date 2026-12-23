"""Validates the results of "Checking the culprit: a trike parked across a slope", from the Markdown of extract.py
alone.

    python extract.py parked-trike-fix.txt parked-trike-fix.log.gz > out.md
    python validate.py out.md --install fix

--install names the install the run was played in, and so the claims checked:

    stock     without this mod: the trike goes over within 30 s of the load
    fix-off   with this mod, this fix turned off: the trike stands on its three tyres, which carry its weight, and
              turns on itself, by more than half a degree in each 5 minutes, the same way: it does not stop
    fix       with this mod as installed: the trike stands on its three tyres, which carry its weight, and does not
              turn

One PASS or FAIL per claim, exit code 0 when every claim passes. The claims marked (fix) are what this mod promises: the
results of a run without it, checked with --install fix, fail on those only. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import wheelcreep as wc  # noqa: E402
from construction import first  # noqa: E402

# On fix-off, the old page read -1.28 and -1.30 degrees in 5 minutes; the MCP trial, -0.51 degree in 2 minutes. With
# this fix, -0.0005 and +0.0001 degree.
TURNS_MIN = 0.5
STILL_MAX = 0.02
ON_GROUND_MIN = 99
CARRIED = (95, 105)


def stands(checks, stages, fix):
    """The trike on its three tyres, which carry its weight, never over, at every stage."""
    rows = list(stages.values())
    detail = lambda column: ", ".join("%s: %s" % (r["stage"], r[column]) for r in rows) or "not read"  # noqa: E731
    checks.check("the three tyres on the ground in %d %% of the samples at least, at every stage" % ON_GROUND_MIN,
                 bool(rows) and all((first(r["all three tyres on the ground"]) or 0) >= ON_GROUND_MIN for r in rows),
                 fix=fix, detail=detail("all three tyres on the ground"))
    checks.check("the tyres carry %d to %d %% of the weight, at every stage" % CARRIED,
                 bool(rows) and all(CARRIED[0] <= (first(r["weight carried by the tyres"]) or 0) <= CARRIED[1]
                                    for r in rows), fix=fix, detail=detail("weight carried by the tyres"))
    checks.check("the trike never goes over", bool(rows) and all(r["tipped over after"] == "never" for r in rows),
                 fix=fix, detail=detail("tipped over after"))


def validate(checks, stages, install):
    if install == "stock":
        loaded = stages.get(wc.LOADED, {})
        checks.check("the trike goes over within 30 s of the load", first(loaded.get("tipped over after")) is not None,
                     detail="%s, tilt %s" % (loaded.get("tipped over after"), loaded.get("tilt at its end")))
        return
    fixed = install in wc.WITH_THIS_MOD
    stands(checks, stages, fixed)
    turns = [first(stages.get(stage, {}).get("turned during it")) for stage in (wc.FIRST, wc.SECOND)]
    detail = ", ".join("%s: %s" % (s, stages.get(s, {}).get("turned during it")) for s in (wc.FIRST, wc.SECOND))
    if fixed:
        checks.check("turns by less than %g° in each 5 minutes" % STILL_MAX,
                     all(t is not None and abs(t) < STILL_MAX for t in turns), fix=True, detail=detail)
        return
    checks.check("turns by more than %g° in each 5 minutes" % TURNS_MIN,
                 all(t is not None and abs(t) > TURNS_MIN for t in turns), detail=detail)
    checks.check("turns the same way in both: it does not stop",
                 all(t is not None for t in turns) and turns[0] * turns[1] > 0, detail=detail)


if __name__ == "__main__":
    wc.validate_main(__doc__.splitlines()[0], wc.TRIKE, validate)
