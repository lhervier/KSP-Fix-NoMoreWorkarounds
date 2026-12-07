"""Validates the results of "BurstPQS: the campaigns" (driving on while the world moves), from the Markdown of
extract.py alone.

    python extract.py shifts-burstpqs-fix.txt shifts-burstpqs-fix.log.gz > out.md
    python validate.py out.md --install burstpqs-fix

--install names the install the run was played in, and so the claims checked:

    burstpqs-stock    BurstPQS without this mod: it builds Kerbin, and no shift of the floating origin moves the
                      ground under the rover
    burstpqs-fix      with this mod as installed: the same, this mod leaving Kerbin to BurstPQS

One PASS or FAIL per claim, exit code 0 when every claim passes. The claims marked (fix) are what this mod promises:
the results of a run without it, checked with --install burstpqs-fix, fail on those only; any other failing means
the protocol is broken. Python 3 alone.
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import terrain  # noqa: E402
from terrain import ksptest  # noqa: E402

SHIFTS = 3
# Line 1 just under the distance at which the game shifts the origin, line 2 on the spot of line 1, as on the driving
# page.
SHIFT_M, BEFORE_M = terrain.SHIFT_M, 490.0
SPOT_M = 0.1
# BurstPQS holds the ground as this mod does on the driving page: within 0.1 mm across each shift, read on the
# collision surface itself.
GROUND_MM = 0.1


def first(cell):
    """The number a cell starts with: "62.5 mm" → 62.5, "**-28.722**" → -28.722; None when it holds none."""
    return ksptest.number((cell or "").split(" ")[0].strip("*"))


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("markdown", help="what extract.py wrote")
    parser.add_argument("--install", required=True, choices=["burstpqs-stock", "burstpqs-fix"])
    options = parser.parse_args()
    with open(options.markdown, encoding="utf-8") as f:
        tables = ksptest.read_tables(f.read())
    checks = ksptest.Checks()
    fixed = options.install.endswith("fix")

    terrain.check_burstpqs(checks, tables, ["Kerbin"], fixed)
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

    series = {r["what"]: r["value"] for r in tables.get("Over the series", [[]])[0]}
    most = first(series.get("the ground, across a shift, at most"))
    checks.check("no shift moves the ground: the ground across each shift within %g mm" % GROUND_MM,
                 most is not None and most <= GROUND_MM, fix=fixed, detail="%s mm at most" % most)
    checks.exit()


if __name__ == "__main__":
    main()
