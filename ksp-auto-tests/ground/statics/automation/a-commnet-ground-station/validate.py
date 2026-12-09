"""Validates the results of "Real Solar System: a CommNet ground station" from the Markdown of extract.py alone.

    python extract.py ../../non-regression/real-solar-system/a-commnet-ground-station/rss-fix.txt ../../non-regression/real-solar-system/a-commnet-ground-station/rss-fix.log.gz > out.md
    python validate.py out.md --install rss-fix

--install names the install the run was played in, and so the claims checked:

    rss-stock  Real Solar System, without this mod: the protocol played as it says, the rover at rest and linked by
               CommNet at every reading, its first hop the distance to the station at every reading, going down by the
               distance driven and holding still while the rover stands; no static taken out of its sphere. A drive
               stopped by the ground throwing the rover, as the floating origin moves, is shown, not judged, and so is the
               stop it reaches after (thrown, it may come down upside down and stall short of it)
    rss-fix    the same, with this mod as installed, its Statics fix at logLevel = Debug (setup.py): no drive stopped
               by the ground throwing the rover; the station under its sphere at the readings
               beyond 27.5 km and out of it at those within, taken out once and put back once, as the flight is left;
               no other static of Earth taken out

One PASS or FAIL per claim, exit code 0 when every claim passes. The claims marked (fix) are what this mod promises:
the results of a run without it, checked with --install rss-fix, fail on those only; any other failing means the
protocol is broken. Python 3 alone.
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import statics  # noqa: E402
from statics import ksptest  # noqa: E402

# This mod takes a static out of its sphere within 27.5 km of the craft (StaticsFix.ReachRange): the readings farther
# from the station than that see it under its sphere, the others out of it.
REACH_M = statics.REACH_M
# drive_to stops within 2 m of its target (COMMNET_TOLERANCE_M), and a little short of it: every stop within 5 m of the
# distance the protocol names.
STOP_M = 5.0
# CommNet places the station from the latitude, longitude and altitude it read once (CommNetHome.CreateNode): the first
# hop is the distance to that place, and goes down by the distance driven. Over the readings, the first hop minus the
# distance to the station's place stayed within 0.02 m over the readings of each run of 2026-12-09, with this mod and
# without it; from one session to the next it lay anywhere between -0.6 and +0.9 m (where CommNet put the station
# when it created it, and the flat map of the extraction). Within 1 m it follows the rover alone.
HOP_SPREAD_M = 1.0
# Standing 30 s with its brakes on, the rover's first hop moved by 0.001 to 0.003 m in those runs.
STANDING_M = 0.1


def number(cell):
    """The number a cell starts with: "27,833.1 m" → 27833.1; None when it holds none."""
    return ksptest.number((cell or "").split(" ")[0])


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("markdown", help="what extract.py wrote")
    parser.add_argument("--install", required=True, choices=sorted(statics.SAVES[statics.COMMNET_STATION]))
    options = parser.parse_args()
    with open(options.markdown, encoding="utf-8") as f:
        tables = ksptest.read_tables(f.read())
    checks = ksptest.Checks()
    fixed = options.install == "rss-fix"

    protocol = {r["what"]: r["value"] for r in tables.get("The protocol", [[]])[0] + tables.get(
        "The ground under the rover", [[]])[0]}
    loaded = protocol.get("the rover loaded", "not read")
    checks.check("the save loaded: Diag3-Rover, LANDED on Earth", loaded == "Diag3-Rover, LANDED on Earth",
                 detail=loaded)
    wanted = ", ".join(statics.COMMNET_READINGS)
    checks.check("every reading made: %s" % wanted, protocol.get("readings") == wanted,
                 detail=protocol.get("readings", "not read"))
    checks.check("the readings in the order of the clock", protocol.get("readings in the order of the clock") == "yes",
                 detail=protocol.get("readings in the order of the clock", "not read"))
    checks.check("the rover at rest at every reading", protocol.get("readings not at rest") == "0",
                 detail=protocol.get("readings not at rest", "not read"))
    if fixed:
        # Without this mod, the ground may jump under the rover as the floating origin moves, and throw it: shown,
        # not judged. With it, the ground holds still (the Terrain fix).
        thrown = protocol.get("drives stopped, the rover thrown by the ground (ran away)", "not read")
        checks.check("no drive stopped by the ground throwing the rover", thrown == "none", fix=True, detail=thrown)
    checks.check("the rover linked by CommNet at every reading", protocol.get("readings not linked by CommNet") == "0",
                 detail=protocol.get("readings not linked by CommNet", "not read"))
    stops = [ksptest.number(c) for c in protocol.get("each stop from its distance to the station (m)", "").split(", ")]
    # A stop the rover reaches after the ground threw it is shown, not judged: thrown, it may come down upside down
    # and stall short of it (Lionel: without this mod, a result in itself). With this mod, the claim (fix) "no drive
    # stopped by the ground" leaves no such stop.
    thrown = set(protocol.get("stops reached after the ground threw the rover", "none").split(", "))
    judged = [d for d, name in zip(stops, statics.COMMNET_READINGS[1:]) if name not in thrown]
    checks.check("every stop within %g m of its distance to the station, but one reached after the ground threw the "
                 "rover" % STOP_M,
                 len(stops) == len(statics.COMMNET_LEGS_M) and None not in judged
                 and all(abs(d) <= STOP_M for d in judged),
                 detail=protocol.get("each stop from its distance to the station (m)", "not read"))
    left = protocol.get("the flight left", "not read")
    checks.check("the flight left for the space centre", left != "not read", detail=left)

    rows = {r["reading"]: r for r in tables.get("The first hop at each reading", [[]])[0]}
    start = number((rows.get(statics.COMMNET_READINGS[0]) or {}).get("the rover from the station"))
    checks.check("the save loaded beyond %g km of the station" % (REACH_M / 1000.0), start is not None and
                 start > REACH_M, detail=(rows.get(statics.COMMNET_READINGS[0]) or {}).get("the rover from the station",
                                                                                         "not read"))
    spread = protocol.get("the first hop minus the distance to the station, spread over the readings", "not read")
    checks.check("the first hop the distance to the station's place, within %g m, at every reading: it goes down by "
                 "the distance driven" % HOP_SPREAD_M, number(spread) is not None and number(spread) <= HOP_SPREAD_M,
                 detail=spread)
    standing = protocol.get("the first hop while the rover stands", "not read")
    checks.check("the first hop holding still, within %g m, while the rover stands" % STANDING_M,
                 number(standing) is not None and abs(number(standing)) <= STANDING_M, detail=standing)

    log = {row["line"]: row["count"] for row in tables.get("KSP.log", [[]])[0]}
    installed = "1" if fixed else "0"
    checks.check("KSP.log: Statics fix installed %s time(s)" % installed, log.get("Statics installed") == installed,
                 fix=fixed, detail=log.get("Statics installed", "not read"))
    if fixed:
        for name in statics.COMMNET_READINGS:
            row = rows.get(name) or {}
            far = number(row.get("the rover from the station"))
            expected = "under its sphere" if far is not None and far > REACH_M else "out of it"
            checks.check("KSP.log, at Debug: %s, %s, the station %s" % (name, row.get("the rover from the station",
                                                                                  "not read"), expected),
                         far is not None and row.get("the station") == expected, fix=True,
                         detail=row.get("the station", "not read"))
        checks.check("KSP.log, at Debug: the station taken out of its sphere once",
                     log.get("the station taken out of its sphere (Debug)") == "1", fix=True,
                     detail=log.get("the station taken out of its sphere (Debug)", "not read"))
        checks.check("KSP.log, at Debug: the station put back under its sphere once, as the flight is left",
                     log.get("the station put back under its sphere (Debug)") == "1"
                     and log.get("the station put back as the flight is left") == "1", fix=True,
                     detail="%s, %s as the flight is left" % (log.get("the station put back under its sphere (Debug)",
                                                                      "not read"),
                                                              log.get("the station put back as the flight is left",
                                                                      "not read")))
        checks.check("KSP.log, at Debug: no other static of Earth taken out of its sphere",
                     log.get("other statics of Earth taken out") == "none", fix=True,
                     detail=log.get("other statics of Earth taken out", "not read"))
    else:
        taken = log.get("statics of Earth taken out of their sphere (Debug)")
        checks.check("KSP.log: no line of the Statics fix taking a static out of its sphere", taken == "0",
                     detail=taken or "not read")
    checks.check("KSP.log: no warning of the Statics fix", log.get("warnings of the Statics fix") == "0",
                 detail=log.get("warnings of the Statics fix", "not read"))
    mine = log.get("errors and exceptions with this mod in their stack")
    checks.check("KSP.log: no error or exception with this mod in its stack", mine == "0", detail=mine or "not read")
    checks.exit()


if __name__ == "__main__":
    main()
