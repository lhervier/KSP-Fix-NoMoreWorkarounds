"""Validates the results of "Checking the culprit: a rover lowered onto its wheels on Eve", from the Markdown of
extract.py alone.

    python extract.py hinge-rover-fix.txt hinge-rover-fix.log.gz > out.md
    python validate.py out.md --install fix

--install names the install the run was played in, and so the claims checked:

    stock   without this mod: its springs left to the game, the rover is kicked up as its wheels touch; set by hand,
            the way a player found, it settles
    fix     with this mod as installed: the rover settles, its springs left to the game

One PASS or FAIL per claim, exit code 0 when every claim passes. The claims marked (fix) are what this mod promises:
the results of a run without it, checked with --install fix, fail on those only; any other failing means the protocol
is broken. Python 3 alone.
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import damperbounce  # noqa: E402
from damperbounce import ksptest  # noqa: E402

# Without this mod, its springs left to the game, 2.7 to 3.1 m/s at the top (2026-11-23, a speed over 1 s); read at
# every other physics step, 5.77 and 7.33 m/s (2026-12-18 and 19). Set by hand, 0.28 to 0.32 m/s (2026-11-23); read at
# every other physics step, 0.88 and 0.79 m/s as its wheels touch, 0.67 mm/s at most over the last 15 s.
KICKED_MIN = 2.5
BY_HAND_TOP_MAX = 1.5
# With this mod, 0.23 to 0.30 m/s at the top, up to 0.09 mm/s over the last 15 s (2026-11-23); read at every other
# physics step, 0.63 and 0.32 m/s (2026-12-18 and 19).
SETTLED_TOP_MAX = 1.0
REST_MAX = 0.01
# Each of the six wheels has its damper bounded.
BOUNDED_MIN = 6


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("markdown", help="what extract.py wrote")
    parser.add_argument("--install", required=True, choices=sorted(damperbounce.INSTALLS))
    options = parser.parse_args()
    tables = damperbounce.read_markdown(options.markdown)
    checks = ksptest.Checks()
    fixed = options.install in damperbounce.WITH_THIS_MOD
    page = damperbounce.HINGE
    found = damperbounce.runs(tables, page)
    # The springs set by hand are played on stock only; a run on stock checked as fix has them too.
    by_hand = damperbounce.TITLES[damperbounce.BY_HAND]
    scenes = [damperbounce.TITLES[damperbounce.HINGE_ROVER]] + ([by_hand] if not fixed or by_hand in found else [])
    damperbounce.check_common(checks, tables, options.install, page, len(scenes), BOUNDED_MIN)
    tail = "top speed, last %d s" % damperbounce.LAST_SECONDS[page]
    for title in scenes:
        row = found.get(title)
        checks.check("%s sampled" % title.lower(), row is not None and row["top"] is not None, detail=str(list(found)))
        if row is None:
            continue
        damperbounce.check_parts(checks, row, title)
        cells = row["cells"]
        if title == by_hand:
            checks.check("%s settles: under %g m/s" % (title, BY_HAND_TOP_MAX), row["top"] < BY_HAND_TOP_MAX,
                         detail=cells["top speed"])
            checks.check("%s at rest at the end: under %g mm/s" % (title, REST_MAX * 1000),
                         row["tail"] is not None and row["tail"] < REST_MAX, detail=cells[tail])
        elif not fixed:
            checks.check("%s is kicked up as its wheels touch: over %g m/s" % (title, KICKED_MIN),
                         row["top"] > KICKED_MIN, detail=cells["top speed"])
        else:
            checks.check("%s settles: under %g m/s" % (title, SETTLED_TOP_MAX), row["top"] < SETTLED_TOP_MAX,
                         fix=True, detail=cells["top speed"])
            checks.check("%s at rest at the end: under %g mm/s" % (title, REST_MAX * 1000),
                         row["tail"] is not None and row["tail"] < REST_MAX, fix=True, detail=cells[tail])
    played = [r for windows in tables.get("The KAL-1000", [[]]) for r in windows]
    checks.check("the KAL-1000 played backwards at full speed, %d time(s)" % len(scenes),
                 len(played) == len(scenes) and all(r["play speed"] == "100" and r["direction"] == "1"
                                                    and r["playing"] == "0" for r in played), detail=str(played))
    checks.exit()


if __name__ == "__main__":
    main()
