"""Validates the results of "Parallax: coming back to a craft on its ground", from the Markdown of extract.py alone.

    python extract.py trips-parallax-fix.txt trips-parallax-fix.log.gz > out.md
    python validate.py out.md --install parallax-fix

--install names the install the run was played in, and so the claims checked:

    parallax-stock    without this mod: the craft is handed back at the same place, and the ground under it comes
                      back somewhere else at each round trip, before physics takes the craft over, Parallax drawing it
    parallax-fix      with this mod as installed: the craft and the ground under it come back at the same place,
                      Parallax drawing it

One PASS or FAIL per claim, exit code 0 when every claim passes. The claims marked (fix) are what this mod promises:
the results of a run without it, checked with --install parallax-fix, fail on those only; any other failing means
the protocol is broken. Python 3 alone.
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from terrain import ksptest  # noqa: E402

TRIPS = 6
# The distances of the game for a landed craft (VesselRanges): packed beyond 350 m, unloaded beyond 2500 m, loaded
# again under 2250 m, handed over to physics under 200 m. Each line is recorded on the right side of its own.
PACKED_M, UNLOADED_M, LOADED_M, PHYSICS_M = 350, 2500, 2250, 200
# The game holds a packed or unloaded craft where it is: the height it hands it back at, back in range (line 4), is
# the one it held it at once packed (line 2), within a thousandth of a millimetre on the approach page. Here On rails
# varies by a few hundredths, with this mod and without it (0.030 and 0.038 mm): Diag Landed Vessel reads the position
# of the craft in the scene, in single precision, and at line 4 the craft lies some 2 km from the floating origin, where
# a float step is 0.24 mm; held on rails by KSP Diag - On Rails, the craft had the same latitude, longitude and
# altitude, in double, as before the round trip. A tenth of a millimetre, still far below what the ground moves.
ON_RAILS_MM = 0.1
# On stock the ground has moved before the craft is back in range: from line 4 to line 5 it moved 0.023 mm at most on
# the approach page. A millimetre leaves room for a craft settling a hair to one side.
BACK_TO_SETTLED_MM = 1.0
# Without this mod the ground comes back somewhere else at each round trip, by up to about a float step (31.2 mm over
# the series in the first runs of this page, Parallax 1.0.5, the step 62.5 mm there): above a tenth of a step.
STOCK_SPREAD_STEPS = 0.1
# With this mod the ground came back within 0.059 mm and the craft within 0.115 mm over the series (the first runs of
# this page): the ground within 0.1 mm, the craft within a tenth of a float step, as on the loading page.
FIX_GROUND_MM = 0.1
FIX_SETTLED_STEPS = 0.1


def first(cell):
    """The number a cell starts with: "62.5 mm" → 62.5, "**-28.722**" → -28.722; None when it holds none."""
    return ksptest.number((cell or "").split(" ")[0].strip("*"))


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("markdown", help="what extract.py wrote")
    parser.add_argument("--install", required=True, choices=["parallax-stock", "parallax-fix"])
    options = parser.parse_args()
    with open(options.markdown, encoding="utf-8") as f:
        tables = ksptest.read_tables(f.read())
    checks = ksptest.Checks()
    fixed = options.install == "parallax-fix"

    log = {row["line"]: row["count"] for row in tables.get("KSP.log", [[]])[0]}
    # The latest Parallax and Kopernicus CKAN offers: whichever release, they must be loaded.
    versions = {row["assembly"]: row["version"] for row in tables.get("Versions", [[]])[0]}
    for name in ("ParallaxContinued", "Kopernicus"):
        version = versions.get(name, "not read")
        checks.check("KSP.log: %s loaded" % name, version not in ("not read", "not loaded"), detail=version)
    wanted = "1" if fixed else "0"
    checks.check("KSP.log: Terrain fix installed %s time(s)" % wanted, log.get("Terrain installed") == wanted,
                 fix=fixed, detail=log.get("Terrain installed", "not read"))

    rows = tables.get("Lines", [[]])[0]
    checks.check("%d round trips of five lines" % TRIPS, len(rows) == TRIPS * 5,
                 detail="%d lines" % len(rows))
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
                 % ON_RAILS_MM,
                 rails is not None and rails <= ON_RAILS_MM, detail="%s mm" % rails)
    settled = first(series.get("*Settled*, at the start and after each round trip"))
    ground = first(series.get("*Difference*, the same"))
    back = first(series.get("*Difference*, from line 4 to line 5, at most"))

    if not fixed:
        checks.check("the ground comes back somewhere else: Difference spreads over more than %g float step"
                     % STOCK_SPREAD_STEPS, ground is not None and step and ground > STOCK_SPREAD_STEPS * step,
                     detail="%s mm (step %s mm)" % (ground, step))
        checks.check("the ground has moved before physics takes the craft over: line 4 to line 5 within %g mm"
                     % BACK_TO_SETTLED_MM, back is not None and back <= BACK_TO_SETTLED_MM, detail="%s mm" % back)
    else:
        checks.check("the ground comes back at the same place: Difference within %g mm" % FIX_GROUND_MM,
                     ground is not None and ground <= FIX_GROUND_MM, fix=True, detail="%s mm" % ground)
        checks.check("the craft comes to rest at the same place: Settled within %g float step" % FIX_SETTLED_STEPS,
                     settled is not None and step and settled <= FIX_SETTLED_STEPS * step, fix=True,
                     detail="%s mm (step %s mm)" % (settled, step))
        checks.check("KSP.log: this mod placed the terrain of Kerbin in double precision",
                     log.get("terrain placed in double precision") == "1", fix=True,
                     detail=log.get("terrain placed in double precision", "not read"))
        checks.check("KSP.log: its safeguard never left a terrain as stock builds it",
                     log.get("correction refused") == "0", fix=True, detail=log.get("correction refused", "not read"))
    checks.exit()


if __name__ == "__main__":
    main()
