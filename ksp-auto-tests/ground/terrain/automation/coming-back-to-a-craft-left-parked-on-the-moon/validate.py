"""Validates the results of "Real Solar System: coming back to a craft left parked, on the Moon", from the Markdown
of extract.py alone.

    python extract.py trips-rss-fix.txt trips-rss-fix.log.gz > out.md
    python validate.py out.md --install rss-fix

--install names the install the run was played in, and so the claims checked:

    rss-stock    without this mod: the capsule is handed back at the same place, and the ground under it comes back
                 somewhere else at each round trip, before physics takes the capsule over; a capsule the ground
                 throws off its spot is that same fault, shown
    rss-fix      with this mod as installed: the capsule and the ground under it come back at the same place, and
                 nothing has to move the capsule

One PASS or FAIL per claim, exit code 0 when every claim passes. The claims marked (fix) are what this mod promises:
the results of a run without it, checked with --install rss-fix, fail on those only; any other failing means the
protocol is broken. Python 3 alone.
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from terrain import ksptest  # noqa: E402

TRIPS = 6
# The distances of the game for a landed craft (VesselRanges), the same under Real Solar System: packed beyond 350 m,
# unloaded beyond 2500 m, loaded again under 2250 m, handed over to physics under 200 m.
PACKED_M, UNLOADED_M, LOADED_M, PHYSICS_M = 350, 2500, 2250, 200
# The thresholds of "Checking the culprit: coming back to a craft left parked" (approach/validate.py), the ground
# with this mod within 0.5 mm as on the Moon and Earth of the loading page: 0.042 mm over this series in the campaign
# before, the step of a float 125 mm there.
ON_RAILS_MM = 0.01
BACK_TO_SETTLED_MM = 1.0
STOCK_SPREAD_STEPS = 0.1
FIX_GROUND_MM = 0.5
FIX_SETTLED_STEPS = 0.1
# Without this mod, a ground come back a few centimetres higher, under the 10 cm of Real Solar System's workaround,
# can throw the capsule held into it up: it may come down on another spot, whose ground its line 5 then reads. Such a
# round trip shows the fault rather than breaks the protocol. Thrown: *Highest* of line 5, how far above where it was
# handed back it went, over a tenth of a float step.
THROWN_STEPS = 0.1


def first(cell):
    """The number a cell starts with: "62.5 mm" → 62.5, "**-28.722**" → -28.722; None when it holds none."""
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
    checks.check("KSP.log: Terrain fix installed %s time(s)" % wanted, log.get("Terrain installed") == wanted,
                 fix=fixed, detail=log.get("Terrain installed", "not read"))
    ran = ksptest.number(log.get("Real Solar System's workaround ran"))
    checks.check("KSP.log: Real Solar System's workaround ran at least once per round trip",
                 ran is not None and ran >= TRIPS, detail=log.get("Real Solar System's workaround ran", "not read"))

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
    checks.check("the capsule is handed back where it was held while away: On rails, line 2 to line 4, within %g mm"
                 % ON_RAILS_MM, rails is not None and rails <= ON_RAILS_MM, detail="%s mm" % rails)
    settled = first(series.get("*Settled*, at the start and after each round trip"))
    ground = first(series.get("*Difference*, the same"))
    back = first(series.get("*Difference*, from line 4 to line 5, at most"))

    if not fixed:
        checks.check("the ground comes back somewhere else: Difference spreads over more than %g float step"
                     % STOCK_SPREAD_STEPS, ground is not None and step and ground > STOCK_SPREAD_STEPS * step,
                     detail="%s mm (step %s mm)" % (ground, step))
        highest = {r["trip"]: first(r.get("*Highest* (mm)")) for r in rows if r["line"] == "5"}
        held, thrown, off = [], [], []
        for r in tables.get("The ground (mm)", [[]])[0]:
            trip = r["round trip"]
            four, five = first(r["line 4, back in range"]), first(r["line 5, settled"])
            if None in (highest.get(trip), four, five) or not step:
                off.append("trip %s not read" % trip)
            elif highest[trip] > THROWN_STEPS * step:
                thrown.append(trip)
            else:
                held.append(abs(five - four))
                if abs(five - four) > BACK_TO_SETTLED_MM:
                    off.append("trip %s %.3f mm" % (trip, abs(five - four)))
        checks.check("the ground has moved before physics takes the capsule over: line 4 to line 5 within %g mm, "
                     "but where the capsule was thrown up by more than %g float step (Highest)"
                     % (BACK_TO_SETTLED_MM, THROWN_STEPS), not off,
                     detail=", ".join(off) or "%s over %d round trip(s), thrown at %s"
                     % ("%.3f mm at most" % max(held) if held else "nothing", len(held), ", ".join(thrown) or "none"))
    else:
        checks.check("the ground comes back at the same place: Difference within %g mm" % FIX_GROUND_MM,
                     ground is not None and ground <= FIX_GROUND_MM, fix=True, detail="%s mm" % ground)
        checks.check("the capsule comes to rest at the same place: Settled within %g float step" % FIX_SETTLED_STEPS,
                     settled is not None and step and settled <= FIX_SETTLED_STEPS * step, fix=True,
                     detail="%s mm (step %s mm)" % (settled, step))
        checks.check("KSP.log: nothing moved a craft onto the ground", log.get("Moving Vessel") == "0", fix=True,
                     detail=log.get("Moving Vessel", "not read"))
        placed = ksptest.number(log.get("terrain placed in double precision"))
        checks.check("KSP.log: this mod placed the terrain of the Moon in double precision",
                     placed is not None and placed >= 1, fix=True,
                     detail=log.get("terrain placed in double precision", "not read"))
        checks.check("KSP.log: its safeguard never left a terrain as stock builds it",
                     log.get("correction refused") == "0", fix=True, detail=log.get("correction refused", "not read"))
    checks.exit()


if __name__ == "__main__":
    main()
