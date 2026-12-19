"""Validates the results of "Checking the culprit: a rover softened onto its end-stops", from the Markdown of extract.py alone.

    python extract.py softened-fix.txt softened-fix.log.gz > out.md
    python validate.py out.md --install fix

--install names the install the run was played in, and so the claims checked:

    stock   without this mod: once a wheel rests on its end-stop, its tyre reads less and less of the load,
                down to a fraction of the rover's weight on the softest springs
    fix     with this mod as installed: on its end-stops, the tyres still read the rover's whole weight, and it
                stays still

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

# Without this mod, on the softest springs, the tyres read 0.7 % of the rover's weight (2026-11-25, Spring Strength
# 0.05); with it, 99.4 % at every step.
STOCK_SOFTEST_MAX = 0.2
FIX_SHARE_MIN = 0.9
# With this mod, the rover crept at 0.01 mm/s at every step (2026-11-25).
STILL_MAX = 0.005


def validate(checks, tables, fixed, install):
    ess.check_common(checks, tables, install, 1, [ess.STEP_SECONDS] * len(ess.STEPS_STOCK))
    steps = tables.get("Softened step by step", [[]])[0]
    checks.check("%d steps played" % len(ess.STEPS_STOCK), len(steps) == len(ess.STEPS_STOCK), detail=str(len(steps)))
    if not steps:
        return
    deepest = [ksptest.number(r["deepest compression"]) or 0 for r in steps]
    checks.check("the softest springs put a wheel on its end-stop: compression %g at least" % ess.BOTTOMED,
                 max(deepest) >= ess.BOTTOMED, detail=", ".join(r["deepest compression"] for r in steps))
    shares = [ess.share(r["share of the weight"]) for r in steps]
    if not fixed:
        checks.check("on the softest springs, the tyres read under %g %% of the weight" % (STOCK_SOFTEST_MAX * 100),
                     shares[-1] is not None and shares[-1] < STOCK_SOFTEST_MAX, detail=steps[-1]["share of the weight"])
    else:
        checks.check("at every step, the tyres read %g %% of the weight at least" % (FIX_SHARE_MIN * 100),
                     all(s is not None and s >= FIX_SHARE_MIN for s in shares), fix=True,
                     detail=", ".join(r["share of the weight"] for r in steps))
        speeds = [ess.metres(r["top speed"]) for r in steps]
        checks.check("at every step, the rover stays still: under %g mm/s" % (STILL_MAX * 1000),
                     all(s is not None and s < STILL_MAX for s in speeds), fix=True,
                     detail=", ".join(r["top speed"] for r in steps))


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
