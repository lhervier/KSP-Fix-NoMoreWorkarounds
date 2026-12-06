"""Validates the results of "Kerbal Planetary Base Systems: a base on the ground", from the Markdown of extract.py
alone.

    python extract.py loads-kpbs-fix.txt loads-kpbs-fix.log.gz > out.md
    python validate.py out.md --install kpbs-fix

--install names the install the run was played in, and so the claims checked:

    kpbs-stock    without this mod: KSP puts the base back at the same place, and the ground under it comes back
                  somewhere else at each load
    kpbs-fix      with this mod as installed: the base and the ground under it come back at the same place, and the
                  base does not rise as the flight loads

One PASS or FAIL per claim, exit code 0 when every claim passes. The claims marked (fix) are what this mod promises:
the results of a run without it, checked with --install kpbs-fix, fail on those only; any other failing means the
protocol is broken. Python 3 alone.
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import terrain  # noqa: E402
from terrain import ksptest  # noqa: E402

LOADS = 6
WORLD = terrain.LOADING["kerbin"]
INSTALLS = ["kpbs-stock", "kpbs-fix"]
# The thresholds of "Checking the ground: loading the same save" on the stock worlds (loading/validate.py).
ON_RAILS_MM = 0.01
STOCK_SPREAD_STEPS = 0.1
FIX_SPREAD_MM = 0.1
FIX_SETTLED_STEPS = 0.1
REST_MAX_S = 120
# The save the page loads was saved again with this mod (_setup, step 2). Made on stock, the base lay 35 mm inside
# the ground of this mod and rose 48 to 51 mm at every load, 12 to 16 mm above where it came to rest (2026-12-06);
# saved again, it lies on it. 1 mm, as the Highest of the other pages: what is left is the base settling, not a jump.
FIX_HIGHEST_MM = 1.0


def first(cell):
    """The number a cell starts with: "62.5 mm" → 62.5, "**43.612**" → 43.612; None when it holds none."""
    return ksptest.number((cell or "").split(" ")[0].strip("*"))


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("markdown", help="what extract.py wrote")
    parser.add_argument("--install", required=True, choices=INSTALLS)
    options = parser.parse_args()
    with open(options.markdown, encoding="utf-8") as f:
        tables = ksptest.read_tables(f.read())
    checks = ksptest.Checks()
    fixed = options.install == "kpbs-fix"

    log = {row["line"]: row["count"] for row in tables.get("KSP.log", [[]])[0]}
    # The latest Kerbal Planetary Base Systems CKAN offers: whichever release, its plugin must be loaded.
    version = {row["assembly"]: row["version"] for row in tables.get("Versions", [[]])[0]}.get(
        "PlanetarySurfaceStructures", "not read")
    checks.check("KSP.log: Kerbal Planetary Base Systems loaded", version not in ("not read", "not loaded"),
                 detail=version)
    wanted = "1" if fixed else "0"
    checks.check("KSP.log: Terrain fix installed %s time(s)" % wanted, log.get("Terrain installed") == wanted,
                 fix=fixed, detail=log.get("Terrain installed", "not read"))

    rows = tables.get("Loads", [[]])[0]
    checks.check("%d loads of the base, KSP.log saying the same" % LOADS,
                 len(rows) == LOADS and log.get("initializing flight mode") == str(LOADS),
                 detail="%d loads read, %s in KSP.log" % (len(rows), log.get("initializing flight mode", "none")))
    slow = ["load %s" % r["load"] for r in rows if (ksptest.number(r["rest (s)"]) or REST_MAX_S + 1) > REST_MAX_S]
    checks.check("the base comes to rest at every load", not slow, detail="not at rest: %s" % (", ".join(slow) or "none"))

    moved = {r["load"]: first(r.get(WORLD)) for r in tables.get("Moved (mm)", [[]])[0]}
    unread = ["load %s" % n for n, v in moved.items() if v is None]
    checks.check("both instruments recorded at every load", len(moved) == LOADS and not unread,
                 detail="not read: %s" % (", ".join(unread) or "none"))

    settled = {r["series"]: r for r in tables.get("Settled", [[]])[0]}.get(WORLD, {})
    rails = first(settled.get("spread of *On rails*"))
    checks.check("KSP hands the base back at the same place: On rails within %g mm" % ON_RAILS_MM,
                 rails is not None and rails <= ON_RAILS_MM, detail="%s mm" % rails)

    ground = {r["load"]: r for r in tables.get("Difference (mm)", [[]])[0]}
    ground_spread = first(ground.get("**lowest to highest**", {}).get(WORLD))
    settled_spread = first(settled.get("spread of *Settled*"))
    step = first(settled.get("float step there"))
    highest = {r["load"]: first(r.get(WORLD)) for r in tables.get("Highest (mm)", [[]])[0] if r["load"].isdigit()}
    moves = [r for r in rows if r["moved by KSP"] != "—"]

    if not fixed:
        checks.check("the ground comes back somewhere else: Difference spreads over more than %g float step"
                     % STOCK_SPREAD_STEPS,
                     ground_spread is not None and step and ground_spread >= STOCK_SPREAD_STEPS * step,
                     detail="%s mm (step %s)" % (ground_spread, step))
    else:
        checks.check("the base comes to rest at the same place: Settled within %g float step" % FIX_SETTLED_STEPS,
                     settled_spread is not None and step and settled_spread <= FIX_SETTLED_STEPS * step, fix=True,
                     detail="%s mm (step %s)" % (settled_spread, step))
        checks.check("the ground comes back at the same place: Difference within %g mm" % FIX_SPREAD_MM,
                     ground_spread is not None and ground_spread <= FIX_SPREAD_MM, fix=True,
                     detail="%s mm" % ground_spread)
        checks.check("the base does not rise as the flight loads: Highest within %g mm at every load"
                     % FIX_HIGHEST_MM,
                     len(highest) == LOADS and all(v is not None and v <= FIX_HIGHEST_MM for v in highest.values()),
                     fix=True, detail=", ".join("load %s %s" % (n, terrain.mm3(v)) for n, v in highest.items()))
        checks.check("KSP moved the base itself at no load", not moves, fix=True,
                     detail=", ".join("load %s %s" % (r["load"], r["moved by KSP"]) for r in moves) or "none")
        checks.check("KSP.log: this mod placed the terrain of Kerbin in double precision",
                     log.get("terrain placed in double precision") == "1", fix=True,
                     detail=log.get("terrain placed in double precision", "not read"))
        checks.check("KSP.log: its safeguard never left a terrain as stock builds it",
                     log.get("correction refused") == "0", fix=True, detail=log.get("correction refused", "not read"))
    checks.exit()


if __name__ == "__main__":
    main()
