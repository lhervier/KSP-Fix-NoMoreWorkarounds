"""Validates the results of "Checking the culprit: launching from a launch pad of Making History", from the Markdown
of extract.py alone.

    python extract.py ../../checking/launch-pad/launches-fix.txt ../../checking/launch-pad/launches-fix.log.gz > out.md
    python validate.py out.md --install fix

--install names the install the run was played in, and so the claims checked:

    stock   without this mod: the launch pad sets itself from a rounded position, and its deck is not at the same
            height from one session to the next
    fix     with this mod as installed: the deck at the same height at every launch, and the launch pad never lifts
            itself

One PASS or FAIL per claim, exit code 0 when every claim passes. The claims marked (fix) are what this mod promises:
the results of a run without it, checked with --install fix, fail on those only; any other failing means the
protocol is broken. Python 3 alone.
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from statics import ksptest  # noqa: E402

SESSIONS = 6
# The deck of the launch pad stands metres above the ground the game flattens around it: a line whose Difference reads
# less than a metre was not taken on the deck.
DECK_MM = 1000.0
# Without this mod, the deck spread over 592.8 mm in the six sessions played before the scripts, a float step 62.5 mm
# at that distance from the centre of Kerbin: a tenth of a step says it did not come back at the same height.
STOCK_STEPS = 0.1
# With this mod, the deck read the same height at every launch, within 0.001 mm, before the scripts. A tenth of a
# millimetre leaves room.
FIX_MM = 0.1


def first(cell):
    """The number a cell starts with: "62.5 mm" → 62.5, "+3,720.300" → 3720.3; None when it holds none."""
    return ksptest.number((cell or "").split(" ")[0].strip("*"))


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("markdown", help="what extract.py wrote")
    parser.add_argument("--install", required=True, choices=["stock", "fix"])
    options = parser.parse_args()
    with open(options.markdown, encoding="utf-8") as f:
        tables = ksptest.read_tables(f.read())
    checks = ksptest.Checks()
    fixed = options.install == "fix"

    sessions = tables.get("KSP.log", [[]])[0]
    checks.check("%d sessions of KSP, a KSP.log each" % SESSIONS, len(sessions) == SESSIONS,
                 detail="%d" % len(sessions))
    wanted = "1" if fixed else "0"
    wrong = [r["session"] for r in sessions if r["Statics installed"] != wanted]
    checks.check("KSP.log: Statics fix installed %s time(s) in each session" % wanted, sessions and not wrong,
                 fix=fixed, detail="not at session %s" % ", ".join(wrong) if wrong else "all")
    exploded = [r["session"] for r in sessions if r["Exploded"] != "0"]
    checks.check("KSP.log: no part explodes", not exploded,
                 detail="at session %s" % ", ".join(exploded) if exploded else "none")

    launches = tables.get("Launches", [[]])[0]
    off = ["session %s (%s mm, %s)" % (r["session"], r["*Difference* (mm)"], r["situation"]) for r in launches
           if (ksptest.number(r["*Difference* (mm)"]) or 0) < DECK_MM or r["situation"] not in ("PRELAUNCH", "LANDED")]
    checks.check("a launch at each session, the capsule on the deck: Difference above %g mm" % DECK_MM,
                 len(launches) == SESSIONS and not off, detail=", ".join(off) or "%d launches" % len(launches))

    series = {r["what"]: r["value"] for r in tables.get("Over the launches", [[]])[0]}
    spread = first(series.get("*Difference*, spread"))
    step = first(series.get("float step there"))
    lifted = sum(int(r["launch pad lifted"]) for r in sessions if r["launch pad lifted"].isdigit())
    if not fixed:
        checks.check("the deck at another height from one session to the next: it spreads over more than %g float "
                     "step" % STOCK_STEPS, spread is not None and step and spread > STOCK_STEPS * step,
                     detail="%s mm (step %s mm)" % (spread, step))
    else:
        checks.check("the deck at the same height at every launch: within %g mm" % FIX_MM,
                     spread is not None and spread <= FIX_MM, fix=True, detail="%s mm" % spread)
        checks.check("the launch pad never lifts itself", lifted == 0, fix=True, detail="%d time(s)" % lifted)
    checks.exit()


if __name__ == "__main__":
    main()
