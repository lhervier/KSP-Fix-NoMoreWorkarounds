"""Validates the results of "Facility levels" from the Markdown of extract.py alone.

    python extract.py ../../non-regression/stock/facility-levels/career-fix.txt ../../non-regression/stock/facility-levels/career-fix.log.gz > out.md
    python validate.py out.md --install career-fix

--install names the install the run was played in, and so the claims checked:

    career-stock  without this mod: the protocol played as it says, each facility at the level of the step, the craft
                  on the launchpad or the runway at every arrival
    career-fix    with this mod as installed, its Statics fix at logLevel = Debug (setup.py): the same, the KSC out of
                  its sphere in every flight and back under it as each flight ends, and the launchpad and the runway
                  where they were at every arrival of a level, higher at each level

One PASS or FAIL per claim, exit code 0 when every claim passes. The claims marked (fix) are what this mod promises:
the results of a run without it, checked with --install career-fix, fail on those only; any other failing means the
protocol is broken. Python 3 alone.
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from statics import ksptest  # noqa: E402

LEVELS = ["1", "2", "3"]
FACILITIES = ["launchpad", "runway"]
ARRIVALS = ["launched", "reverted to launch (1)", "reverted to launch (2)", "quickloaded"]
# The launchpad and the runway stand metres above the height KSP computes for the ground under them: an arrival whose
# Difference reads less than a metre was not read on them.
DECK_MM = 1000.0
# With this mod, the launchpad and the runway stand where they were at every arrival of a level: within 0.5 mm, as the
# other pages of the statics ask (0.108 mm at most over four arrivals in the runs before the scripts, 2026-10-12).
FIX_MM = 0.5
# Each level of the launchpad is a model of its own, its deck metres above the one before (2,747, 4,954 and 7,629 mm
# above the ground KSP computes, 2026-10-12): at each level, the launchpad stands higher than at the level before by
# more than a metre, with this mod or without it. The runway rises by 53 and 185 mm only, less than it moves from one
# arrival to the next without this mod (up to 174 mm, 2026-10-12): with this mod alone, higher at each level.
PAD_RISE_MM = 1000.0
# Without this mod, the launchpad and the runway move from one arrival to the next by anything up to a float step and
# more (62.5 mm there): over the four arrivals of a level, by 34.9 to 162.5 mm in three runs (2026-12-08), 6.3 to
# 174.0 mm before the scripts (2026-10-12). Each one, at one level at least, by more than a tenth of a step: a level
# may hold still by chance.
STOCK_STEPS = 0.1


def first(cell):
    """The number a cell starts with: "0.111 mm" → 0.111; None when it holds none."""
    return ksptest.number((cell or "").split(" ")[0])


def validate(tables, install, checks):
    """Checks the claims of this page on tables, the Markdown of extract.py read by ksptest.read_tables, for a run
    played on install (one of --install), into checks. The page of BurstPQS checks the same claims on its runs
    (statics.page_validation)."""
    fixed = install == "career-fix"

    log = {row["line"]: row["count"] for row in tables.get("KSP.log", [[]])[0]}
    wanted = "1" if fixed else "0"
    checks.check("KSP.log: Statics fix installed %s time(s)" % wanted, log.get("Statics installed") == wanted,
                 fix=fixed, detail=log.get("Statics installed", "not read"))
    placed = "Kerbin: statics placed in double precision, first one 'KSC'"
    checks.check("KSP.log: the KSC taken out of its sphere first on Kerbin, %s time(s)" % wanted,
                 log.get(placed) == wanted, fix=fixed, detail=log.get(placed, "not read"))
    flights = tables.get("The KSC, flight by flight", [[]])[0]
    entered, seen = log.get("flights the run entered (launches, reverts, quickloads)"), log.get("flights in KSP.log")
    expected = len(LEVELS) * len(FACILITIES) * len(ARRIVALS)
    checks.check("KSP.log: a flight for each launch, revert and quickload of the run, %d" % expected,
                 entered == seen == str(expected),
                 detail="%s entered, %s in KSP.log" % (entered or "not read", seen or "not read"))
    # With this mod, the KSC out once and back once in each flight, the last one included: the run recovers the craft
    # before it quits KSP. Without it, neither line.
    pair = ("1", "1") if fixed else ("0", "0")
    wrong = ["%s (out %s, back %s)" % (f["flight"], f["KSC out of its sphere (Debug)"],
                                       f["KSC back under its sphere (Debug)"]) for f in flights
             if (f["KSC out of its sphere (Debug)"], f["KSC back under its sphere (Debug)"]) != pair]
    checks.check("KSP.log, at Debug: in every flight, the KSC taken out of its sphere once, and put back under it "
                 "once as the flight ends" if fixed else
                 "KSP.log: no line of the Statics fix taking the KSC out of its sphere or putting it back",
                 bool(flights) and not wrong, fix=fixed, detail=", ".join(wrong) or "all")
    exploded = ["%s (%s)" % (f["flight"], f["parts exploded"]) for f in flights if f["parts exploded"] != "0"]
    checks.check("KSP.log: no part explodes", bool(flights) and not exploded, detail=", ".join(exploded) or "none")
    checks.check("KSP.log: no warning of the Statics fix", log.get("warnings of the Statics fix") == "0",
                 detail=log.get("warnings of the Statics fix", "not read"))
    mine = log.get("errors and exceptions with this mod in their stack")
    checks.check("KSP.log: no error or exception with this mod in its stack", mine == "0", detail=mine or "not read")

    menus = {r["level"]: r for r in tables.get("The menus", [[]])[0]}
    off = []
    for level in LEVELS:
        row = menus.get(level, {})
        for facility in FACILITIES:
            cell = row.get("the %s's menu" % facility, "not read")
            if not cell.startswith("level %s of 3" % level):
                off.append("level %s: the %s's menu reads %s" % (level, facility, cell))
        if (row.get("from its menu") == "upgraded") != (level != "1"):
            off.append("level %s: %s" % (level, row.get("from its menu", "not read")))
    checks.check("the menus of the launchpad and the runway at level 1 of 3, then at levels 2 and 3, each upgraded "
                 "from its menu", bool(menus) and not off, detail="; ".join(off) or "all")

    lines = tables.get("The arrivals (mm)", [[]])[0]
    order = [(level, facility, arrival) for level in LEVELS for facility in FACILITIES for arrival in ARRIVALS]
    checks.check("%d arrivals: at each level, four on the launchpad, then four on the runway" % len(order),
                 [(r["level"], r["on"], r["arrival"]) for r in lines] == order,
                 detail="%d read" % len(lines))
    readings = tables.get("Readings", [[]])[0]
    off = ["%s (%s mm, %s)" % (r["section"], r["*Difference* (mm)"], r["situation"]) for r in readings
           if (ksptest.number(r["*Difference* (mm)"]) or 0) < DECK_MM or r["situation"] not in ("LANDED", "PRELAUNCH")]
    checks.check("every arrival on the launchpad or the runway, the craft landed: Difference above %g mm" % DECK_MM,
                 bool(readings) and not off, detail=", ".join(off) or "all")
    restless = [r["section"] for r in readings if r["rest (s)"] == "not at rest"]
    checks.check("the craft at rest at every arrival", not restless,
                 detail="not at rest at %s" % ", ".join(restless) if restless else "all")

    over = {(r["on"], r["level"]): r for r in tables.get("Over the arrivals", [[]])[0]}

    def lowest(facility, level):
        return ksptest.number(over.get((facility, level), {}).get("*Difference*, lowest"))

    def highest(facility, level):
        return ksptest.number(over.get((facility, level), {}).get("*Difference*, highest"))

    low = ["level %s (%s to %s mm)" % (b, highest("launchpad", a), lowest("launchpad", b))
           for a, b in zip(LEVELS, LEVELS[1:])
           if None in (lowest("launchpad", b), highest("launchpad", a))
           or lowest("launchpad", b) - highest("launchpad", a) <= PAD_RISE_MM]
    checks.check("the launchpad higher at each level than at the level before, by more than %g mm" % PAD_RISE_MM,
                 bool(over) and not low, detail=", ".join(low) or "all")
    where = {r["what"]: r["value"] for r in (tables.get("Over the arrivals", [[], []]) + [[]])[1]}
    step = first(where.get("float step there"))
    if not fixed:
        still = ["the %s (%s mm at most)" % (f, max(first(over.get((f, l), {}).get("spread")) or 0 for l in LEVELS))
                 for f in FACILITIES
                 if step is None or max(first(over.get((f, l), {}).get("spread")) or 0 for l in LEVELS)
                 <= STOCK_STEPS * step]
        checks.check("the launchpad and the runway each move over the arrivals of a level, at one level at least: by "
                     "more than %g float step" % STOCK_STEPS, bool(over) and step is not None and not still,
                     detail=", ".join(still) or "both (step %s mm)" % step)
    if fixed:
        moved = ["the %s at level %s (%s)" % (f, l, over.get((f, l), {}).get("spread", "not read"))
                 for f in FACILITIES for l in LEVELS
                 if first(over.get((f, l), {}).get("spread")) is None
                 or first(over.get((f, l), {}).get("spread")) > FIX_MM]
        checks.check("the launchpad and the runway where they were at every arrival of a level: within %g mm" % FIX_MM,
                     bool(over) and not moved, fix=True, detail=", ".join(moved) or "all")
        low = ["level %s (%s to %s mm)" % (b, highest("runway", a), lowest("runway", b))
               for a, b in zip(LEVELS, LEVELS[1:])
               if None in (lowest("runway", b), highest("runway", a)) or lowest("runway", b) <= highest("runway", a)]
        checks.check("the runway higher at each level than at every arrival of the level before", bool(over) and not low,
                     fix=True, detail=", ".join(low) or "all")


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("markdown", help="what extract.py wrote")
    parser.add_argument("--install", required=True, choices=["career-stock", "career-fix"])
    options = parser.parse_args()
    with open(options.markdown, encoding="utf-8") as f:
        tables = ksptest.read_tables(f.read())
    checks = ksptest.Checks()
    validate(tables, options.install, checks)
    checks.exit()


if __name__ == "__main__":
    main()
