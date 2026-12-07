"""Validates the results of "BurstPQS: the campaigns" (coming back to a craft left parked), from the Markdown of
extract.py alone.

    python extract.py trips-burstpqs-fix.txt trips-burstpqs-fix.log.gz > out.md
    python validate.py out.md --install burstpqs-fix

--install names the install the run was played in, and so the claims checked:

    burstpqs-stock    BurstPQS without this mod: it builds Kerbin, and the craft and the ground under it come back at
                      the same place at each round trip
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

TRIPS = 6
# The distances of the game for a landed craft, and the craft held while away, as on the approach page.
PACKED_M, UNLOADED_M, LOADED_M, PHYSICS_M = 350, 2500, 2250, 200
ON_RAILS_MM = 0.01
# BurstPQS holds the ground as this mod does on the approach page: within 0.1 mm (0.028 mm with BurstPQS alone, 0.007
# with this mod too, BurstPQS 1.0.30, 2026-11-04), the craft within a tenth of a float step.
GROUND_MM = 0.1
SETTLED_STEPS = 0.1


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
    checks.check("%d round trips of five lines" % TRIPS, len(rows) == TRIPS * 5, detail="%d lines" % len(rows))
    wrong = []
    for r in rows:
        line, distance, read = r["line"], ksptest.number(r["distance (m)"]), r["read"]
        ok = {"1": read == "yes",
              "2": read == "yes" and distance is not None and distance > PACKED_M,
              "3": read == "no" and distance is not None and distance > UNLOADED_M,
              "4": read == "yes" and distance is not None and distance < LOADED_M,
              "5": read == "yes" and distance is not None and distance < PHYSICS_M}.get(line, False)
        if not ok:
            wrong.append("trip %s line %s (%s m, read %s)" % (r["trip"], line, r["distance (m)"], read))
    checks.check("each line recorded where the protocol puts it: packed, unloaded (nothing to read), loaded again, "
                 "back in physics", not wrong, detail=", ".join(wrong) or "all")

    series = {r["what"]: r["spread"] for r in tables.get("Over the series", [[]])[0]}
    step = first(series.get("float step there"))
    rails = first(series.get("*On rails*, from line 2 to line 4, at most"))
    checks.check("the craft is handed back where it was held while away: On rails, line 2 to line 4, within %g mm"
                 % ON_RAILS_MM, rails is not None and rails <= ON_RAILS_MM, detail="%s mm" % rails)
    ground = first(series.get("*Difference*, the same"))
    settled = first(series.get("*Settled*, at the start and after each round trip"))
    checks.check("the ground comes back at the same place: Difference within %g mm" % GROUND_MM,
                 ground is not None and ground <= GROUND_MM, fix=fixed, detail="%s mm" % ground)
    checks.check("the craft comes to rest at the same place: Settled within %g float step" % SETTLED_STEPS,
                 settled is not None and step and settled <= SETTLED_STEPS * step, fix=fixed,
                 detail="%s mm (step %s mm)" % (settled, step))
    checks.exit()


if __name__ == "__main__":
    main()
