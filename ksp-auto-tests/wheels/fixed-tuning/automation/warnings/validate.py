"""Validates the results of "Features: the warnings in flight", from the Markdown of extract.py alone.

    python extract.py warnings-fix.txt warnings-fix.log.gz > out.md
    python validate.py out.md --install fix

What it checks: no warning on the rover as saved; too stiff, one warning naming the 4 wheels and the icon marked, not
repeated while nothing changes; too soft, a second warning; set for its mass, the warning gone and the icon back. One
PASS or FAIL per claim, exit code 0 when every claim passes. A Features page checks what this mod adds: it is played
with this mod only. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import fixedtuning as ft  # noqa: E402



def row(tables, label):
    return ft.step(tables, "The warning", label)


def validate(checks, tables, fixed, install):
    ft.check_on(checks, tables)
    r = row(tables, "as saved")
    checks.check("as saved: no warning", r is not None and r["too stiff"] == "0" and r["too soft"] == "0"
                 and r["icon marked"] == "no" and r["warnings on screen"] == "0", detail=str(r))
    r = row(tables, "too stiff")
    checks.check("too stiff: 4 wheels, one warning naming them, the icon marked", r is not None
                 and r["too stiff"] == "4" and r["warnings on screen"] == "1" and r["icon marked"] == "yes"
                 and "4" in r["last warning"], detail=str(r))
    r = row(tables, "too stiff, 8 s later")
    checks.check("not repeated while nothing changes", r is not None and r["warnings on screen"] == "1"
                 and r["icon marked"] == "yes", detail=str(r))
    r = row(tables, "too soft")
    checks.check("too soft: a second warning, the icon still marked", r is not None
                 and (ft.first(r["too soft"]) or 0) >= 1 and r["warnings on screen"] == "2"
                 and r["icon marked"] == "yes", detail=str(r))
    r = row(tables, "set for its mass")
    checks.check("set for its mass: the warning gone, the icon back", r is not None and r["too stiff"] == "0"
                 and r["too soft"] == "0" and r["icon marked"] == "no", detail=str(r))


if __name__ == "__main__":
    ft.validate_main(__doc__.splitlines()[0], validate)
