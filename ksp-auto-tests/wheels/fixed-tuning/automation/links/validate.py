"""Validates the results of "Features: who carries whom", from the Markdown of extract.py alone.

    python extract.py links-fix.txt links-fix.log.gz > out.md
    python validate.py out.md --install fix

What it checks: across a port, each set for itself; the probe said to carry the tank set for both, after a load too;
undocked, set for itself again and the port's link forgotten; the crane said to carry the tanker set for both, and
sinking less. One PASS or FAIL per claim, exit code 0 when every
claim passes. A Features page checks what this mod adds: it is played with this mod only. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import automatic  # noqa: E402
import fixedtuning as ft  # noqa: E402

# The masses, in t, halfway between empty and full: the probe, and with its tank; the crane, and with its tanker. The spring
# of the probe's leg for itself, in kN/m.
PROBE, WITH_TANK, PROBE_SPRING = 0.415, 1.890, 14.9
CRANE, WITH_TANKER = 12.951, 70.657


def validate(checks, tables, fixed, install):
    r = automatic.Read(checks, tables)
    dock, crane = "the probe docked to its tank", "the crane and its tanker"
    r.check("docked: the probe set for itself", dock, "docked", mass=PROBE, mode="automatic", link="apart")
    for step in ("said to carry the tank", "saved, loaded again"):
        r.check(step + ": set for both", dock, step, mass=WITH_TANK, mode="automatic", link="carries its parent")
    r.check("undocked: for itself again", dock, "undocked", mass=PROBE, mode="automatic", spring=PROBE_SPRING)
    said = {row["step"]: row["said"] for row in tables.get("The ports", [[]])[0]}
    checks.check("the port keeps what was said", "carr" in said.get("said to carry the tank", ""),
                 detail=said.get("said to carry the tank", "not read"))
    checks.check("undocked: forgotten", said.get("undocked") == "nothing, nothing", detail=said.get("undocked", "not read"))
    alone = r.check("the crane, loaded: set for itself", crane, "loaded", 2, mass=CRANE, mode="automatic", link="apart")
    both = r.check("said to carry the tanker: set for both", crane, "said to carry the tanker", 2, mass=WITH_TANKER,
                   mode="automatic", link="carries its parent")
    a, b = automatic.spring_of(alone), automatic.spring_of(both)
    checks.check("its springs over four times stiffer", None not in (a, b) and b > 4 * a, detail="%s, then %s kN/m" % (a, b))
    r.sinks("the crane, set for itself", crane, "loaded", 50, 90, 2)
    r.sinks("the crane, set for both", crane, "said to carry the tanker", 10, 33, 2)


if __name__ == "__main__":
    ft.validate_main(__doc__.splitlines()[0], validate)
