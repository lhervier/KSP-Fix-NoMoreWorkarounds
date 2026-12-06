"""Validates the results of "Checking the ground: driving on while the world moves", from the Markdown of extract.py
alone.

    python extract.py ../../checking/driving/shifts-kerbin-fix.txt ../../checking/driving/shifts-kerbin-fix.log.gz > out.md
    python validate.py out.md --install fix

--install names the install the run was played in, and so the claims checked:

    stock, rss-stock    without this mod: a shift of the floating origin moves the ground under the rover, and
                        may throw the rover off its spot
    fix, rss-fix        with this mod as installed: no shift moves it

One PASS or FAIL per claim, exit code 0 when every claim passes. The claims marked (fix) are what this mod promises:
the results of a run without it, checked with --install fix, fail on those only; any other failing means the
protocol is broken. Python 3 alone.
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from terrain import ksptest  # noqa: E402

SHIFTS = 3
# The game shifts the origin once the craft flown is 500 m from it (FloatingOrigin.threshold); run.py stops 499 m from
# it for line 1. Below 490 m, the stop missed its mark.
SHIFT_M, BEFORE_M = 500.0, 490.0
# Line 2 is read on the spot of line 1: run.py drives back to it within 5 cm. Ten centimetres leave room.
SPOT_M = 0.1
# Without this mod, a shift that moves the ground by decimetres, under Real Solar System, can throw the rover off its
# spot: it stalls short of it, or rolls off it once stopped. Such a shift shows the fault rather than breaks the
# protocol: line 2 may then lie further, where that shift moved the ground by more than a tenth of a float step. The
# shift that shows the ground moved must still be read on the spot.
# Without this mod, a shift moves the ground by anything up to a float step: at least one shift of the three moves it
# by more than a tenth of a step, as on the loading page.
STOCK_STEPS = 0.1
# With this mod, the ground stays where it is across every shift: within 0.1 mm on Kerbin, 0.5 mm under Real Solar
# System, as on the loading page. Read on the collision surface itself, not on Difference: on Earth, the height KSP
# computes jumps by up to 6 mm over the few centimetres between the two lines (0.12 mm for the ground, with this mod).
FIX_MM = 0.1
FIX_RSS_MM = 0.5


def first(cell):
    """The number a cell starts with: "62.5 mm" → 62.5, "**-28.722**" → -28.722; None when it holds none."""
    return ksptest.number((cell or "").split(" ")[0].strip("*"))


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("markdown", help="what extract.py wrote")
    parser.add_argument("--install", required=True, choices=["stock", "fix", "rss-stock", "rss-fix"])
    options = parser.parse_args()
    with open(options.markdown, encoding="utf-8") as f:
        tables = ksptest.read_tables(f.read())
    checks = ksptest.Checks()
    fixed = options.install.endswith("fix")

    log = {row["line"]: row["count"] for row in tables.get("KSP.log", [[]])[0]}
    wanted = "1" if fixed else "0"
    checks.check("KSP.log: Terrain fix installed %s time(s)" % wanted, log.get("Terrain installed") == wanted,
                 fix=fixed, detail=log.get("Terrain installed", "not read"))

    series = {r["what"]: r["value"] for r in tables.get("Over the series", [[]])[0]}
    step = first(series.get("float step there"))
    jumps = {r["shift"]: first(r["the ground"]) for r in tables.get("Across each shift (mm)", [[]])[0]}

    def thrown(shift):
        jump = jumps.get(shift)
        return not fixed and jump is not None and step and abs(jump) > STOCK_STEPS * step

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
            ok = shifts == 1 and apart is not None and (apart <= SPOT_M or thrown(r["shift"]))
        else:
            ok = False
        if not ok:
            wrong.append("shift %s line %s (%s m from the origin, %s shift(s), %s m from line 1)"
                         % (r["shift"], r["line"], r["origin distance (m)"], r["shifts"], r["from line 1 (m)"]))
    claim = ("each line recorded where the protocol puts it: line 1 under %g m from the origin, line 2 one shift "
             "later, within %g m of the spot of line 1" % (SHIFT_M, SPOT_M))
    if not fixed:
        claim += ", or further where that shift moved the ground by more than %g float step" % STOCK_STEPS
    off = [r["shift"] for r in rows if r["line"] == "2" and (ksptest.number(r["from line 1 (m)"]) or 0) > SPOT_M]
    checks.check(claim, not wrong, detail=", ".join(wrong) or ("all; thrown off its spot at shift %s"
                                                                % ", ".join(off) if off else "all"))

    most = first(series.get("the ground, across a shift, at most"))
    if not fixed:
        on_spot = [abs(jumps[r["shift"]]) for r in rows if r["line"] == "2" and jumps.get(r["shift"]) is not None
                   and (ksptest.number(r["from line 1 (m)"]) or 0) <= SPOT_M]
        checks.check("a shift moves the ground: at least one, read on the spot, by more than %g float step"
                     % STOCK_STEPS, on_spot and step and max(on_spot) > STOCK_STEPS * step,
                     detail="%s mm at most on the spot (step %s mm)" % (max(on_spot) if on_spot else None, step))
    else:
        limit = FIX_RSS_MM if options.install.startswith("rss") else FIX_MM
        checks.check("no shift moves the ground: the ground across each shift within %g mm" % limit,
                     most is not None and most <= limit, fix=True, detail="%s mm at most" % most)
    checks.exit()


if __name__ == "__main__":
    main()
