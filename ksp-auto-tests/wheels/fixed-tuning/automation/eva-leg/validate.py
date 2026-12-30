"""Validates the results of "Features: a leg put back in EVA construction", from the Markdown of extract.py alone.

    python extract.py eva-leg-fix.txt eva-leg-fix.log.gz > out.md
    python validate.py out.md --install fix

What it checks: among legs in automatic, the leg stays in automatic, for its share; among legs set by the player, it becomes
manual, for its share of the mean mass, the others untouched; set by the player, it keeps its spring, after a load
too. One PASS or FAIL per claim, exit code 0 when every
claim passes. A Features page checks what this mod adds: it is played with this mod only. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import automatic  # noqa: E402
import fixedtuning as ft  # noqa: E402

# The spring of a leg in automatic, for an eighth of the lander halfway between empty and full, in kN/m. The leg is not put back exactly
# where it stood: its share, by the centre of mass, is a little under the others'.
SHARE, PUT_BACK = 17.6, 16.8


def validate(checks, tables, fixed, install):
    ft.check_on(checks, tables)
    legs = {(row["scene"], row["step"], row["leg"]): row for row in tables.get("The legs", [[]])[0]}

    def check(claim, scene, step, leg, count, how, spring):
        row = legs.get((scene, step, leg))
        ends = [ft.first(end) for end in row["springs"].split(" to ")] if row else []
        checks.check(claim, row is not None and row["legs"] == str(count) and row["how"] == how
                     and all(abs(v - spring) < 0.3 for v in ends), detail=str(row and (row["legs"], row["how"], row["springs"])))
    one, others, hand = "the one put back", "the others", automatic.SET_SPRING
    auto, legs_set, leg_set = automatic.AUTO_LEG, automatic.SET_LEGS, automatic.SET_LEG
    check("every leg in automatic", auto, "before", others, 8, "auto", SHARE)
    check("put back: in automatic as the others, for its share", auto, "put back", one, 1, "auto", PUT_BACK)
    check("the others: untouched", auto, "put back", others, 7, "auto", SHARE)
    check("among legs set by the player: manual, for its share", legs_set, "put back", one, 1, "mean", PUT_BACK)
    check("those the player set: untouched", legs_set, "put back", others, 7, "full", hand)
    check("a leg set by the player: keeps its spring", leg_set, "put back", one, 1, "full", hand)
    check("the others: in automatic", leg_set, "put back", others, 7, "auto", SHARE)
    saved = legs.get((leg_set, "saved, loaded again", others))
    checks.check("saved, loaded again: seven in automatic, one as the player set it", saved is not None
                 and saved["how"] == "auto, full" and saved["springs"] == "%.1f to %.1f kN/m" % (SHARE, hand),
                 detail=str(saved and (saved["how"], saved["springs"])))


if __name__ == "__main__":
    ft.validate_main(__doc__.splitlines()[0], validate)
