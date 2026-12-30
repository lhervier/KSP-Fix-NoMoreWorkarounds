"""Validates the results of "Features: a broken wheel", from the Markdown of extract.py alone.

    python extract.py broken-wheel-fix.txt broken-wheel-fix.log.gz > out.md
    python validate.py out.md --install fix

What it checks: the wheel broken shown broken, in automatic, its setting the one automatic gives the rover; the three
others measured, with the same; the line of automatic, the broken wheel still counted in the share; no part exploded. One PASS or FAIL per claim, exit code 0 when every claim passes. A Features
page checks what this mod adds: it is played with this mod only. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import automatic  # noqa: E402
import fixedtuning as ft  # noqa: E402

# The rover's mass, in t: its tanks hold nothing, so empty, now and full are the same; the spring automatic gives each of
# its four wheels on Eve for a quarter of it, in kN/m.
ROVER_MASS, SPRING = 0.255, 29.5


def validate(checks, tables, fixed, install):
    r = automatic.Read(checks, tables)
    wheels = {w["wheel"]: w for w in tables.get("The wheels", [[]])[0] if w["step"] == "loaded"}
    scene, step = "on Eve, a wheel broken", "loaded"
    broken = wheels.get("1")
    checks.check("the wheel broken shown broken, in automatic, set as automatic sets the rover",
                 broken is not None and broken["bar"] == "Broken" and broken["how"] == "auto"
                 and automatic.first(broken["spring"]) is not None
                 and abs(automatic.first(broken["spring"]) - SPRING) <= 0.05,
                 detail="%s, %s, %s" % (broken["bar"], broken["how"], broken["spring"]) if broken else "not read")
    others = [wheels.get(str(n)) for n in range(2, 5)]
    checks.check("the three others measured, in automatic, with the same spring",
                 all(w is not None and w["bar"] == "Measured" and w["how"] == "auto"
                     and broken is not None and w["spring"] == broken["spring"] for w in others),
                 detail=", ".join("%s %s %s" % (w["bar"], w["how"], w["spring"]) if w else "not read" for w in others))
    r.line("the line of automatic: the rover's mass, the broken wheel still counted", scene, step, 1,
           mean=ROVER_MASS, now=ROVER_MASS, body="Eve")
    r.check("the rover in automatic, set for its mass on Eve", scene, step, mass=ROVER_MASS, mode="automatic", body="Eve")


if __name__ == "__main__":
    ft.validate_main(__doc__.splitlines()[0], validate)
