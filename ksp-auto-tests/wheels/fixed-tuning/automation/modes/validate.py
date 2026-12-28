"""Validates the results of "Features: automatic and manual", from the Markdown of extract.py alone.

    python extract.py modes-fix.txt modes-fix.log.gz > out.md
    python validate.py out.md --install fix

What it checks: the sliders of the part's window shown in manual only; manual keeping the spring, for the wheel and its symmetry
counterpart; the levelling from automatic leaving the rover in manual, levelled; automatic giving its springs back; in
manual, the springs left alone, the body following the vessel but not once chosen; automatic set for where it is. One PASS or FAIL per claim, exit code 0 when every
claim passes. A Features page checks what this mod adds: it is played with this mod only. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import automatic  # noqa: E402
import fixedtuning as ft  # noqa: E402

# The springs of the rover in automatic, in kN/m.
ON_EVE, ON_KERBIN = 29.5, 17.3


def validate(checks, tables, fixed, install):
    r = automatic.Read(checks, tables)
    menu = {row["step"]: (row["button"], row["sliders"]) for row in tables.get("The part's window", [[]])[0]}
    for step, sliders in (("automatic", "none"), ("a wheel put in manual", "springRate, dampingRatio"),
                          ("and back in automatic", "none")):
        checks.check("the part's window, %s: its button, sliders: %s" % (step, sliders), menu.get(step) == ("yes", sliders),
                     detail=str(menu.get(step)))
    eve = "on Eve"
    r.check("loaded: automatic, for Eve", eve, "loaded", spring=ON_EVE, mode="automatic", body="Eve")
    r.check("a wheel in manual: two wheels set, two automatic, no spring changed", eve, "a wheel put in manual",
            spring=ON_EVE, how="auto, mean")
    r.check("back in automatic", eve, "and back in automatic", spring=ON_EVE, mode="automatic", how="auto")
    status = tables.get("The levelling", [[{}]])[0][0].get("status", "not read")
    checks.check("levelled from automatic", status.startswith("done: Levelled"), detail=status)
    r.check("levelled: in manual", eve, "levelled from automatic", mode="manual", how="level")
    r.sinks("levelled", eve, "levelled from automatic", 28, 38)
    r.check("automatic again: its springs back", eve, "automatic again", spring=ON_EVE, mode="automatic", how="auto")
    away = "the body of a rover in manual"
    r.check("in manual: the springs as they were", away, "in manual", spring=ON_EVE, mode="manual", body="Eve")
    r.check("at the Mun: the body follows, not the springs", away, "at the Mun", spring=ON_EVE, mode="manual", body="Mun")
    r.check("Duna chosen, at Kerbin: Duna stays", away, "Duna chosen, at Kerbin", spring=ON_EVE, mode="manual", body="Duna")
    r.check("automatic: for Kerbin", away, "automatic at Kerbin", spring=ON_KERBIN, mode="automatic", body="Kerbin")


if __name__ == "__main__":
    ft.validate_main(__doc__.splitlines()[0], validate)
