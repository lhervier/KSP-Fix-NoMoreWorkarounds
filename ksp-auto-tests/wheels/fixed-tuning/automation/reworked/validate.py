"""Validates the results of "Features: automatic worked out again", from the Markdown of extract.py alone.

    python extract.py reworked-fix.txt reworked-fix.log.gz > out.md
    python validate.py out.md --install fix

What it checks: the lander set for the body it reaches, left as it was at Jool and at the Sun; a spring altered found as it was
after a load: a load works nothing out again; the rover set for what its decoupler holds, then for itself alone once it
is let go, its wheels back to the target once the skycrane has flown off; the same rover set by hand in the VAB, its
springs left as set by the drop. One PASS or FAIL per claim, exit code 0 when every
claim passes. A Features page checks what this mod adds: it is played with this mod only. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import automatic  # noqa: E402
import fixedtuning as ft  # noqa: E402

# The mass the rover is set for, in t, all its wheels together, with what its decoupler holds and without; the gravity of the Mun and of Eve
# against Kerbin's, which the springs follow.
WITH_CRANE, ALONE = 1.730, 0.731
MUN, EVE = 0.166, 1.7


def validate(checks, tables, fixed, install):
    r = automatic.Read(checks, tables)
    drop = "the skycrane dropped"
    before = r.check("the rover, its skycrane on it", drop, "with the skycrane", mass=WITH_CRANE, mode="automatic")
    after = r.check("the skycrane let go: for itself alone", drop, "the skycrane let go", mass=ALONE, mode="automatic")
    r.sinks("the skycrane gone, the rover on its own", drop, "the skycrane let go", 25, 42)
    a, b = automatic.spring_of(before), automatic.spring_of(after)
    checks.check("its springs softened with it", None not in (a, b) and b < 0.6 * a, detail="%s, then %s kN/m" % (a, b))
    hand = "the skycrane dropped, set by hand"
    vab = r.check("set by hand in the VAB: manual, as automatic set it", hand, "set by hand in the VAB", mass=WITH_CRANE,
                  mode="manual")
    set_by_hand = automatic.spring_of(vab) or 0
    for step in ("set by hand, with the skycrane", "set by hand, the skycrane let go"):
        r.check(step + ": the springs as set", hand, step, spring=set_by_hand, within=0.005, mode="manual")
    trip = "from one body to another"
    home = automatic.spring_of(r.row(trip, "Kerbin"))
    for step, body, share in (("Kerbin", "Kerbin", 1), ("Mun", "Mun", MUN), ("Jool", "Mun", MUN), ("Sun", "Mun", MUN),
                              ("Eve", "Eve", EVE)):
        for leg in range(1, 5):
            own = automatic.spring_of(r.row(trip, "Kerbin", leg)) or 0
            r.check("at %s, leg %d: set for %s" % (step, leg, body), trip, step, leg, spring=own * share, within=0.03,
                    mode="automatic", body=body)
    checks.check("a spring at the start", bool(home), detail=str(home))
    altered = automatic.spring_of(r.row(trip, "the spring of leg 1 altered"))
    r.check("loaded again: the spring altered found as it was", trip, "saved, loaded again", spring=altered or 0,
            within=0.005, mode="automatic")
    r.check("which automatic would not give", trip, "the spring of leg 1 altered",
            spring=1.2 * (automatic.spring_of(r.row(trip, "Eve")) or 0))


if __name__ == "__main__":
    ft.validate_main(__doc__.splitlines()[0], validate)
