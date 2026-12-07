"""Validates the results of "BurstPQS: the bodies it leaves to stock", from the Markdown of extract.py alone.

    python extract.py loads-burstpqs-rss-fix.txt loads-burstpqs-rss-fix.log.gz > out.md
    python validate.py out.md --install burstpqs-rss-fix

--install names the install the run was played in, and so the claims checked:

    burstpqs-rss-stock  BurstPQS without this mod: it builds the Moon, whose ground comes back at the same place at
                        each load, and gives the Earth back to stock, and no other body, whose ground comes back
                        somewhere else
    burstpqs-rss-fix    with this mod as installed: it leaves the Moon to BurstPQS, takes the Earth over, and the
                        craft and the ground under it come back at the same place on both

Real Solar System ships a Burst version of the terrain mod of the Earth that KSP does not load (it asks for a later
release of Real Solar System): the day a release ships one that loads, BurstPQS builds the Earth, the claims that it
gives it back to stock fail, and the limit is to be looked at again.

One PASS or FAIL per claim, exit code 0 when every claim passes. The claims marked (fix) are what this mod promises:
the results of a run without it, checked with --install burstpqs-rss-fix, fail on those only; any other failing
means the protocol is broken. Python 3 alone.
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import terrain  # noqa: E402
from terrain import ksptest  # noqa: E402

LOADS = 6
WORLDS = [terrain.LOADING[w] for w in terrain.RSS_WORLDS]
# KSP hands the craft back at the same place at every load, as on the loading page.
ON_RAILS_MM = 0.01
# A body BurstPQS builds, or this mod places, holds its ground as this mod does on the loading page under Real Solar
# System: within 0.5 mm (the Moon 0.10 mm with BurstPQS alone, 0.18 with this mod too; the Earth 0.40 mm with this
# mod, BurstPQS 1.0.36, 2026-12-05).
HOLD_MM = 0.5
# A body left to stock: its ground comes back somewhere else by more than a tenth of a float step, as on the loading
# page without this mod (the Earth 1,032.8 mm with BurstPQS alone, 2026-12-05).
STOCK_SPREAD_STEPS = 0.1
# The craft comes to rest at the same place, as on the loading page.
SETTLED_STEPS = 0.1
REST_MAX_S = 120


def first(cell):
    """The number a cell starts with: "62.5 mm" → 62.5, "**43.612**" → 43.612; None when it holds none."""
    return ksptest.number((cell or "").split(" ")[0].strip("*"))


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("markdown", help="what extract.py wrote")
    parser.add_argument("--install", required=True, choices=["burstpqs-rss-stock", "burstpqs-rss-fix"])
    options = parser.parse_args()
    with open(options.markdown, encoding="utf-8") as f:
        tables = ksptest.read_tables(f.read())
    checks = ksptest.Checks()
    fixed = options.install.endswith("fix")

    terrain.check_burstpqs(checks, tables, ["Moon", "Earth"], fixed, given_back=["Earth"])
    log = {row["line"]: row["count"] for row in tables.get("KSP.log", [[]])[0]}
    checks.check("KSP.log: the Earth is the only body BurstPQS gives back to stock",
                 log.get("BurstPQS gives a body back to stock") == log.get("BurstPQS gives Earth back to stock"),
                 detail="%s lines, %s for the Earth" % (log.get("BurstPQS gives a body back to stock", "not read"),
                                                        log.get("BurstPQS gives Earth back to stock", "not read")))
    rows = tables.get("Loads", [[]])[0]
    loads = len(WORLDS) * LOADS
    checks.check("%d loads of each of %s, KSP.log saying the same" % (LOADS, ", ".join(WORLDS)),
                 len(rows) == loads and log.get("initializing flight mode") == str(loads),
                 detail="%d loads read, %s in KSP.log" % (len(rows), log.get("initializing flight mode", "none")))
    slow = ["%s %s" % (r["series"], r["load"]) for r in rows
            if (ksptest.number(r["rest (s)"]) or REST_MAX_S + 1) > REST_MAX_S]
    checks.check("the craft comes to rest at every load", not slow, detail="not at rest: %s" % (", ".join(slow) or "none"))

    settled = {r["series"]: r for r in tables.get("Settled", [[]])[0]}
    rails = {w: first(settled.get(w, {}).get("spread of *On rails*")) for w in WORLDS}
    checks.check("KSP hands the craft back at the same place: On rails within %g mm" % ON_RAILS_MM,
                 all(v is not None and v <= ON_RAILS_MM for v in rails.values()),
                 detail=", ".join("%s %s" % (w, v) for w, v in rails.items()))
    ground = {r["load"]: r for r in tables.get("Difference (mm)", [[]])[0]}
    spread = {w: first(ground.get("**lowest to highest**", {}).get(w)) for w in WORLDS}
    settled_spread = {w: first(settled.get(w, {}).get("spread of *Settled*")) for w in WORLDS}
    steps = {w: first(settled.get(w, {}).get("float step there")) for w in WORLDS}

    def holds(w):
        return (spread[w] is not None and spread[w] <= HOLD_MM and settled_spread[w] is not None and steps[w]
                and settled_spread[w] <= SETTLED_STEPS * steps[w])

    def detail(w):
        return "ground %s mm, craft %s mm (step %s mm)" % (spread[w], settled_spread[w], steps[w])

    moon, earth = WORLDS
    checks.check("BurstPQS holds the ground of %s: Difference within %g mm, the craft within %g float step"
                 % (moon, HOLD_MM, SETTLED_STEPS), holds(moon), fix=fixed, detail=detail(moon))
    if not fixed:
        checks.check("the ground of %s, left to stock, comes back somewhere else: Difference spreads over more than "
                     "%g float step" % (earth, STOCK_SPREAD_STEPS),
                     spread[earth] is not None and steps[earth] and spread[earth] > STOCK_SPREAD_STEPS * steps[earth],
                     detail="%s mm (step %s mm)" % (spread[earth], steps[earth]))
    else:
        checks.check("this mod holds the ground of %s: Difference within %g mm, the craft within %g float step"
                     % (earth, HOLD_MM, SETTLED_STEPS), holds(earth), fix=True, detail=detail(earth))
        moves = [r for r in rows if r["moved by KSP"] != "—"]
        checks.check("KSP moved the craft itself at no load", not moves, fix=True,
                     detail=", ".join("%s %s %s" % (r["series"], r["load"], r["moved by KSP"]) for r in moves)
                     or "none")
    checks.exit()


if __name__ == "__main__":
    main()
