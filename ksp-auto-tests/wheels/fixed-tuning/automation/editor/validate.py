"""Validates the results of "Features: automatic in the hangar", from the Markdown of extract.py alone.

    python extract.py editor-fix.txt editor-fix.log.gz > out.md
    python validate.py out.md --install fix

What it checks: each leg set for a quarter of the whole; the leg said apart set for its own tank, the others for the rest, balanced;
the leg set by the player left as set; all of it kept by the craft file and by the launch; the line of automatic, which
tells the mass it counts, the mass now and the body; no part exploded. One PASS or FAIL per claim, exit code 0 when every
claim passes. A Features page checks what this mod adds: it is played with this mod only. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import automatic  # noqa: E402
import fixedtuning as ft  # noqa: E402

# The mass each leg is set for, in t, halfway between empty and full: a quarter of the lander, with a crew of two; the leg
# said apart, its own tank; the three others, the rest balanced about its centre of mass: the leg facing the one apart,
# little more than its own tank, its two neighbours the rest. Within 3 %, a crew of none or one passes too.
EACH, ALONE = 2.178, 1.330
REST = {2: 2.951, 3: 1.497, 4: 2.932}
# The same, tanks full as the craft opens: what the line of automatic says of the mass now.
EACH_FULL, ALONE_FULL = 2.853, 1.830


def validate(checks, tables, fixed, install):
    r = automatic.Read(checks, tables)
    hangar = "in the hangar"
    for leg in range(1, 5):
        r.check("loaded, leg %d: automatic, a quarter of the lander" % leg, hangar, "loaded", leg, mass=EACH, within=0.03,
                mode="automatic", body="Kerbin", link="carries its parent")
    r.line("loaded, leg 1: the line of automatic says the mass counted, the mass now, the body", hangar, "loaded", 1,
           mean=EACH, now=EACH_FULL, body="Kerbin")
    r.check("leg 1 apart: set for its own tank", hangar, "leg 1 apart", 1, mass=ALONE, mode="automatic", link="apart")
    r.line("leg 1 apart: its line says its own tank", hangar, "leg 1 apart", 1, mean=ALONE, now=ALONE_FULL,
           body="Kerbin")
    r.line("leg 2 set by the player: no line of automatic", hangar, "leg 2 set by the player", 2)
    for leg in (2, 3, 4):
        r.check("leg 1 apart, leg %d: its share of the rest, balanced" % leg, hangar, "leg 1 apart", leg, mass=REST[leg], within=0.03, mode="automatic")
    for scene, step in ((hangar, "leg 2 set by the player"), (hangar, "saved, loaded again"), ("launched", "launched")):
        r.check(step + ", leg 1: apart, automatic", scene, step, 1, mass=ALONE, mode="automatic", link="apart")
        r.check(step + ", leg 2: as the player set it", scene, step, 2, spring=automatic.HAND_SPRING, mode="manual",
                body="Mun", damping_ratio="0.40")
        for leg in (3, 4):
            r.check(step + ", leg %d: automatic" % leg, scene, step, leg, mass=REST[leg], within=0.03, mode="automatic")


if __name__ == "__main__":
    ft.validate_main(__doc__.splitlines()[0], validate)
