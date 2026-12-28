"""Validates the results of "Features: a tall lander with its tanks full", from the Markdown of extract.py alone.

    python extract.py tall-lander-fix.txt tall-lander-fix.log.gz > out.md
    python validate.py out.md --install fix

What it checks: full, in automatic, it leans and still stands; set for Full, or nearly empty, it stands within 3 degrees of what the
game's springs give; no part exploded. One PASS or FAIL per claim, exit code 0 when every
claim passes. A Features page checks what this mod adds: it is played with this mod only. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import automatic  # noqa: E402
import fixedtuning as ft  # noqa: E402

# The masses it is set for, in t: halfway between empty and full, and full.
MEAN, FULL = 5.000, 7.580


def validate(checks, tables, fixed, install):
    r = automatic.Read(checks, tables)
    lean = {row["state"]: ft.first(row["lean"]) for row in tables.get("How it stands", [[]])[0]}
    full, set_full, game, empty, game_empty = [state for state, *_ in automatic.TALL_STATES]
    for state in (full, set_full, game, empty, game_empty):
        checks.check("%s: standing" % state, lean.get(state) is not None and lean[state] < 20, detail="%s" % lean.get(state))
    if None not in [lean.get(s) for s in (full, set_full, game, empty, game_empty)]:
        checks.check("full, in automatic: it leans more than with the game's springs", lean[full] > lean[game] + 3,
                     detail="%.1f and %.1f" % (lean[full], lean[game]))
        for a, b in ((set_full, game), (empty, game_empty)):
            checks.check("%s: within 3 degrees of %s" % (a, b), abs(lean[a] - lean[b]) < 3,
                         detail="%.1f and %.1f" % (lean[a], lean[b]))
    r.check("in automatic: for the mean mass", full, full, mass=MEAN, mode="automatic")
    r.check("Full: for the full mass", set_full, set_full, mass=FULL, mode="manual", how="full")


if __name__ == "__main__":
    ft.validate_main(__doc__.splitlines()[0], validate)
