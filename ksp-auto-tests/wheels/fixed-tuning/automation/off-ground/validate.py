"""Validates the results of "Features: legs off the ground", from the Markdown of extract.py alone.

    python extract.py off-ground-fix.txt off-ground-fix.log.gz > out.md
    python validate.py out.md --install fix

What it checks: in automatic, every leg set for an eighth of the lander halfway between empty and full, the four on the
ground sinking deeper than the target; in manual, the four off the ground unticked and left as they were, the four
others set for a quarter of its mass of now, back at the target; the ticks and the settings found again in the save
loaded again; no part exploded. One PASS or FAIL per claim, exit code 0 when every claim passes. A Features page
checks what this mod adds: it is played with this mod only. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import automatic  # noqa: E402
import fixedtuning as ft  # noqa: E402

# The lander's mass, in t: halfway between empty and full, and now (full); its legs, eight, four on the ground.
MEAN, NOW, LEGS, ON_GROUND = 2.876, 3.896, 8, 4
# The compression of the legs on the ground in automatic: each carries a quarter of the lander, set for an eighth of
# its mean mass, 2.7 times that; and once set for a quarter of its mass of now, the target, 33 %.
AUTO_LOW, AUTO_HIGH, TARGET_LOW, TARGET_HIGH = 50, 75, 30, 36


def validate(checks, tables, fixed, install):
    automatic.Read(checks, tables)
    rows = tables.get("The wheels", [[]])[0]

    def legs(step):
        return [w for w in rows if w["step"] == step]

    def near(cell, wanted):
        v = automatic.first(cell)
        return v is not None and abs(v - wanted) <= 0.03 * wanted

    def pct(w):
        return automatic.first(w["compression"])

    auto = legs("in automatic")
    ground = [w for w in auto if w["bar"] == "Measured"]
    checks.check("in automatic: every leg set for an eighth of its mean mass",
                 len(auto) == LEGS and all(w["how"] == "auto" and near(w["set for"], MEAN / LEGS) for w in auto),
                 detail=", ".join("%s %s" % (w["how"], w["set for"]) for w in auto))
    checks.check("in automatic: four on the ground, four off it",
                 len(ground) == ON_GROUND and sum(w["bar"] == "InTheAir" for w in auto) == LEGS - ON_GROUND,
                 detail=", ".join(w["bar"] for w in auto))
    checks.check("in automatic: those on the ground between %d and %d %% of their travel" % (AUTO_LOW, AUTO_HIGH),
                 bool(ground) and all(AUTO_LOW <= pct(w) <= AUTO_HIGH for w in ground),
                 detail=", ".join(w["compression"] for w in ground))
    off_spring = [w["spring"] for w in auto if w["bar"] == "InTheAir"]
    for step in ("four unticked, set for its mass of now", "loaded again"):
        now = legs(step)
        on = [w for w in now if w["ticked"] == "yes"]
        off = [w for w in now if w["ticked"] == "no"]
        checks.check(step + ": the four off the ground unticked, left as automatic set them",
                     len(off) == LEGS - ON_GROUND and all(w["bar"] == "InTheAir" and near(w["set for"], MEAN / LEGS)
                                                          and w["spring"] in off_spring for w in off),
                     detail=", ".join("%s %s %s" % (w["bar"], w["set for"], w["spring"]) for w in off))
        checks.check(step + ": the four on the ground set for a quarter of its mass of now",
                     len(on) == ON_GROUND and all(w["how"] == "current" and near(w["set for"], NOW / ON_GROUND)
                                                  for w in on),
                     detail=", ".join("%s %s" % (w["how"], w["set for"]) for w in on))
        checks.check(step + ": back at the target, between %d and %d %%" % (TARGET_LOW, TARGET_HIGH),
                     bool(on) and all(w["bar"] == "Measured" and TARGET_LOW <= pct(w) <= TARGET_HIGH for w in on),
                     detail=", ".join(w["compression"] for w in on))


if __name__ == "__main__":
    ft.validate_main(__doc__.splitlines()[0], validate)
