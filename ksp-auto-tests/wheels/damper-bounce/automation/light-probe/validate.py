"""Validates the results of "Checking the culprit: a light probe on the runway", from the Markdown of extract.py alone.

    python extract.py light-probe-fix.txt light-probe-fix.log.gz > out.md
    python validate.py out.md --install fix

--install names the install the run was played in, and so the claims checked:

    stock   without this mod: the probe leaves the runway, no leg on the ground most of the time
    fix     with this mod as installed: it settles on its legs and stays there, still and whole

One PASS or FAIL per claim, exit code 0 when every claim passes. The claims marked (fix) are what this mod promises:
the results of a run without it, checked with --install fix, fail on those only; any other failing means the protocol
is broken. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import lightvessels as lv  # noqa: E402

# Without this mod, no leg on the ground 99 % of 20 s, at up to 101 m/s; with it, never off the ground, sinking onto its
# legs at up to 0.56 m/s straight down within the first half second, then 1.9 mm/s at most (2026-12-20).
STOCK_OFF_MIN = 0.5
STOCK_TOP_MIN = 3
FIX_SETTLED_MAX = 0.05


def validate(checks, tables, fixed, install):
    lv.check_common(checks, tables, install, 1, [lv.SECONDS[lv.PROBE]])
    r = lv.row(tables, "Launched onto the runway")
    checks.check("the probe sampled", r is not None, detail="not read" if r is None else "")
    if r is None:
        return
    off = lv.share(r["no leg on the ground"])
    top = lv.metres(r["top speed"])
    if not fixed:
        checks.check("it leaves the runway: no leg on the ground %g %% of the time at least" % (STOCK_OFF_MIN * 100),
                     off is not None and off >= STOCK_OFF_MIN, detail=r["no leg on the ground"])
        checks.check("it goes fast: over %g m/s" % STOCK_TOP_MIN, top is not None and top > STOCK_TOP_MIN,
                     detail=r["top speed"])
    else:
        checks.check("it never leaves the ground", off == 0, fix=True, detail=r["no leg on the ground"])
        settled = lv.metres(r["top speed from %d s" % lv.SETTLE_S])
        checks.check("it settles on its legs: under %g mm/s from %d s on" % (FIX_SETTLED_MAX * 1000, lv.SETTLE_S),
                     settled is not None and settled < FIX_SETTLED_MAX, fix=True,
                     detail=r["top speed from %d s" % lv.SETTLE_S])
        parts = r["parts"].split(" of ")
        checks.check("every part kept: %d" % lv.PARTS[lv.PROBE], parts[0] == str(lv.PARTS[lv.PROBE]), fix=True,
                     detail=r["parts"])


if __name__ == "__main__":
    lv.validate_main(__doc__.splitlines()[0], validate)
