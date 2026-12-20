"""Validates the results of "Features: a spring set in the part's window", from the Markdown of extract.py alone.

    python extract.py by-hand-fix.txt by-hand-fix.log.gz > out.md
    python validate.py out.md --install fix

What it checks: the wheel set in its window and its symmetry counterpart take the spring typed and are marked set by
hand, the other pair is left as it was, and the piece shows BY HAND. One PASS or FAIL per claim, exit code 0 when every
claim passes. A Features page checks what this mod adds: it is played with this mod only. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import fixedtuning as ft  # noqa: E402


AS_SAVED = 29.5


def validate(checks, tables, fixed, install):
    ft.check_on(checks, tables)
    before = ft.step(tables, "The piece", "loaded")
    checks.check("as saved: not by hand", before is not None and before["by hand"] == "no", detail=str(before))
    after = ft.wheels(tables, "set by hand")
    for wheel in ft.PAIRS[0]:
        w = after.get(str(wheel))
        checks.check("%d (the pair set): %g kN/m, set by hand" % (wheel, ft.BY_HAND_SPRING), w is not None
                     and abs((ft.first(w["spring"]) or 0) - ft.BY_HAND_SPRING) < 0.5 and w["set"] == "manual",
                     detail=str(w and (w["spring"], w["set"])))
    for wheel in ft.PAIRS[1]:
        w = after.get(str(wheel))
        checks.check("%d (the other pair): left at %g kN/m, not by hand" % (wheel, AS_SAVED), w is not None
                     and abs((ft.first(w["spring"]) or 0) - AS_SAVED) < 0.5 and w["set"] != "manual",
                     detail=str(w and (w["spring"], w["set"])))
    piece = ft.step(tables, "The piece", "set by hand")
    checks.check("the piece shows BY HAND", piece is not None and piece["by hand"] == "yes", detail=str(piece))


if __name__ == "__main__":
    ft.validate_main(__doc__.splitlines()[0], validate)
