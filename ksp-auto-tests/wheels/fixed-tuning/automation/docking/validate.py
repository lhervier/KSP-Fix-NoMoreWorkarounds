"""Validates the results of "Checking the culprit: a rover docking to a base standing on girders", from the Markdown of
extract.py alone.

    python extract.py docking-fix.txt docking-fix.log.gz > out.md
    python validate.py out.md --install fix

--install names the install the run was played in, and so the claims checked:

    stock   without this mod: as it docks, the rover is thrown up, and its wheels break or leave the ground
    fix     with this mod as installed: it docks and stays where it is, its springs kept, every wheel whole and on the
            ground

One PASS or FAIL per claim, exit code 0 when every claim passes. The claims marked (fix) are what this mod promises:
the results of a run without it, checked with --install fix, fail on those only; any other failing means the protocol
is broken. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import fixedtuning as ft  # noqa: E402

# Without this mod, the springs from 25 and 40 kN/m to 1250 to 3847 kN/m as it docks, the two rear wheels broken, three
# wheels off the ground, up or down at 0.45 m/s, still at 0.36 m/s over the last 10 s; with it, the springs kept at
# 71.2 kN/m, 11.5 mm/s up or down at most, 2.8 mm/s over the last 10 s (2026-12-28). Thrown, the rover may also lose a
# part: a probe core exploded in one run (2027-01-01).
STOCK_THROWN = 0.3
FIX_VERTICAL_MAX = 0.1
FIX_TAIL_MAX = 0.01
# How much a spring may move across the docking, with this mod: the ramp of a change it does not make.
SPRING_TOLERANCE = 0.01


def validate(checks, tables, fixed, install):
    ft.check_common(checks, tables, install, 1, [ft.SECONDS[ft.DOCK]])
    r = ft.row(tables, "The docking")
    checks.check("the rover docked", r is not None and r["docked"] == "yes",
                 detail="not read" if r is None else r["docked"])
    if r is None:
        return
    checks.check("one craft at the end", r["craft at the end"] == "1", detail=r["craft at the end"])
    broken, grounded = int(r["wheels broken"]), int(r["wheels on the ground at the end"])
    vertical, tail = ft.metres(r["top vertical speed after"]), ft.metres(r["top speed, last %d s" % ft.DOCKED_TAIL_S])
    if not fixed:
        checks.check("it is thrown: a wheel broken or off the ground, or over %g m/s up or down" % STOCK_THROWN,
                     broken > 0 or grounded < len(ft.DOCK_WHEELS) or (vertical or 0) > STOCK_THROWN,
                     detail="%d broken, %d on the ground, %s" % (broken, grounded, r["top vertical speed after"]))
        return
    checks.check("every part kept: %d" % ft.DOCKED_PARTS, r["parts at the end"] == str(ft.DOCKED_PARTS), fix=True,
                 detail=r["parts at the end"])
    checks.check("no wheel broken", broken == 0, fix=True, detail=r["wheels broken"])
    checks.check("every wheel on the ground at the end", grounded == len(ft.DOCK_WHEELS), fix=True,
                 detail=r["wheels on the ground at the end"])
    checks.check("it is not thrown: under %g m/s up or down" % FIX_VERTICAL_MAX,
                 vertical is not None and vertical < FIX_VERTICAL_MAX, fix=True, detail=r["top vertical speed after"])
    checks.check("it stays where it is: under %g mm/s over the last %d s" % (FIX_TAIL_MAX * 1000, ft.DOCKED_TAIL_S),
                 tail is not None and tail < FIX_TAIL_MAX, fix=True,
                 detail=r["top speed, last %d s" % ft.DOCKED_TAIL_S])
    wheels = ft.rows_of_table(tables, "The wheels")
    kept = [w for w in wheels if ft.first(w["spring before"]) and ft.first(w["spring at the end"])
            and abs(ft.first(w["spring at the end"]) / ft.first(w["spring before"]) - 1) <= SPRING_TOLERANCE]
    checks.check("every spring kept across the docking",
                 len(wheels) == len(ft.DOCK_WHEELS) and len(kept) == len(wheels), fix=True, detail=", ".join("%s → %s" % (w["spring before"], w["spring at the end"]) for w in wheels))


if __name__ == "__main__":
    ft.validate_main(__doc__.splitlines()[0], validate)
