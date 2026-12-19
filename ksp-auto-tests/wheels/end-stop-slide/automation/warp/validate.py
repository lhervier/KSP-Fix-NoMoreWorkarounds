"""Validates the results of "A rover on its end-stops after a time warp", from the Markdown of extract.py alone.

    python extract.py warp-fix.txt warp-fix.log.gz > out.md
    python validate.py out.md --install fix

--install names the install the run was played in, and so the claims checked:

    stock   without this mod: the rover slides down the slope, as before the warp
    fix     with this mod as installed: the tyres read the whole weight after the warp, and the rover holds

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

# After the warp, with End-Stop Slide off, the rover slid down at 0.88 m/s; with this mod, 0.001 m/s at the top, up
# to 0.54 mm/s over the last 10 s, the tyres reading 99 % of the weight (2026-11-25).
SLIDES_MIN = 0.3
FIX_SHARE_MIN = 0.9
HOLDS_MAX = 0.02
REST_MAX = 0.001


def validate(checks, tables, fixed, install):
    ess.check_common(checks, tables, install, 1, [ess.SECONDS[ess.WARP]])
    r = ess.row(tables, "After the warp")
    checks.check("sampled after the warp", r is not None, detail="not read" if r is None else "")
    if r is None:
        return
    top = ess.metres(r["top speed from %d s" % ess.SETTLE_S])
    parts = r["parts"].split(" of ")
    checks.check("every part kept", len(parts) == 2 and parts[0] == parts[1], detail=r["parts"])
    if not fixed:
        checks.check("it slides down, brakes on: over %g m/s" % SLIDES_MIN, top is not None and top > SLIDES_MIN,
                     detail=r["top speed from %d s" % ess.SETTLE_S])
    else:
        checks.check("every wheel on its end-stop half the time at least",
                     (ess.share(r["all wheels on their end-stops"]) or 0) >= 0.5,
                     detail=r["all wheels on their end-stops"])
        share = ess.share(r["share of the weight"])
        checks.check("the tyres read %g %% of the weight at least" % (FIX_SHARE_MIN * 100),
                     share is not None and share >= FIX_SHARE_MIN, fix=True, detail=r["share of the weight"])
        checks.check("it holds: under %g m/s" % HOLDS_MAX, top is not None and top < HOLDS_MAX, fix=True,
                     detail=r["top speed from %d s" % ess.SETTLE_S])
        tail = ess.metres(r["top speed, last %d s" % ess.LAST_SECONDS])
        checks.check("at rest at the end: under %g mm/s" % (REST_MAX * 1000), tail is not None and tail < REST_MAX,
                     fix=True, detail=r["top speed, last %d s" % ess.LAST_SECONDS])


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
