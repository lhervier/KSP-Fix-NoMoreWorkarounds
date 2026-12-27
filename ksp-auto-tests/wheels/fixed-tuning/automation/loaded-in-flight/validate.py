"""Validates the results of "Checking the culprit: a plane loaded in the air", from the Markdown of extract.py alone.

    python extract.py loaded-in-flight-mechjeb-fix.txt loaded-in-flight-mechjeb-fix.log.gz > out.md
    python validate.py out.md --install mechjeb-fix

--install names the install the run was played in, and so the claims checked:

    mechjeb-stock   without this mod: the gears have no spring as they touch, and the plane bounces
    mechjeb-fix     with this mod as installed: the springs are there, and it stays on the runway

One PASS or FAIL per claim, exit code 0 when every claim passes. The claims marked (fix) are what this mod promises:
the results of a run without it, checked with --install mechjeb-fix, fail on those only; any other failing means the
protocol is broken. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import fixedtuning as ft  # noqa: E402

# Without this mod, back in the air for 4.7 to 5.4 s, the main gears pushed in by 99 to 104 % of their travel, nothing of
# the 1.50 m/s lost at the third step; with it, never back in the air, 72 %, 0.90 m/s at the third step (2026-12-27).
TOUCH = (58, 62)
SINK_MAX = 2
BOUNCE_S = 1
MAIN_MAX = 90
# The share of its vertical speed the plane has lost at the third step: with this mod, at least; without it, at most.
LOST_FIX, LOST_STOCK = 0.2, 0.05


def validate(checks, tables, fixed, install):
    ft.check_common(checks, tables, install, 1, [ft.SECONDS[ft.PLANE]])
    r = ft.row(tables, "The landing")
    steps = ft.row(tables, "Sinking, m/s, at the first steps")
    if r is None or steps is None:
        checks.check("the plane touched", False, detail="not read")
        return
    speed, sink = ft.first(r["speed at the touch"]), ft.first(r["sinking at"])
    checks.check("it touches at %g to %g m/s, sinking at less than %g m/s" % (TOUCH + (SINK_MAX,)),
                 TOUCH[0] <= speed <= TOUCH[1] and sink < SINK_MAX, detail="%s, %s" % (speed, sink))
    checks.check("it keeps its %d parts" % ft.AERIS.parts, r["parts"] == str(ft.AERIS.parts), detail=r["parts"])
    springs = [ft.first(row["spring"]) for row in tables["The springs, one step before the touch"][0]]
    lost = 1 - ft.first(steps["step 3"]) / ft.first(steps["before"])
    air, main = ft.first(r["back in the air"]), ft.first(r["main gears pushed in, at most"])
    if fixed:
        checks.check("every gear has a spring before the touch", all(k > 0 for k in springs), fix=True,
                     detail=str(springs))
        checks.check("it slows down at once: %d %% of its vertical speed lost at the third step" % (LOST_FIX * 100),
                     lost >= LOST_FIX, fix=True, detail="%.0f %%" % (lost * 100))
        checks.check("it does not bounce: back in the air for less than %g s" % BOUNCE_S, air < BOUNCE_S, fix=True,
                     detail=str(air))
        checks.check("its main gears are pushed in by less than %d %%" % MAIN_MAX, main < MAIN_MAX, fix=True,
                     detail=str(main))
    else:
        checks.check("no gear has a spring before the touch", all(k == 0 for k in springs), detail=str(springs))
        checks.check("nothing slows it: under %d %% of its vertical speed lost at the third step" % (LOST_STOCK * 100),
                     lost < LOST_STOCK, detail="%.0f %%" % (lost * 100))
        checks.check("it bounces: back in the air for more than %g s" % BOUNCE_S, air > BOUNCE_S, detail=str(air))


if __name__ == "__main__":
    ft.validate_main(__doc__.splitlines()[0], validate)
