"""Validates the results of "Checking the culprit: a light rover on Eve", from the Markdown of extract.py alone.

    python extract.py light-rover-fix.txt light-rover-fix.log.gz > out.md
    python validate.py out.md --install fix

--install names the install the run was played in, and so the claims checked:

    stock   without this mod: the rover bounces on its wheels and does not come to rest
    fix     with this mod as installed: it stays on its wheels, still

One PASS or FAIL per claim, exit code 0 when every claim passes. The claims marked (fix) are what this mod promises:
the results of a run without it, checked with --install fix, fail on those only; any other failing means the protocol
is broken. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import lightvessels as lv  # noqa: E402

# Without this mod, up to 2.0 to 3.3 m/s, no wheel on the ground 32 to 65 % of 30 s, still 1.0 to 3.3 m/s over the
# last 10 s; with it, 0.05 m/s at most, never off the ground, under 0.16 mm/s over the last 10 s (the page before its
# scripts, 2026-11).
STOCK_TOP_MIN = 0.5
STOCK_OFF_MIN = 0.1
FIX_TOP_MAX = 0.2
FIX_TAIL_MAX = 0.005


def validate(checks, tables, fixed, install):
    lv.check_common(checks, tables, install, 1, [lv.SECONDS[lv.ROVER]])
    r = lv.row(tables, "Loaded on Eve")
    checks.check("the rover sampled", r is not None, detail="not read" if r is None else "")
    if r is None:
        return
    off = lv.share(r["no wheel on the ground"])
    top = lv.metres(r["top speed"])
    tail = lv.metres(r["top speed, last %d s" % lv.LAST_SECONDS])
    if not fixed:
        checks.check("it bounces: over %g m/s" % STOCK_TOP_MIN, top is not None and top > STOCK_TOP_MIN,
                     detail=r["top speed"])
        checks.check("no wheel on the ground %g %% of the time at least" % (STOCK_OFF_MIN * 100),
                     off is not None and off >= STOCK_OFF_MIN, detail=r["no wheel on the ground"])
    else:
        checks.check("it never leaves the ground", off == 0, fix=True, detail=r["no wheel on the ground"])
        checks.check("it stays still: under %g m/s" % FIX_TOP_MAX, top is not None and top < FIX_TOP_MAX, fix=True,
                     detail=r["top speed"])
        checks.check("at rest over the last %d s: under %g mm/s" % (lv.LAST_SECONDS, FIX_TAIL_MAX * 1000),
                     tail is not None and tail < FIX_TAIL_MAX, fix=True,
                     detail=r["top speed, last %d s" % lv.LAST_SECONDS])
    parts = r["parts"].split(" of ")
    checks.check("every part kept: %d" % lv.PARTS[lv.ROVER], parts[0] == str(lv.PARTS[lv.ROVER]), detail=r["parts"])


if __name__ == "__main__":
    lv.validate_main(__doc__.splitlines()[0], validate)
