"""Validates the results of "Destroyed buildings" from the Markdown of extract.py alone.

    python extract.py ../../non-regression/stock/destroyed-buildings/career-fix.txt ../../non-regression/stock/destroyed-buildings/career-fix.log.gz > out.md
    python validate.py out.md --install career-fix

--install names the install the run was played in, and so the claims checked:

    career-stock  without this mod: the protocol played as it says, the VAB brought down, in ruins in the next flights
                  and through a quickload, then repaired; the launchpad moving from one arrival to the next
    career-fix    with this mod as installed, its Statics fix at logLevel = Debug (setup.py): the same, the KSC out of
                  its sphere in every flight, the drops included, back under it as each flight ends, and the launchpad
                  and the runway where they were at every arrival

One PASS or FAIL per claim, exit code 0 when every claim passes. The claims marked (fix) are what this mod promises:
the results of a run without it, checked with --install career-fix, fail on those only; any other failing means the
protocol is broken. Python 3 alone.
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from statics import ksptest  # noqa: E402

ARRIVALS = [("the fairing launched", "launchpad"), ("reverted to launch", "launchpad"),
            ("the rover launched", "runway"),
            ("the quickload", "runway"), ("the rocket launched", "launchpad")]
# The launchpad and the runway stand metres above the height KSP computes for the ground under them: an arrival whose
# Difference reads less than a metre was not read on them.
DECK_MM = 1000.0
# With this mod, the launchpad and the runway stand where they were at every arrival: within 0.5 mm, as the other
# pages of the statics ask (0.014 and 0.215 mm in the runs before the scripts, 2026-10-12).
FIX_MM = 0.5
# Without this mod, the launchpad moves from one arrival to the next by anything up to a float step and more (62.5 mm
# there): over its three arrivals, by more than a tenth of a step in every run (41.9 to 127.2 mm in four runs with the
# fairing and two with the craft of tanks, 2026-12-08; 70.8 mm before the scripts). The runway, over its two, by 3.2 to
# 129.8 mm: read, not judged.
STOCK_STEPS = 0.1
# The VAB, step by step, as the protocol leaves it: the KSP of the run reads each piece of it in flight.
VAB = [("a second after the first drop brings it down", "collapsing"), ("reverted to launch", "intact"),
       ("once the second drop has brought it down", "destroyed"), ("the rover launched", "destroyed"),
       ("the quickload", "destroyed"), ("the rocket launched", "intact")]


def first(cell):
    """The number a cell starts with: "0.111 mm" → 0.111; None when it holds none."""
    return ksptest.number((cell or "").split(" ")[0])


def part(cell, word):
    """The number before word in a cell of the VAB's menu: "level 1 of 3, damage 100 %" with "damage" → 100."""
    words = (cell or "").replace(",", " ").split()
    for i, w in enumerate(words[:-1]):
        if w == word:
            return ksptest.number(words[i + 1])
    return None


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("markdown", help="what extract.py wrote")
    parser.add_argument("--install", required=True, choices=["career-stock", "career-fix"])
    options = parser.parse_args()
    with open(options.markdown, encoding="utf-8") as f:
        tables = ksptest.read_tables(f.read())
    checks = ksptest.Checks()
    fixed = options.install == "career-fix"

    log = {row["line"]: row["count"] for row in tables.get("KSP.log", [[]])[0]}
    wanted = "1" if fixed else "0"
    checks.check("KSP.log: Statics fix installed %s time(s)" % wanted, log.get("Statics installed") == wanted,
                 fix=fixed, detail=log.get("Statics installed", "not read"))
    placed = "Kerbin: statics placed in double precision, first one 'KSC'"
    checks.check("KSP.log: the KSC taken out of its sphere first on Kerbin, %s time(s)" % wanted,
                 log.get(placed) == wanted, fix=fixed, detail=log.get(placed, "not read"))
    flights = tables.get("The KSC, flight by flight", [[]])[0]
    entered, seen = log.get("flights the run entered (launches, reverts, quickload)"), log.get("flights in KSP.log")
    checks.check("KSP.log: a flight for each launch, revert and quickload of the run, five at least",
                 entered is not None and entered == seen and int(entered) >= len(ARRIVALS),
                 detail="%s entered, %s in KSP.log" % (entered or "not read", seen or "not read"))
    # With this mod, the KSC out once and back once in each flight; the last flight ends as the run quits KSP, and what
    # the Statics fix writes then is not read. Without it, neither line.
    def expected(i):
        if not fixed:
            return "0", "0"
        return "1", "0" if i == len(flights) - 1 else "1"
    wrong = ["%s (out %s, back %s)" % (f["flight"], f["KSC out of its sphere (Debug)"],
                                       f["KSC back under its sphere (Debug)"]) for i, f in enumerate(flights)
             if (f["KSC out of its sphere (Debug)"], f["KSC back under its sphere (Debug)"]) != expected(i)]
    checks.check("KSP.log, at Debug: in every flight, the KSC taken out of its sphere once, and put back under it "
                 "once as the flight ends (the last one: as KSP quits)" if fixed else
                 "KSP.log: no line of the Statics fix taking the KSC out of its sphere or putting it back",
                 bool(flights) and not wrong, fix=fixed, detail=", ".join(wrong) or "all")
    # A drop breaks up the fairing; nothing else explodes.
    dropped = [f for f in flights if f["drops"] not in ("0", "—")]
    off = ["%s (%s drop(s), %s exploded)" % (f["flight"], f["drops"], f["parts exploded"]) for f in flights
           if (f in dropped) != (f["parts exploded"] != "0")]
    checks.check("KSP.log: parts explode in the flights of the drops, and in no other", bool(dropped) and not off,
                 detail=", ".join(off) or "%d flight(s) with drops" % len(dropped))
    if fixed:
        early = [f["flight"] for f in dropped if f["KSC out before the first explosion"] != "yes"]
        checks.check("KSP.log, at Debug: the KSC out of its sphere when each drop hits the VAB", bool(dropped)
                     and not early, fix=True, detail="not in %s" % ", ".join(early) if early else "all")
    checks.check("KSP.log: no warning of the Statics fix", log.get("warnings of the Statics fix") == "0",
                 detail=log.get("warnings of the Statics fix", "not read"))
    mine = log.get("errors and exceptions with this mod in their stack")
    checks.check("KSP.log: no error or exception with this mod in its stack", mine == "0", detail=mine or "not read")

    steps = {r["step"]: r for r in tables.get("The VAB, step by step", [[]])[0]}
    start = steps.get("its menu, at the start", {}).get("what it reads")
    checks.check("the VAB undamaged at the start: damage 0 %", part(start, "damage") == 0, detail=start or "not read")
    off = ["%s (%s)" % (s, steps.get(s, {}).get("the VAB", "not read")) for s, state in VAB
           if steps.get(s, {}).get("the VAB") != state]
    checks.check("the VAB in flight: %s" % ", ".join("%s %s" % (state, s) for s, state in VAB), not off,
                 detail=", ".join(off) or "all")
    down = steps.get("its menu, back at the space centre", {}).get("what it reads")
    checks.check("its menu, back at the space centre: damage 100 %, repairs to pay", part(down, "damage") == 100
                 and (part(down, "repairs") or 0) > 0, detail=down or "not read")
    up = [steps.get(s, {}).get("what it reads") for s in ("repaired from its menu", "its menu, once repaired")]
    checks.check("repaired from its menu: damage 0 %", all(part(u, "damage") == 0 for u in up),
                 detail="; ".join(u or "not read" for u in up))

    lines = tables.get("The arrivals (mm)", [[]])[0]
    checks.check("five arrivals: %s" % ", ".join("%s on the %s" % a for a in ARRIVALS),
                 [(r["arrival"], r["on"]) for r in lines] == ARRIVALS,
                 detail=", ".join(r["arrival"] for r in lines) or "none")
    readings = tables.get("Readings", [[]])[0]
    off = ["%s (%s mm, %s)" % (r["section"], r["*Difference* (mm)"], r["situation"]) for r in readings
           if (ksptest.number(r["*Difference* (mm)"]) or 0) < DECK_MM or r["situation"] not in ("LANDED", "PRELAUNCH")]
    checks.check("every arrival on the launchpad or the runway, the craft landed: Difference above %g mm" % DECK_MM,
                 readings and not off, detail=", ".join(off) or "all")
    restless = [r["section"] for r in readings if r["rest (s)"] == "not at rest"]
    checks.check("the craft at rest at every arrival", not restless,
                 detail="not at rest at %s" % ", ".join(restless) if restless else "all")

    over = {r["on"]: r for r in tables.get("Over the arrivals", [[]])[0]}
    where = {r["what"]: r["value"] for r in (tables.get("Over the arrivals", [[], []]) + [[]])[1]}
    step = first(where.get("float step there"))
    if not fixed:
        moved = first(over.get("launchpad", {}).get("spread"))
        checks.check("the launchpad moves over its arrivals: by more than %g float step" % STOCK_STEPS,
                     moved is not None and step is not None and moved > STOCK_STEPS * step,
                     detail="%s mm (step %s mm)" % (moved, step))
    for facility in ("launchpad", "runway"):
        moved = first(over.get(facility, {}).get("spread"))
        if fixed:
            checks.check("the %s where it was at every arrival: within %g mm" % (facility, FIX_MM),
                         moved is not None and moved <= FIX_MM, fix=True, detail="%s mm" % moved)
    checks.exit()


if __name__ == "__main__":
    main()
