"""Validates the results of "Checking the statics: driving on while the world moves", from the Markdown of extract.py
alone.

    python extract.py ../../checking/driving/shifts-fix.txt ../../checking/driving/shifts-fix.log.gz > out.md
    python validate.py out.md --install fix

--install names the install the run was played in, and so the claims checked:

    stock   without this mod: a shift of the floating origin moves the deck of the runway under the rover
    fix     with this mod as installed: no shift moves it

One PASS or FAIL per claim, exit code 0 when every claim passes. The claims marked (fix) are what this mod promises:
the results of a run without it, checked with --install fix, fail on those only; any other failing means the
protocol is broken. Python 3 alone.
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from statics import ksptest  # noqa: E402

SHIFTS = 3
# The game shifts the origin once the craft flown is 500 m from it (FloatingOrigin.threshold); run.py stops 499 m from
# it for line 1. Below 490 m, the stop missed its mark.
SHIFT_M, BEFORE_M = 500.0, 490.0
# Line 2 is read on the spot of line 1: run.py drives back to it within 5 cm. Ten centimetres leave room.
SPOT_M = 0.1
# The deck of the runway stands several metres above the height KSP computes for the ground under it: a line whose
# Difference reads less than a metre was not taken on the deck.
DECK_MM = 1000.0
# Without this mod, a shift moves the deck by anything up to a float step (62.5 mm there): at least one shift of the
# three moves it by more than a tenth of a step (54.8 and 53.8 mm in the runs played by hand before the scripts).
STOCK_STEPS = 0.1
# With this mod, the deck stays where it is across every shift: within 0.5 mm, as the loading page asks of the deck
# from one load to the next.
FIX_MM = 0.5


def first(cell):
    """The number a cell starts with: "62.5 mm" → 62.5, "**-28.722**" → -28.722; None when it holds none."""
    return ksptest.number((cell or "").split(" ")[0].strip("*"))


def validate(tables, install, checks, stock_mm=None):
    """Checks the claims of this page on tables, the Markdown of extract.py read by ksptest.read_tables, for a run
    played on install (one of --install), into checks. The page of BurstPQS checks the same claims on its runs
    (statics.page_validation), but for the defect without this mod: stock_mm, a threshold of its own in millimetres,
    in place of a tenth of a float step (STOCK_STEPS)."""
    fixed = install == "fix"

    log = {row["line"]: row["count"] for row in tables.get("KSP.log", [[]])[0]}
    wanted = "1" if fixed else "0"
    checks.check("KSP.log: Statics fix installed %s time(s)" % wanted, log.get("Statics installed") == wanted,
                 fix=fixed, detail=log.get("Statics installed", "not read"))
    checks.check("KSP.log: no part explodes", log.get("Exploded") == "0", detail=log.get("Exploded", "not read"))

    rows = tables.get("Lines", [[]])[0]
    checks.check("%d shifts of two lines" % SHIFTS, len(rows) == SHIFTS * 2, detail="%d lines" % len(rows))
    wrong = []
    for r in rows:
        distance, shifts = ksptest.number(r["origin distance (m)"]), ksptest.number(r["shifts"])
        if r["line"] == "1":
            # The first line of the series also counts the shifts the game makes as the scene opens.
            ok = distance is not None and BEFORE_M <= distance < SHIFT_M and (r["shift"] == "1" or shifts == 0)
        elif r["line"] == "2":
            apart = ksptest.number(r["from line 1 (m)"])
            ok = shifts == 1 and apart is not None and apart <= SPOT_M
        else:
            ok = False
        if not ok:
            wrong.append("shift %s line %s (%s m from the origin, %s shift(s), %s m from line 1)"
                         % (r["shift"], r["line"], r["origin distance (m)"], r["shifts"], r["from line 1 (m)"]))
    checks.check("each line recorded where the protocol puts it: line 1 under %g m from the origin, line 2 one shift "
                 "later, within %g m of the spot of line 1" % (SHIFT_M, SPOT_M), not wrong,
                 detail=", ".join(wrong) or "all")

    off = ["shift %s line %s (%s mm, %s)" % (r["shift"], r["line"], r["*Difference* (mm)"], r["situation"])
           for r in rows if (ksptest.number(r["*Difference* (mm)"]) or 0) < DECK_MM
           or r["situation"] not in ("LANDED", "PRELAUNCH")]
    checks.check("every line taken on the deck, the rover landed: Difference above %g mm" % DECK_MM, not off,
                 detail=", ".join(off) or "all")

    series = {r["what"]: r["value"] for r in tables.get("Over the series", [[]])[0]}
    step = first(series.get("float step there"))
    most = first(series.get("the deck, across a shift, at most"))
    if not fixed and stock_mm is not None:
        checks.check("a shift moves the deck: at least one by more than %g mm" % stock_mm,
                     most is not None and most > stock_mm, detail="%s mm at most (step %s mm)" % (most, step))
    elif not fixed:
        checks.check("a shift moves the deck: at least one by more than %g float step" % STOCK_STEPS,
                     most is not None and step and most > STOCK_STEPS * step,
                     detail="%s mm at most (step %s mm)" % (most, step))
    else:
        checks.check("no shift moves the deck: the deck across each shift within %g mm" % FIX_MM,
                     most is not None and most <= FIX_MM, fix=True, detail="%s mm at most" % most)


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("markdown", help="what extract.py wrote")
    parser.add_argument("--install", required=True, choices=["stock", "fix"])
    options = parser.parse_args()
    with open(options.markdown, encoding="utf-8") as f:
        tables = ksptest.read_tables(f.read())
    checks = ksptest.Checks()
    validate(tables, options.install, checks)
    checks.exit()


if __name__ == "__main__":
    main()
