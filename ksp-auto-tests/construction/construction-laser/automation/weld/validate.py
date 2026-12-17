"""Validates the results of "Checking an engineer attaching a part, in French", from the Markdown of extract.py
alone.

    python extract.py ../../checking/weld/weld-fix.txt ../../checking/weld/weld-fix.log.gz > out.md
    python validate.py out.md --install fix

--install names the install the run was played in, and so the claims checked:

    stock   without this mod: the cone is attached, but Bill never welds it: he stays idle, and KSP.log reads
            "Kerbal is not an engineer!" once
    fix     with this mod as installed: Bill turns to the cone, then welds it, and stands idle again; KSP.log never
            reads "Kerbal is not an engineer!", and tells the four stock methods this mod patched

One PASS or FAIL per claim, exit code 0 when every claim passes. The claims marked (fix) are what this mod promises:
the results of a run without it, checked with --install fix, fail on those only; any other failing means the protocol
is broken. Python 3 alone.
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import constructionlaser  # noqa: E402
from constructionlaser import ksptest  # noqa: E402


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("markdown", help="what extract.py wrote")
    parser.add_argument("--install", required=True, choices=sorted(constructionlaser.INSTALLS))
    options = parser.parse_args()
    cl = constructionlaser
    tables = cl.read_markdown(options.markdown)
    checks = ksptest.Checks()
    fixed = options.install in cl.WITH_THIS_MOD

    cl.check_common(checks, tables, options.install)
    runs = tables.get("Bill after the click that attaches the cone", [[]])[0]
    states = [r["state"] for r in runs]
    weld = cl.row(tables, "The weld")
    detail = "%s; welding %s; %s error line(s)" % (" > ".join(states) or "not read", weld.get("welding"),
                                                   weld.get("Kerbal is not an engineer!"))
    checks.check("Bill read for %d s after the click" % cl.SAMPLE_S,
                 bool(runs) and (cl.first(runs[-1]["to"]) or 0) >= cl.SAMPLE_S - 1, detail=detail)
    if not fixed:
        checks.check("Bill stays idle: he never turns to the cone nor welds it",
                     bool(states) and all(s.startswith("Idle") for s in states), detail=detail)
        checks.check("KSP.log: Kerbal is not an engineer! once", weld.get("Kerbal is not an engineer!") == "1",
                     detail=detail)
    else:
        checks.check("Bill turns to the cone, welds it for %g s at least, then stands idle again" % cl.WELD_MIN_S,
                     [s for s in states if not s.startswith("Idle")] == [cl.TURN_STATE, cl.WELD_STATE]
                     and states[-1].startswith("Idle") and (cl.first(weld.get("welding")) or 0) >= cl.WELD_MIN_S,
                     fix=True, detail=detail)
        checks.check("KSP.log: never Kerbal is not an engineer!", weld.get("Kerbal is not an engineer!") == "0",
                     fix=True, detail=detail)
    checks.exit()


if __name__ == "__main__":
    main()
