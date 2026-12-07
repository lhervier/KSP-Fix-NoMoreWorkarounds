"""Validates the results of "BurstPQS: the campaigns" (loading the same save), from the Markdown of extract.py alone.

    python extract.py loads-burstpqs-fix.txt loads-burstpqs-fix.log.gz > out.md
    python validate.py out.md --install burstpqs-fix

--install names the install the run was played in, and so the claims checked:

    burstpqs-stock    BurstPQS without this mod: it builds the four worlds, and the craft and the ground under it come
                      back at the same place, the ground where this mod puts it without BurstPQS
    burstpqs-fix      with this mod as installed: the same, this mod leaving the four worlds to BurstPQS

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

LOADS = 6
WORLDS = [terrain.LOADING[w] for w in terrain.STOCK_WORLDS]
# KSP hands the craft back at the same place at every load, as on the loading page.
ON_RAILS_MM = 0.01
# BurstPQS holds the ground as this mod does on the loading page: within 0.1 mm (0.030 mm at most with BurstPQS
# alone, 0.025 with this mod too, BurstPQS 1.0.30, 2026-11-04), the craft within a tenth of a float step.
GROUND_MM = 0.1
SETTLED_STEPS = 0.1
# The ground BurstPQS builds is the ground this mod builds without it: within 0.043 mm on these saves (BurstPQS
# 1.0.30, Kopernicus 252, 2026-11-04).
SAME_GROUND_MM = 0.05
REST_MAX_S = 120


def first(cell):
    """The number a cell starts with: "62.5 mm" → 62.5, "**43.612**" → 43.612; None when it holds none."""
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

    terrain.check_burstpqs(checks, tables, WORLDS, fixed)
    log = {row["line"]: row["count"] for row in tables.get("KSP.log", [[]])[0]}
    rows = tables.get("Loads", [[]])[0]
    loads = len(WORLDS) * LOADS
    checks.check("%d loads of each of %s, KSP.log saying the same" % (LOADS, ", ".join(WORLDS)),
                 len(rows) == loads and log.get("initializing flight mode") == str(loads),
                 detail="%d loads read, %s in KSP.log" % (len(rows), log.get("initializing flight mode", "none")))
    slow = ["%s %s" % (r["series"], r["load"]) for r in rows
            if (ksptest.number(r["rest (s)"]) or REST_MAX_S + 1) > REST_MAX_S]
    checks.check("the craft comes to rest at every load", not slow, detail="not at rest: %s" % (", ".join(slow) or "none"))
    moved = tables.get("Moved (mm)", [[]])[0]
    unread = ["%s %s" % (w, r["load"]) for r in moved for w in WORLDS
              if ksptest.number(r.get(w, "").split(" *")[0]) is None]
    checks.check("both instruments recorded at every load", len(moved) == LOADS and not unread,
                 detail="not read: %s" % (", ".join(unread) or "none"))

    settled = {r["series"]: r for r in tables.get("Settled", [[]])[0]}
    rails = {w: first(settled.get(w, {}).get("spread of *On rails*")) for w in WORLDS}
    checks.check("KSP hands the craft back at the same place: On rails within %g mm" % ON_RAILS_MM,
                 all(v is not None and v <= ON_RAILS_MM for v in rails.values()),
                 detail=", ".join("%s %s" % (w, v) for w, v in rails.items()))
    ground = {r["load"]: r for r in tables.get("Difference (mm)", [[]])[0]}
    spread = {w: first(ground.get("**lowest to highest**", {}).get(w)) for w in WORLDS}
    settled_spread = {w: first(settled.get(w, {}).get("spread of *Settled*")) for w in WORLDS}
    steps = {w: first(settled.get(w, {}).get("float step there")) for w in WORLDS}
    checks.check("the craft comes to rest at the same place: Settled within %g float step on every world"
                 % SETTLED_STEPS,
                 all(settled_spread[w] is not None and steps[w] and settled_spread[w] <= SETTLED_STEPS * steps[w]
                     for w in WORLDS), fix=fixed,
                 detail=", ".join("%s %s mm (step %s)" % (w, settled_spread[w], steps[w]) for w in WORLDS))
    checks.check("the ground comes back at the same place: Difference within %g mm on every world" % GROUND_MM,
                 all(v is not None and v <= GROUND_MM for v in spread.values()), fix=fixed,
                 detail=", ".join("%s %s mm" % (w, v) for w, v in spread.items()))
    moves = [r for r in rows if r["moved by KSP"] != "—"]
    checks.check("KSP moved the craft itself at no load", not moves, fix=fixed,
                 detail=", ".join("%s %s %s" % (r["series"], r["load"], r["moved by KSP"]) for r in moves) or "none")
    against = {r["series"]: first(r["apart"]) for r in tables.get("Against this mod without BurstPQS (mm)", [[]])[0]}
    checks.check("the ground is the one this mod builds without BurstPQS: within %g mm on every world"
                 % SAME_GROUND_MM, len(against) == len(WORLDS) and
                 all(v is not None and v <= SAME_GROUND_MM for v in against.values()), fix=fixed,
                 detail=", ".join("%s %s mm" % (w, v) for w, v in against.items()) or "not read")
    checks.exit()


if __name__ == "__main__":
    main()
