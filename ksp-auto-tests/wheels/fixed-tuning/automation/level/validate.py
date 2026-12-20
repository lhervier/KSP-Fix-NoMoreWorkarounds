"""Validates the results of "Features: level on the ground", from the Markdown of extract.py alone.

    python extract.py level-fix.txt level-fix.log.gz > out.md
    python validate.py out.md --install fix

What it checks: the springs made too stiff raise the warning; Level on the ground brings every wheel back to the
compression aimed at, lights Level and puts Full and Dry out; the warning goes. One PASS or FAIL per claim, exit code 0
when every claim passes. A Features page checks what this mod adds: it is played with this mod only. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import fixedtuning as ft  # noqa: E402

# Levelled on Eve in 3 passes, every wheel at 33 % (2026-12-20).
AIM, WITHIN = 33, 3


def validate(checks, tables, fixed, install):
    ft.check_on(checks, tables)
    stiff = ft.step(tables, "The warning", "too stiff")
    checks.check("too stiff: the warning names 4 wheels, the icon marked", stiff is not None
                 and stiff["too stiff"] == "4" and stiff["icon marked"] == "yes",
                 detail=str(stiff and (stiff["too stiff"], stiff["icon marked"])))
    level = tables.get("The levelling", [[]])[0]
    status = level[0]["status"] if level else "not read"
    checks.check("the levelling ends levelled", status.startswith("done: Levelled"), detail=status)
    after = ft.wheels(tables, "levelled")
    off = [w for w in after.values() if abs((ft.first(w["compression"]) or 0) - AIM) > WITHIN or w["set"] != "level"]
    checks.check("every wheel at %d %% (within %d) and set by the levelling" % (AIM, WITHIN),
                 len(after) == 4 and not off,
                 detail="; ".join("%s %s %s" % (k, w["compression"], w["set"]) for k, w in sorted(after.items())))
    piece = ft.step(tables, "The piece", "levelled")
    checks.check("Level lit, Full and Dry out", piece is not None and piece["Level lit"] == "yes"
                 and piece["Full lit"] == "no" and piece["Dry lit"] == "no", detail=str(piece))
    gone = ft.step(tables, "The warning", "levelled")
    checks.check("the warning gone, the icon back", gone is not None and gone["too stiff"] == "0"
                 and gone["too soft"] == "0" and gone["icon marked"] == "no", detail=str(gone))


if __name__ == "__main__":
    ft.validate_main(__doc__.splitlines()[0], validate)
