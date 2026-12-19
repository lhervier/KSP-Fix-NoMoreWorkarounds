"""Validates the results of "Checking the culprit: a lander dropped onto its end-stops", from the Markdown of extract.py alone.

    python extract.py lander-fix.txt lander-fix.log.gz > out.md
    python validate.py out.md --install fix

--install names the install the run was played in, and so the claims checked:

    stock   without this mod: at rest on their end-stops, the feet read a fraction of the lander's weight, and it
                creeps
    fix     with this mod as installed: the feet read its weight, and it stays still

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

# It falls 4.6 m: 9.3 m/s at the touch (2026-11-25).
TOUCH_MIN = 5
# A leg on its end-stop 73 to 97 % of the first 3 s, without this mod or with it (2026-11-25).
BOTTOMED_MIN = 0.5
# Without this mod, at rest, the feet read 0 % of the lander's weight, and it crept at 4.2 to 4.7 mm/s; with it, 93 %,
# and up to 0.35 mm/s, back up at 0.33 m/s at most (2026-11-25). Read at every other physics step, the top speed over
# the last 10 s: 50 mm/s without this mod, 1.5 mm/s with it, its feet reading 99.6 % of its weight (2026-12-19).
STOCK_SHARE_MAX = 0.2
CREEPS_MIN = 0.01
FIX_SHARE_MIN = 0.7
REST_MAX = 0.005
BACK_UP_MAX = 1.0
# The lander without its three clamps.
PARTS = 12


def validate(checks, tables, fixed, install):
    ess.check_common(checks, tables, install, 1, [ess.SECONDS[ess.LANDER]])
    r = ess.row(tables, "Let go from its clamps")
    touch = ess.metres(r["speed at the touch"]) if r else None
    checks.check("it falls onto its legs: over %g m/s at the touch" % TOUCH_MIN,
                 touch is not None and abs(touch) > TOUCH_MIN, detail=r["speed at the touch"] if r else "not read")
    if r is None or touch is None:
        return
    first = "a leg on its end-stop, first %d s" % ess.FALL_S
    checks.check("a leg on its end-stop %g %% of the first %d s at least" % (BOTTOMED_MIN * 100, ess.FALL_S),
                 (ess.share(r[first]) or 0) >= BOTTOMED_MIN, detail=r[first])
    parts = r["parts"].split(" of ")
    checks.check("every part of the lander kept: %d" % PARTS, len(parts) == 2 and parts[0] == str(PARTS),
                 detail=r["parts"])
    share = ess.share(r["share of the weight, at rest"])
    tail = ess.metres(r["top speed, last %d s" % ess.LAST_SECONDS])
    if not fixed:
        checks.check("at rest, the feet read under %g %% of the weight" % (STOCK_SHARE_MAX * 100),
                     share is not None and share < STOCK_SHARE_MAX, detail=r["share of the weight, at rest"])
        checks.check("at rest, it creeps: over %g mm/s" % (CREEPS_MIN * 1000), tail is not None and tail > CREEPS_MIN,
                     detail=r["top speed, last %d s" % ess.LAST_SECONDS])
    else:
        checks.check("at rest, the feet read %g %% of the weight at least" % (FIX_SHARE_MIN * 100),
                     share is not None and share >= FIX_SHARE_MIN, fix=True, detail=r["share of the weight, at rest"])
        checks.check("at rest, it stays still: under %g mm/s" % (REST_MAX * 1000),
                     tail is not None and tail < REST_MAX, fix=True,
                     detail=r["top speed, last %d s" % ess.LAST_SECONDS])
        up = ess.metres(r["fastest back up"])
        checks.check("the legs catch it: back up at under %g m/s" % BACK_UP_MAX, up is not None and up < BACK_UP_MAX,
                     fix=True, detail=r["fastest back up"])
        off = "no leg on the ground, first %d s" % ess.FALL_S
        checks.check("it never leaves the ground once it has touched", ess.share(r[off]) == 0, fix=True,
                     detail=r[off])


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
