"""Validates the results of "Checking the ROCs: loading the same save", from the Markdown of extract.py alone.

    python extract.py ../../checking/loading/loads-fix.txt ../../checking/loading/loads-fix.log.gz > out.md
    python validate.py out.md --install fix

--install names the install the run was played in, and so the claims checked:

    stock   without this mod: KSP hands the kerbal back at the same place, and the stone under it comes back somewhere
            else at each load, the kerbal with it
    fix     with this mod as installed: the stone comes back at the same place, and the kerbal comes to rest there

One PASS or FAIL per claim, exit code 0 when every claim passes. The claims marked (fix) are what this mod promises:
the results of a run without it, checked with --install fix, fail on those only; any other failing means the protocol
is broken. Python 3 alone.
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import rocs  # noqa: E402
from rocs import ksptest  # noqa: E402

WORLD = "Mun"
# KSP hands the kerbal back at the same place at every load: On rails 202,138,106.103 mm on every load of the campaign
# before, with and without the fix of the surface features.
ON_RAILS_MM = 0.01
# Without this mod, the top of the stone under the kerbal (Difference: KSP Diag - Terrain Height hits the stone) came
# back 32.0 mm apart over six loads, and the kerbal settled 28.5 mm apart, where a float steps by 15.6 mm (2026-12-14):
# the stone comes back where the rounding of its holder puts it. A tenth of a step, as on the loading page of the
# ground, is far below it.
STOCK_SPREAD_STEPS = 0.1
# With this mod, the top of the stone came back within 0.009 mm and the kerbal settled within 0.010 mm (2026-12-14).
FIX_SPREAD_MM = 0.1
# A craft at rest within this time, at every load.
REST_MAX_S = 120


def first(cell):
    """The number a cell starts with: "15.6 mm" → 15.6, "**10.040**" → 10.04; None when it holds none."""
    return ksptest.number((cell or "").split(" ")[0].strip("*"))


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("markdown", help="what extract.py wrote")
    parser.add_argument("--install", required=True, choices=sorted(rocs.INSTALLS))
    options = parser.parse_args()
    with open(options.markdown, encoding="utf-8") as f:
        tables = ksptest.read_tables(f.read())
    checks = ksptest.Checks()
    fixed = options.install != "stock"
    loads = rocs.LOADING_LOADS

    log = {row["line"]: row["count"] for row in tables.get("KSP.log", [[]])[0]}
    wanted = "1" if fixed else "0"
    checks.check("KSP.log: Terrain fix installed %s time(s)" % wanted, log.get("Terrain installed") == wanted,
                 fix=fixed, detail=log.get("Terrain installed", "not read"))
    checks.check("KSP.log: Surface features fix installed %s time(s)" % wanted, log.get("Rocs installed") == wanted,
                 fix=fixed, detail=log.get("Rocs installed", "not read"))

    rows = tables.get("Loads", [[]])[0]
    checks.check("%d loads of the save, KSP.log saying the same" % loads,
                 len(rows) == loads and log.get("initializing flight mode") == str(loads),
                 detail="%d loads read, %s in KSP.log" % (len(rows), log.get("initializing flight mode", "none")))
    landed = [r for r in rows if r["situation"] == "LANDED"]
    checks.check("the kerbal is landed at every load", bool(rows) and len(landed) == len(rows),
                 detail="%d of %d" % (len(landed), len(rows)))
    slow = [r["load"] for r in rows if (ksptest.number(r["rest (s)"]) or REST_MAX_S + 1) > REST_MAX_S]
    checks.check("both craft come to rest at every load", not slow,
                 detail="not at rest: %s" % (", ".join(slow) or "none"))
    # A kerbal is a craft of a single part: KSP sets it back onto the ground itself when it finds it more than 10 cm
    # off. A load it moved tells nothing of the stone.
    moves = [r for r in rows if r["moved by KSP"] != "—"]
    checks.check("KSP moved the kerbal itself at no load", not moves,
                 detail=", ".join("load %s %s" % (r["load"], r["moved by KSP"]) for r in moves) or "none")

    moved = tables.get("Moved (mm)", [[]])[0]
    unread = [r["load"] for r in moved if ksptest.number(r.get(WORLD, "").split(" *")[0]) is None]
    checks.check("both instruments recorded at every load", len(moved) == loads and not unread,
                 detail="not read: %s" % (", ".join(unread) or "none"))

    settled = {r["series"]: r for r in tables.get("Settled", [[]])[0]}.get(WORLD, {})
    rails = first(settled.get("spread of *On rails*"))
    checks.check("KSP hands the kerbal back at the same place: On rails within %g mm" % ON_RAILS_MM,
                 rails is not None and rails <= ON_RAILS_MM, detail="%s mm" % rails)
    spread = first(settled.get("spread of *Settled*"))
    step = first(settled.get("float step there"))
    stone = first({r["load"]: r for r in tables.get("Difference (mm)", [[]])[0]}
                  .get("**lowest to highest**", {}).get(WORLD))

    if not fixed:
        low = STOCK_SPREAD_STEPS * (step or 0)
        checks.check("the stone comes back somewhere else: Difference spreads over more than %g float step"
                     % STOCK_SPREAD_STEPS, stone is not None and bool(step) and stone > low,
                     detail="%s mm (step %s mm)" % (stone, step))
        checks.check("the kerbal with it: Settled spreads over more than %g float step" % STOCK_SPREAD_STEPS,
                     spread is not None and bool(step) and spread > low, detail="%s mm (step %s mm)" % (spread, step))
    else:
        checks.check("the stone comes back at the same place: Difference within %g mm" % FIX_SPREAD_MM,
                     stone is not None and stone <= FIX_SPREAD_MM, fix=True, detail="%s mm" % stone)
        checks.check("the kerbal comes to rest at the same place: Settled within %g mm" % FIX_SPREAD_MM,
                     spread is not None and spread <= FIX_SPREAD_MM, fix=True, detail="%s mm" % spread)
        checks.check("KSP.log: this mod drew the surface features of the Mun from their quads",
                     log.get("features drawn from their quads") not in (None, "0"), fix=True,
                     detail=log.get("features drawn from their quads", "not read"))
        checks.check("KSP.log: every holder hung from its quad", log.get("holder not hung") == "0", fix=True,
                     detail=log.get("holder not hung", "not read"))
    checks.exit()


if __name__ == "__main__":
    main()
