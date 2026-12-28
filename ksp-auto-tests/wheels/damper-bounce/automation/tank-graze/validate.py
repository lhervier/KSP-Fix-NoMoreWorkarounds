"""Validates the results of "Checking the culprit: a landing leg swung against a fuel tank", from the Markdown of
extract.py alone.

    python extract.py tank-graze-fix.txt tank-graze-fix.log.gz > out.md
    python validate.py out.md --install fix

--install names the install the run was played in, and so the claims checked:

    stock   without this mod: the probe is thrown, though not at every trial; nothing claimed on how often
    fix     with this mod as installed: it is pushed aside, never broken, never thrown hard

One PASS or FAIL per claim, exit code 0 when every claim passes. The claims marked (fix) are what this mod promises:
the results of a run without it, checked with --install fix, fail on those only; any other failing means the protocol
is broken. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import lightvessels as lv  # noqa: E402

# Without this mod, broken apart 3 times out of 10, at 1.5 to 13.5 m/s; with it, never broken, at 2.0 to 3.5 m/s (the
# page before its scripts, 2026-11). The swing alone moves the probe at about 0.1 m/s.
SWUNG_MIN = 0.1
FIX_TOP_MAX = 5


def validate(checks, tables, fixed, install):
    lv.check_common(checks, tables, install, lv.TRIALS, [lv.SECONDS[lv.TANK]] * lv.TRIALS)
    trials = tables.get("The leg swung against the tank", [[]])[0]
    checks.check("%d trials played" % lv.TRIALS, len(trials) == lv.TRIALS, detail="%d" % len(trials))
    swung = [t for t in trials if (lv.metres(t["top speed"]) or 0) >= SWUNG_MIN]
    checks.check("the servo swung the leg in every trial: over %g m/s" % SWUNG_MIN, len(swung) == len(trials),
                 detail=", ".join(t["top speed"] for t in trials))
    r = lv.row(tables, "Over the trials")
    if r is None:
        checks.check("the trials summed up", False, detail="not read")
        return
    if fixed:
        checks.check("never broken", r["broke apart"].startswith("0 of"), fix=True, detail=r["broke apart"])
        top = lv.metres(r["top speed: highest"])
        checks.check("never thrown hard: under %g m/s" % FIX_TOP_MAX, top is not None and top < FIX_TOP_MAX,
                     fix=True, detail=r["top speed: highest"])


if __name__ == "__main__":
    lv.validate_main(__doc__.splitlines()[0], validate)
