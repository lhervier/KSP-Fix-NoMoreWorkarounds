"""Validates the results of "Time warp", on the ground, from the Markdown of extract.py alone.

    python extract.py ../../non-regression/stock/time-warp/on-the-ground-fix.txt ../../non-regression/stock/time-warp/on-the-ground-fix.log.gz > out.md
    python validate.py out.md --install fix

--install names the install the run was played in, and so the claims checked:

    stock   without this mod: the protocol played as it says, and the deck under the rover where it was at every reading
    fix     with this mod as installed, its Statics fix at logLevel = Debug (setup.py): the same, this mod having taken
            the KSC out of its sphere once, and never put it back under it before the run quits KSP

One PASS or FAIL per claim, exit code 0 when every claim passes. The claims marked (fix) are what this mod promises:
the results of a run without it, checked with --install fix, fail on those only; any other failing means the protocol
is broken. The screenshots of the lights are not judged: their page describes them. Python 3 alone.
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from statics import ksptest  # noqa: E402

READINGS = ["launched", "after the warp", "at night", "at noon"]
# The deck of the runway stands metres above the height KSP computes for the ground under it: a reading whose
# Difference reads less than a metre was not taken on the deck.
DECK_MM = 1000.0
# The highest rate of time warp on rails with KSP's rates, and how long the protocol warps at it, in solar days.
HIGHEST_RATE, DAYS = 100000.0, 3.0
# The local times the protocol warps to, and how close Warp To brings them: it stops within a hundredth of a second
# of the time asked (TgtUT Error in KSP.log), a few millionths of a day.
NIGHT, NOON, LOCAL_TIME = 0.9, 0.5, 0.001
# On the ground, KSP does not move the floating origin, with or without this mod: the deck under the rover stays where
# it is. Before the scripts, it stood within 0.120 mm over the four readings without this mod and 0.111 mm with it
# (2026-10-12). Half a millimetre leaves room, and is far below what a KSC put back under its sphere would move by:
# the correction this mod makes as it takes it out, 3 to 46 mm in the logs of the statics on Kerbin.
DECK_SPREAD_MM = 0.5


def first(cell):
    """The number a cell starts with: "0.111 mm" → 0.111, "100,000×" → 100000; None when it holds none."""
    return ksptest.number((cell or "").split(" ")[0].strip("*×"))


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
    out = log.get("KSC out of its sphere (Debug)")
    back = log.get("KSC back under its sphere (Debug), in flight")
    checks.check("KSP.log, at Debug: the KSC taken out of its sphere %s time(s)" % wanted, out == wanted, fix=fixed,
                 detail=out or "not read")
    checks.check("KSP.log, at Debug: the KSC never put back under its sphere before the run quits KSP",
                 back == "0" and log.get("the run quits KSP") == "1", fix=fixed,
                 detail="%s time(s), the run quitting KSP %s time(s)" % (back or "not read",
                                                                       log.get("the run quits KSP", "not read")))
    checks.check("KSP.log: no warning of the Statics fix", log.get("warnings of the Statics fix") == "0",
                 detail=log.get("warnings of the Statics fix", "not read"))
    checks.check("KSP.log: two Warp To, each back to normal time",
                 log.get("Warping to UT") == "2" and log.get("Real-time resumed") == "2",
                 detail="%s and %s" % (log.get("Warping to UT", "not read"), log.get("Real-time resumed", "not read")))
    checks.check("KSP.log: no part explodes", log.get("Exploded") == "0", detail=log.get("Exploded", "not read"))
    # As KSP quits from the flight, stock writes errors of its own user interface torn down (the Knowledge Base): they
    # come after the run is over, and are not judged.
    errors = log.get("errors, before the run quits KSP")
    checks.check("KSP.log: no error before the run quits KSP", errors == "0", detail=errors or "not read")

    lines = tables.get("Readings", [[]])[0]
    checks.check("four readings: %s" % ", ".join(READINGS), [r["section"] for r in lines] == READINGS,
                 detail=", ".join(r["section"] for r in lines) or "none")
    off = ["%s (%s mm, %s)" % (r["section"], r["*Difference* (mm)"], r["situation"]) for r in lines
           if (ksptest.number(r["*Difference* (mm)"]) or 0) < DECK_MM or r["situation"] not in ("LANDED", "PRELAUNCH")]
    checks.check("every reading on the deck, the rover landed: Difference above %g mm" % DECK_MM, not off,
                 detail=", ".join(off) or "all")
    restless = [r["section"] for r in lines if r["rest (s)"] == "not at rest"]
    checks.check("the rover at rest at every reading", not restless,
                 detail="not at rest at %s" % ", ".join(restless) if restless else "all")

    warp = {r["what"]: r["value"] for r in tables.get("The time warp", [[]])[0]}
    rate, days = first(warp.get("the highest rate")), first(warp.get("at that rate"))
    checks.check("time warp at %s× for %g days" % (format(HIGHEST_RATE, ",.0f"), DAYS),
                 rate == HIGHEST_RATE and days is not None and days >= DAYS,
                 detail="%s, %s" % (warp.get("the highest rate", "not read"), warp.get("at that rate", "not read")))
    times = {w: ksptest.number((warp.get(w) or "").split(" ")[-1]) for w in ("*Warp To* the night", "*Warp To* noon")}
    wrong = ["%s (%s)" % (w, times.get(w)) for w, t in (("*Warp To* the night", NIGHT), ("*Warp To* noon", NOON))
             if times.get(w) is None or abs(times[w] - t) > LOCAL_TIME]
    checks.check("Warp To the night at local time %g and to noon at %g, within %g" % (NIGHT, NOON, LOCAL_TIME),
                 not wrong, detail=", ".join(wrong) or "both")
    shots = [r["screenshot"] for r in lines if r["screenshot"] not in ("—", "")]
    checks.check("the lights shot at night and at noon", shots == ["night", "noon"], detail=", ".join(shots) or "none")

    over = {r["what"]: r["value"] for r in tables.get("Over the readings", [[]])[0]}
    deck = first(over.get("*Difference*, spread"))
    checks.check("the deck where it was at every reading: within %g mm over the four" % DECK_SPREAD_MM,
                 deck is not None and deck <= DECK_SPREAD_MM, detail="%s mm" % deck)
    checks.exit()


if __name__ == "__main__":
    main()
