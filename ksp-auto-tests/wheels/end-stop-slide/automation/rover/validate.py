"""Validates the results of "Checking the culprit: a rover on its end-stops", from the Markdown of extract.py alone.

    python extract.py rover-fix.txt rover-fix.log.gz > out.md
    python validate.py out.md --install fix

--install names the install the run was played in, and so the claims checked:

    stock   without this mod: on its end-stops, the tyres read a fraction of the rover's weight: it slides across
                its heading on flat ground, and down the slope, brakes on
    fix     with this mod as installed: the tyres read the whole weight: it holds its line, and holds on the
                slope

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

# Without this mod, on flat ground above 20 m/s, the tyres read 0 % of the rover's weight (median) and it went
# 0.17 to 0.26 m/s across its heading (95th percentile), 0.10 m/s in a later run (2027-01-01); with it, 99 % and 0.04 to
# 0.05 m/s (2026-11-25, 2027-01-01). One bound parts the two.
STOCK_SHARE_MAX = 0.2
STOCK_ACROSS_MIN = 0.08
FIX_SHARE_MIN = 0.9
FIX_ACROSS_MAX = 0.08
# Above 20 m/s for 10 s at least: 250 samples.
MOVING_STEPS_MIN = 250
# On the slope, without this mod, the rover slid down at up to 1.5 m/s; with it, 0.003 m/s at the top, up to 0.41 mm/s
# over the last 10 s (2026-11-25); its springs softened on the slope, 0.34 m/s as it sinks onto its end-stops in the
# first second, then up to 0.7 mm/s (2026-12-19).
SLIDES_MIN = 0.3
HOLDS_MAX = 0.02
REST_MAX = 0.001


def validate(checks, tables, fixed, install):
    ess.check_common(checks, tables, install, 2, [ess.DRIVE_SAMPLED_S, ess.SECONDS[ess.SLOPE]])
    drive = ess.row(tables, "Driven on flat ground")
    checks.check("driven on flat ground", drive is not None, detail="not read" if drive is None else "")
    if drive is not None:
        median = ess.share(drive["share of the weight (5th, median, 95th)"].split(", ")[1])
        across = ess.metres(drive["speed across the heading (95th)"])
        steps = ksptest.number(drive["steps above %d m/s" % ess.MOVING_MIN]) or 0
        checks.check("driven above %d m/s for %d samples at least" % (ess.MOVING_MIN, MOVING_STEPS_MIN),
                     steps >= MOVING_STEPS_MIN, detail=drive["steps above %d m/s" % ess.MOVING_MIN])
        checks.check("on flat ground, every wheel on its end-stop half the time at least",
                     (ess.share(drive["all wheels on their end-stops"]) or 0) >= 0.5,
                     detail=drive["all wheels on their end-stops"])
        if not fixed:
            checks.check("on flat ground, the tyres read under %g %% of the weight" % (STOCK_SHARE_MAX * 100),
                         median is not None and median < STOCK_SHARE_MAX,
                         detail=drive["share of the weight (5th, median, 95th)"])
            checks.check("on flat ground, it slides across its heading: over %g m/s" % STOCK_ACROSS_MIN,
                         across is not None and across > STOCK_ACROSS_MIN,
                         detail=drive["speed across the heading (95th)"])
        else:
            checks.check("on flat ground, the tyres read %g %% of the weight at least" % (FIX_SHARE_MIN * 100),
                         median is not None and median >= FIX_SHARE_MIN, fix=True,
                         detail=drive["share of the weight (5th, median, 95th)"])
            checks.check("on flat ground, it holds its line: under %g m/s across its heading" % FIX_ACROSS_MAX,
                         across is not None and across < FIX_ACROSS_MAX, fix=True,
                         detail=drive["speed across the heading (95th)"])
    slope = ess.row(tables, "Braked on the slope")
    checks.check("braked on the slope", slope is not None, detail="not read" if slope is None else "")
    if slope is None:
        return
    top = ess.metres(slope["top speed from %d s" % ess.SETTLE_S])
    parts = slope["parts"].split(" of ")
    checks.check("on the slope, every part kept", len(parts) == 2 and parts[0] == parts[1], detail=slope["parts"])
    if not fixed:
        checks.check("on the slope, it slides down, brakes on: over %g m/s" % SLIDES_MIN,
                     top is not None and top > SLIDES_MIN, detail=slope["top speed from %d s" % ess.SETTLE_S])
    else:
        checks.check("on the slope, every wheel on its end-stop half the time at least",
                     (ess.share(slope["all wheels on their end-stops"]) or 0) >= 0.5,
                     detail=slope["all wheels on their end-stops"])
        share = ess.share(slope["share of the weight"])
        checks.check("on the slope, the tyres read %g %% of the weight at least" % (FIX_SHARE_MIN * 100),
                     share is not None and share >= FIX_SHARE_MIN, fix=True, detail=slope["share of the weight"])
        checks.check("on the slope, it holds: under %g m/s" % HOLDS_MAX, top is not None and top < HOLDS_MAX,
                     fix=True, detail=slope["top speed from %d s" % ess.SETTLE_S])
        tail = ess.metres(slope["top speed, last %d s" % ess.LAST_SECONDS])
        checks.check("on the slope, at rest at the end: under %g mm/s" % (REST_MAX * 1000),
                     tail is not None and tail < REST_MAX, fix=True,
                     detail=slope["top speed, last %d s" % ess.LAST_SECONDS])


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
