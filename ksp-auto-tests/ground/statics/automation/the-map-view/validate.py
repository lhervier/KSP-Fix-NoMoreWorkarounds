"""Validates the results of "The map view" from the Markdown of extract.py alone.

    python extract.py ../../non-regression/stock/the-map-view/fix.txt ../../non-regression/stock/the-map-view/fix.log.gz > out.md
    python validate.py out.md --install fix

--install names the install the run was played in, and so the claims checked:

    stock   without this mod: the protocol played as it says, the deck under the rover where it was with the map open
            and after it is closed, and the rover still
    fix     with this mod as installed, its Statics fix at logLevel = Debug (setup.py): the same, this mod having taken
            the KSC out of its sphere once before the first opening, and left it out while the map is open and once
            it is closed: the KSC does not move when the map opens or closes

One PASS or FAIL per claim, exit code 0 when every claim passes. The claims marked (fix) are what this mod promises:
the results of a run without it, checked with --install fix, fail on those only; any other failing means the protocol
is broken, or the map moves what it should not. Python 3 alone.
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from statics import ksptest  # noqa: E402

CYCLES = 3
# The map stays open ten seconds, read about once a second: fewer than eight readings means it was not read through.
LEAST_READINGS = 8
# The deck of the runway stands metres above the height KSP computes for the ground under it: a reading whose
# Difference reads less than a metre was not taken on the deck.
DECK_MM = 1000.0
# On the ground, nothing moves the deck under a rover lying still: without this mod, it stood within 0.108 mm of
# before opening while the map was open, and within 0.021 mm of the launch after each closing (stock.txt). Half a
# millimetre leaves room, and is far below what a KSC put back under its sphere moves the deck by: 52 mm in a run where
# this mod put it back at each opening of the map, having corrected it by 46.41 mm as it took it out.
DECK_MM_WITHIN = 0.5
# How far the rover, brakes on and at rest, may move while the map is open, in millimetres.
ROVER_MM = 5.0


def first(cell):
    """The number a cell starts with: "0.111 mm" → 0.111; None when it holds none."""
    return ksptest.number((cell or "").split(" ")[0])


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("markdown", help="what extract.py wrote")
    parser.add_argument("--install", required=True, choices=["stock", "fix"])
    options = parser.parse_args()
    with open(options.markdown, encoding="utf-8") as f:
        tables = ksptest.read_tables(f.read())
    checks = ksptest.Checks()
    fixed = options.install == "fix"

    log = {row["line"]: row["count"] for row in tables.get("KSP.log", [[]])[0]}
    wanted = "1" if fixed else "0"
    checks.check("KSP.log: Statics fix installed %s time(s)" % wanted, log.get("Statics installed") == wanted,
                 fix=fixed, detail=log.get("Statics installed", "not read"))
    placed = "Kerbin: statics placed in double precision, first one 'KSC'"
    checks.check("KSP.log: the KSC taken out of its sphere first on Kerbin, %s time(s)" % wanted,
                 log.get(placed) == wanted, fix=fixed, detail=log.get(placed, "not read"))
    windows = tables.get("The KSC at Debug, by opening of the map", [[]])[0]
    expected = [["launched", "1" if fixed else "0", "0"]]
    for n in range(1, CYCLES + 1):
        expected += [["map open %d" % n, "0", "0"], ["map closed %d" % n, "0", "0"]]
    got = [[w["from"], w["KSC out of its sphere"], w["KSC back under its sphere"]] for w in windows]
    checks.check("KSP.log, at Debug: the KSC taken out of its sphere %s after the launch, and neither put back "
                 "under it nor taken out again as the map opens or closes, before the run quits KSP"
                 % ("once" if fixed else "never"),
                 got == expected, fix=fixed,
                 detail="; ".join("%s: %s out, %s back" % tuple(g) for g in got) or "not read")
    checks.check("KSP.log: the run quits KSP once", log.get("the run quits KSP") == "1",
                 detail=log.get("the run quits KSP", "not read"))
    checks.check("KSP.log: no warning of the Statics fix", log.get("warnings of the Statics fix") == "0",
                 detail=log.get("warnings of the Statics fix", "not read"))
    checks.check("KSP.log: no part explodes", log.get("Exploded") == "0", detail=log.get("Exploded", "not read"))
    # As KSP starts, KSP Community Fixes ends the stock loader by an exception of its own, on purpose: not counted.
    errors = (log.get("errors, before the run quits KSP"),
              log.get("exceptions, but KSP Community Fixes ending the stock loader as KSP starts"))
    checks.check("KSP.log: no error nor exception before the run quits KSP, but the one KSP Community Fixes throws on "
                 "purpose as KSP starts", errors == ("0", "0"),
                 detail="%s error(s), %s exception(s)" % tuple(e or "not read" for e in errors))

    lines = tables.get("Readings", [[]])[0]
    sections = ["launched"] + [s % n for n in range(1, CYCLES + 1) for s in ("map open %d", "map closed %d")]
    checks.check("the protocol played: %s" % ", ".join(sections), [r["section"] for r in lines] == sections,
                 detail=", ".join(r["section"] for r in lines) or "none")
    maps = [r["map"] for r in lines]
    checks.check("the map opened and closed %d times, as map_view answered" % CYCLES,
                 maps == ["—"] + ["open", "closed"] * CYCLES, detail=", ".join(maps) or "none")
    rover = tables.get("The rover with the map open", [[]])[0]
    few = ["%s (%s)" % (r["map"], r["readings"]) for r in rover if (ksptest.number(r["readings"]) or 0) < LEAST_READINGS]
    checks.check("at least %d readings while the map is open, each time" % LEAST_READINGS,
                 len(rover) == CYCLES and not few, detail=", ".join(few) or "%d openings" % len(rover))
    at_rest = [r for r in lines if not r["section"].startswith("map open")]
    off = ["%s (%s mm, %s)" % (r["section"], r["*Difference* (mm)"], r["situation"]) for r in at_rest
           if (ksptest.number(r["*Difference* (mm)"]) or 0) < DECK_MM or r["situation"] not in ("LANDED", "PRELAUNCH")]
    checks.check("every reading at rest on the deck, the rover landed: Difference above %g mm" % DECK_MM, not off,
                 detail=", ".join(off) or "all")
    restless = [r["section"] for r in at_rest if r["rest (s)"] == "not at rest"]
    checks.check("the rover at rest at every reading at rest", not restless,
                 detail="not at rest at %s" % ", ".join(restless) if restless else "all")

    deck = tables.get("The deck under the rover (mm)", [[]])[0]
    moved = [(r["map"], first(r["map open, farthest from before"])) for r in deck]
    jumps = ["map %s: %s mm" % (n, v) for n, v in moved if v is None or v > DECK_MM_WITHIN]
    checks.check("the deck where it was while the map is open: within %g mm of before opening, each time"
                 % DECK_MM_WITHIN, len(moved) == CYCLES and not jumps, fix=fixed,
                 detail=", ".join(jumps) or "largest %s mm" % max(v for _, v in moved) if moved else "not read")
    after = [(r["map"], ksptest.number(r["after closing, from the launch"])) for r in deck]
    away = ["map %s: %s mm" % (n, v) for n, v in after if v is None or abs(v) > DECK_MM_WITHIN]
    checks.check("the deck where it was after each closing of the map: within %g mm of the launch" % DECK_MM_WITHIN,
                 len(after) == CYCLES and not away, fix=fixed,
                 detail=", ".join(away) or "largest %.3f mm" % max(abs(v) for _, v in after) if after else "not read")
    far = [(r["map"], first(r["farthest from where it lay (mm)"])) for r in rover]
    moving = ["map %s: %s mm" % (n, v) for n, v in far if v is None or v > ROVER_MM]
    checks.check("the rover still while the map is open: within %g mm of where it lay, each time" % ROVER_MM,
                 len(far) == CYCLES and not moving,
                 detail=", ".join(moving) or "largest %s mm" % max(v for _, v in far) if far else "not read")
    checks.exit()


if __name__ == "__main__":
    main()
