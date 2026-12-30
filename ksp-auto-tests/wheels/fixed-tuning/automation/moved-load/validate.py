"""Validates the results of "Features: a truck whose load is moved", from the Markdown of extract.py alone.

    python extract.py moved-load-fix.txt moved-load-fix.log.gz > out.md
    python validate.py out.md --install fix

What it checks: on a flat ground, the deck is level with its load shared; it tilts once the load is moved, automatic
changing no spring; Current brings it back to the horizontal, and Level on the ground finds nothing to add, every wheel
within the bounds of the levelling; its springs are wrong once the load is moved again, and levelling again puts that right; no part exploded. One PASS or FAIL
per claim, exit code 0 when every claim passes. A Features page checks what this mod adds: it is played with this mod
only. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import automatic  # noqa: E402
import fixedtuning as ft  # noqa: E402

# In degrees: the levelling stops within 0.5 of the ground; the moved load tilts the truck by 1.8.
LEVEL, TILTED = 0.6, 1.3
# The compression the levelling keeps each wheel within, in % of the travel.
LEAST, MOST = 20, 60


def ends(cell):
    """The values of a cell "a to b", or its only one."""
    return [ft.first(part) for part in cell.split(" to ")]


def validate(checks, tables, fixed, install):
    r = automatic.Read(checks, tables)
    slope = tables.get("The ground", [[{}]])[0][0].get("slope")
    checks.check("the ground is flat", slope is not None and ft.first(slope) < 0.05, detail=str(slope))
    truck = {row["step"]: row for row in tables.get("The truck", [[]])[0]}

    def deck(step, claim, ok, nose=0):
        """The tilt of every panel of the deck; nose: 1 when the truck must point up, -1 down."""
        row = truck.get(step)
        checks.check("%s: %s" % (step, claim), row is not None and all(ok(v) for v in ends(row["deck off the horizontal"]))
                     and (not nose or ft.first(row["pitch"]) * nose > 0),
                     detail="not read" if row is None else "deck %s, pitch %s" % (row["deck off the horizontal"], row["pitch"]))

    def flat(v):
        return v <= LEVEL

    def tilted(v):
        return v >= TILTED
    scene = "a truck on flat ground"
    deck("half the ore in each tank, automatic", "the deck is level", flat)
    rear, front = "all the ore at the rear, automatic", "all the ore at the front, the same springs"
    deck(rear, "the deck tilts, nose up", tilted, 1)
    r.check("moving the load changes no spring", scene, rear, mode="automatic", how="auto")
    deck("set for Current", "the deck is level", flat)
    r.check("set for Current: in manual", scene, "set for Current", mode="manual", how="current")
    r.sinks("set for Current", scene, "set for Current", 28, 38)
    deck("levelled", "the deck is level", flat)
    deck(front, "the deck tilts, nose down", tilted, -1)
    deck("levelled again", "the deck is level", flat)
    for step in ("levelled", "levelled again"):
        r.check("%s: in manual, set by the levelling" % step, scene, step, mode="manual", how="level")
        r.sinks(step, scene, step, LEAST, MOST)
    for n, row in enumerate(tables.get("The levelling", [[]])[0], 1):
        checks.check("levelling %d ends levelled" % n, row["status"].startswith("done: Levelled"), detail=row["status"])


if __name__ == "__main__":
    ft.validate_main(__doc__.splitlines()[0], validate)
