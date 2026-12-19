"""Validates the results of "A landing leg placed alone", from the Markdown of extract.py alone.

    python extract.py landing-leg-fix.txt landing-leg-fix.log.gz > out.md
    python validate.py out.md --install fix

--install names the install the run was played in; the claims are the same in both, but for this mod's own lines in
KSP.log: the leg set down alone tips over onto its side and comes to rest next to where it was set down, never thrown,
never destroyed.

One PASS or FAIL per claim, exit code 0 when every claim passes. The claims marked (fix) are this mod's lines in
KSP.log: the results of a run without it, checked with --install fix, fail on those only; any other failing means the
protocol is broken, or this mod changed what KSP does. Python 3 alone.
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import damperbounce  # noqa: E402
from damperbounce import ksptest  # noqa: E402

# On stock alone, the leg tipped over at 4.9 m/s at most (2026-10-30), at 2.45 m/s over the ground, and lay still
# after a second (2026-12-19); with this mod, 2.43 m/s, rocking on its side at up to 0.18 m/s for 30 s before it lay
# still (2026-12-18 and 19). A leg the damper throws leaves at tens of metres per second, and rises a few metres.
TOP_MAX = 8.0
HIGH_MAX = 1.0
MOVED_MAX = 5.0
SLOW_MAX = 0.1
# The dampers of the lander's eight legs are bounded as the save loads.
BOUNDED_MIN = 1


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("markdown", help="what extract.py wrote")
    parser.add_argument("--install", required=True, choices=sorted(damperbounce.INSTALLS))
    options = parser.parse_args()
    tables = damperbounce.read_markdown(options.markdown)
    checks = ksptest.Checks()
    page = damperbounce.LEG
    log = damperbounce.check_common(checks, tables, options.install, page, 1, BOUNDED_MIN)
    title = damperbounce.TITLES[damperbounce.LEG_SCENE]
    row = damperbounce.runs(tables, page).get(title)
    checks.check("the leg set down and sampled", row is not None and row["top"] is not None)
    if row is None:
        checks.exit()
    cells = row["cells"]
    damperbounce.check_parts(checks, row, title)
    checks.check("KSP.log: no part exploded", log.get("exploded") == "0", detail=log.get("exploded", "not read"))
    checks.check("the leg is not thrown: under %g m/s" % TOP_MAX, row["top"] < TOP_MAX, detail=cells["top speed"])
    checks.check("the leg is not thrown: it never rises %g m over where it was set down" % HIGH_MAX,
                 row["high"] is not None and row["high"] < HIGH_MAX, detail=cells["highest rise"])
    checks.check("the leg slows down to rest: under %g m/s over the last %d s" % (
        SLOW_MAX, damperbounce.LAST_SECONDS[page]), row["tail"] is not None and row["tail"] < SLOW_MAX,
        detail=cells["top speed, last %d s" % damperbounce.LAST_SECONDS[page]])
    moved = (tables.get("Where the leg ended", [[]])[0] or [{}])[0].get("from where it was set down")
    checks.check("the leg ends within %g m of where it was set down" % MOVED_MAX,
                 damperbounce.first(moved) is not None and damperbounce.first(moved) < MOVED_MAX,
                 detail=moved or "not read")
    checks.exit()


if __name__ == "__main__":
    main()
