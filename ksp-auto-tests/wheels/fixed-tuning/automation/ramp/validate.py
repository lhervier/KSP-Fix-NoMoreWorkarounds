"""Validates the results of "Features: a change of spring spread over time", from the Markdown of extract.py alone.

    python extract.py ramp-fix.txt ramp-fix.log.gz > out.md
    python validate.py out.md --install fix

What it checks: each wheel's spring goes from 29.5 to 600 kN/m over many physics steps, never in one jump, and no wheel
breaks. One PASS or FAIL per claim, exit code 0 when every claim passes. A Features page checks what this mod adds: it
is played with this mod only. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import fixedtuning as ft  # noqa: E402

# The ramp of this rover: 3 periods of 2 pi sqrt(0.064 t / 29.5 kN/m), 0.88 s, 44 steps of 0.02 s. Set at once, the
# spring jumped from 29.5 to 600 in one step, and three wheels broke (2026-12-20).
START, END = 29.5, ft.RAMP_TO
STEPS_MIN, RAMP_MIN, STEP_MAX = 20, 0.5, 1.5


def validate(checks, tables, fixed, install):
    ft.check_on(checks, tables)
    found = tables.get("The springs, step by step", [[]])[0]
    checks.check("4 wheels read", len(found) == 4, detail=str(len(found)))
    for w in found:
        start, end = ft.first(w["spring at the start"]), ft.first(w["spring at the end"])
        checks.check("%s: from %g to %g kN/m" % (w["wheel"], START, END), start is not None and end is not None
                     and abs(start - START) < 1 and abs(end - END) < 1,
                     detail="%s to %s" % (w["spring at the start"], w["spring at the end"]))
        checks.check("%s: over %d steps and %g s at least" % (w["wheel"], STEPS_MIN, RAMP_MIN),
                     int(w["steps in between"]) >= STEPS_MIN and (ft.first(w["ramp"]) or 0) >= RAMP_MIN,
                     detail="%s steps, %s" % (w["steps in between"], w["ramp"]))
        checks.check("%s: never more than x%g in a step" % (w["wheel"], STEP_MAX),
                     (ft.first(w["largest step"]) or 99) <= STEP_MAX, detail=w["largest step"])
        checks.check("%s: not broken" % w["wheel"], w["broken"] == "no", detail=w["broken"])
    r = ft.row(tables, "The rover")
    checks.check("every part kept: %d" % ft.PARTS[ft.ROVER], r is not None
                 and r["parts"].split(" of ")[0] == str(ft.PARTS[ft.ROVER]), detail=str(r and r["parts"]))


if __name__ == "__main__":
    ft.validate_main(__doc__.splitlines()[0], validate)
