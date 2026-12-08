"""Validates the results of "Real Solar System: the runway fix", from the Markdown of extract.py alone.

    python extract.py ../../non-regression/real-solar-system/the-runway-fix/runway-rss-fix.txt ../../non-regression/real-solar-system/the-runway-fix/runway-rss-fix.log.gz > out.md
    python validate.py out.md --install rss-fix

--install names the install the run was played in, and so the claims checked:

    rss-stock   Real Solar System as released: its runway fix holds the runway as it means to (the colliders of the
                sections off, no step at the edge, the world kept from moving on the runway), and the runway still
                stands at another height at each load
    rss-fix     with this mod as installed: the runway fix turned off, and the runway holds without it (no step at
                the edge, the same height at every load, the world moving every 500 m and the deck not with it)

One PASS or FAIL per claim, exit code 0 when every claim passes. The claims marked (fix) are what this mod promises:
the results of a run without it, checked with --install rss-fix, fail on those only; any other failing means the
protocol is broken. Python 3 alone.
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from statics import ksptest  # noqa: E402

LOADS, SHIFTS = 6, 3
# The deck of the runway stands metres above the height KSP computes for the ground under it: a line whose Difference
# reads less than a metre was not taken on the deck.
DECK_MM = 1000.0
# The rover reads the deck 8 m before the edge and 10 m past it: within 1.5 m of each, it stood on the right piece.
BEFORE_M, PAST_M, ON_SPOT_M = -8.0, 10.0, 1.5
# Line 2 is read on the spot of line 1: run.py drives back to it within 5 cm. Ten centimetres leave room.
SPOT_M = 0.1
# The step between End09 and Section4, past minus before: the slope of the deck over 18 m is 3.1 mm; with the colliders
# of both pieces on and each rounded on its own, Real Solar System built without its runway fix read 116.5 mm at 26
# loads of 30. Ten millimetres tell one from the other.
STEP_MM = 10.0
# The step of a float 6,371 km from the centre of the Earth is 500 mm: as released, the runway stood over 381 mm of
# heights in six loads. A tenth of the step says the runway did not come back at the same height.
STOCK_STEPS = 0.1
# With this mod, the deck stays where it is from one load to the next and across a move of the world: within 0.5 mm, as
# the ground of Earth on the pages of the terrain fix (0.27 and 0.30 mm over six loads before the scripts).
FIX_MM = 0.5


def first(cell):
    """The number a cell starts with: "500 mm" → 500, "**-0.071**" → -0.071; None when it holds none."""
    return ksptest.number((cell or "").split(" ")[0].strip("*"))


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("markdown", help="what extract.py wrote")
    parser.add_argument("--install", required=True, choices=["rss-stock", "rss-fix"])
    options = parser.parse_args()
    with open(options.markdown, encoding="utf-8") as f:
        tables = ksptest.read_tables(f.read())
    checks = ksptest.Checks()
    fixed = options.install == "rss-fix"

    log = {row["line"]: row["count"] for row in tables.get("KSP.log", [[]])[0]}
    wanted = "1" if fixed else "0"
    checks.check("KSP.log: Statics fix installed %s time(s)" % wanted, log.get("Statics installed") == wanted,
                 fix=fixed, detail=log.get("Statics installed", "not read"))
    checks.check("KSP.log: Real Solar System's runway fix turned off by this mod %s time(s)" % wanted,
                 log.get("runway fix turned off") == wanted, fix=fixed,
                 detail=log.get("runway fix turned off", "not read"))
    checks.check("KSP.log: no part explodes", log.get("Exploded") == "0", detail=log.get("Exploded", "not read"))
    versions = {r["assembly"]: r["version"] for r in tables.get("Versions", [[]])[0]}
    checks.check("Real Solar System loaded", versions.get("RealSolarSystem", "not loaded") != "not loaded",
                 detail=versions.get("RealSolarSystem", "not read"))

    lines = tables.get("Lines", [[]])[0]
    loads = [r for r in lines if r["section"].startswith("load ")]
    shifts = [r for r in lines if r["section"].startswith("shift ")]
    checks.check("%d loads of two lines, %d moves of two lines" % (LOADS, SHIFTS),
                 len(loads) == LOADS * 2 and len(shifts) == SHIFTS * 2,
                 detail="%d and %d lines" % (len(loads), len(shifts)))
    off = ["%s (%s mm, %s)" % (r["section"], r["*Difference* (mm)"], r["situation"]) for r in lines
           if (ksptest.number(r["*Difference* (mm)"]) or 0) < DECK_MM or r["situation"] not in ("LANDED", "PRELAUNCH")]
    checks.check("every line taken on the deck, the rover landed: Difference above %g mm" % DECK_MM, not off,
                 detail=", ".join(off) or "all")
    wrong = []
    for r in loads:
        east = ksptest.number(r["east of the edge (m)"])
        spot = BEFORE_M if r["section"].endswith("before") else PAST_M
        if east is None or abs(east - spot) > ON_SPOT_M or (r["section"].endswith("before") and
                                                           r["colliders read"] != "yes"):
            wrong.append("%s (%s m east of the edge, colliders %s)" % (r["section"], r["east of the edge (m)"],
                                                                     r["colliders read"]))
    checks.check("each load read %g m before the edge and %g m past it, within %g m, the colliders read before"
                 % (-BEFORE_M, PAST_M, ON_SPOT_M), not wrong, detail=", ".join(wrong) or "all")
    restless = [r["section"] for r in loads if r["section"].endswith("before") and r["rest (s)"] == "not at rest"]
    if fixed:
        checks.check("the rover at rest after each load", not restless, fix=True,
                     detail="not at rest at %s" % ", ".join(restless) if restless else "all")
    far = ["%s (%s m)" % (r["section"], r["from line 1 (m)"]) for r in shifts if r["section"].endswith("line 2")
           and (ksptest.number(r["from line 1 (m)"]) is None or ksptest.number(r["from line 1 (m)"]) > SPOT_M)]
    checks.check("each line 2 read within %g m of the spot of line 1" % SPOT_M, not far, detail=", ".join(far) or "all")

    by_load = tables.get("The deck at each load (mm)", [[]])[0]
    steps = [ksptest.number(r["the step, past − before"]) for r in by_load]
    big = [s for s in steps if s is None or abs(s) > STEP_MM]
    checks.check("no step at the edge: past minus before within %g mm at every load" % STEP_MM, not big,
                 fix=fixed, detail="%s mm at most" % max(abs(s) for s in steps if s is not None) if steps else "none")
    if not fixed:
        sections_on = [r["load"] for r in by_load if r["colliders of the runway on"] not in ("runway_collider",)]
        checks.check("Real Solar System's runway fix turns the colliders of the sections off: runway_collider alone "
                     "on at every load", not sections_on,
                     detail="other colliders on at load %s" % ", ".join(sections_on) if sections_on else "all")

    series = {r["what"]: r for r in tables.get("Over the loads (mm)", [[]])[0]}
    deck = first(series.get("8 m before the edge", {}).get("spread"))
    moves = tables.get("Across each move of the world (mm)", [[], []])
    step = first({r["what"]: r["value"] for r in (moves[1] if len(moves) > 1 else [])}.get("float step there"))
    moved = [r["the world moved"] == "yes" for r in moves[0]]
    across = [first(r["the deck"]) for r in moves[0]]
    if not fixed:
        checks.check("the runway at another height at each load: the deck before the edge spreads over more than %g "
                     "float step" % STOCK_STEPS, deck is not None and step and deck > STOCK_STEPS * step,
                     detail="%s mm (step %s mm)" % (deck, step))
        checks.check("Real Solar System's runway fix keeps the world from moving while the rover is on the runway",
                     moved and not any(moved), detail="moved at %d of %d" % (sum(moved), len(moved)))
    else:
        checks.check("the same height at every load: the deck before the edge within %g mm" % FIX_MM,
                     deck is not None and deck <= FIX_MM, fix=True, detail="%s mm" % deck)
        checks.check("the world moves every 500 m on the runway, the runway fix turned off", moved and all(moved),
                     fix=True, detail="moved at %d of %d" % (sum(moved), len(moved)))
        most = max((abs(a) for a in across if a is not None), default=None)
        checks.check("no move of the world moves the deck: within %g mm across each" % FIX_MM,
                     most is not None and most <= FIX_MM and None not in across, fix=True, detail="%s mm at most" % most)
    checks.exit()


if __name__ == "__main__":
    main()
