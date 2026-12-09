"""Validates the results of "A static turning with its body" from the Markdown of extract.py alone.

    python extract.py ../../non-regression/stock/a-static-turning-with-its-body/fix.txt ../../non-regression/stock/a-static-turning-with-its-body/fix.log.gz > out.md
    python validate.py out.md --install fix

--install names the install the run was played in, and so the claims checked:

    stock      the stock system, without this mod: the protocol played as it says, every body read, and on each KSP
               turning the world with the body at every altitude read below 30.25 km
    fix        the same, with this mod as installed, its Statics fix at logLevel = Debug (setup.py): this mod having
               taken the KSC out of its sphere on the runway, no static out of its sphere at any reading while KSP turns
               its body (the frame Inertial, or another body kept still), and none taken out while it turns it
    rss-stock  the same as stock, in Real Solar System
    rss-fix    the same as fix, in Real Solar System
    opm-stock  the same as stock, with Outer Planets Mod
    opm-fix    the same as fix, with Outer Planets Mod

One PASS or FAIL per claim, exit code 0 when every claim passes. The claims marked (fix) are what this mod promises:
the results of a run without it, checked with --install fix (or rss-fix, opm-fix), fail on those only; any other
failing means the protocol is broken. The altitude where KSP turns each body, some 100 km, is shown, not judged: only
that it is out of reach of a static this mod takes out. Python 3 alone.
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import statics  # noqa: E402
from statics import ksptest  # noqa: E402

# This mod takes a static out of its sphere within 27.5 km of the craft and puts it back past 30.25 km (StaticsFix,
# ReachRange and PutBackRangeFactor): were KSP to turn a body with a craft lower than that, a static this mod took out
# could be out while the body turns. Every altitude read Inertial has to be above it.
PUT_BACK_KM = statics.PUT_BACK_M / 1000.0
# The statics a craft on the runway of the home body brings within reach, which this mod takes out of their sphere:
# the KSC on Kerbin; on Earth, the KSC and the tracking station of Cape Canaveral (the page of scene changes).
HOME_STATICS = {"stock": {"Kerbin 'KSC'"}, "opm": {"Kerbin 'KSC'"},
                "rss": {"Earth 'KSC'", "Earth 'CanaveralTrackingStation'"}}


def first(cell):
    """The number a cell starts with: "99.92 km" → 99.92; None when it holds none."""
    return ksptest.number((cell or "").split(" ")[0])


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("markdown", help="what extract.py wrote")
    parser.add_argument("--install", required=True, choices=sorted(statics.SAVES[statics.TURNING]))
    options = parser.parse_args()
    with open(options.markdown, encoding="utf-8") as f:
        tables = ksptest.read_tables(f.read())
    checks = ksptest.Checks()
    fixed = not options.install.endswith("stock")
    system = statics.system_of(options.install)
    bodies = statics.TURNING_BODIES[system]

    protocol = {r["what"]: r["value"] for r in tables.get("The protocol", [[]])[0]}
    checks.check("the rover launched onto the runway, landed", protocol.get("the rover launched", "").split(",")[-1]
                 .strip().startswith(("LANDED on", "PRELAUNCH on")), detail=protocol.get("the rover launched", "not read"))
    checks.check("every body of %s read, in order: %s" % (statics.TURNING_SYSTEMS[system], ", ".join(bodies)),
                 protocol.get("bodies read") == ", ".join(bodies), detail=protocol.get("bodies read", "not read"))
    lost = protocol.get("readings lost (the rover not on its orbit, or the frame not read)")
    checks.check("every reading made around its body, the frame read", lost == "0", detail=lost or "not read")

    title = "The altitude where KSP turns the body: %s" % statics.TURNING_SYSTEMS[system]
    rows = {r["body"]: r for r in tables.get(title, [[]])[0]}
    for body in bodies:
        row = rows.get(body)
        low = first((row or {}).get("lowest read *Inertial*"))
        high = first((row or {}).get("highest read *Rotating*"))
        if row is None:
            checks.check("%s: KSP never turns the body below %g km" % (body, PUT_BACK_KM), False, detail="not read")
            continue
        checks.check("%s: KSP never turns the body below %g km" % (body, PUT_BACK_KM),
                     low is None or low > PUT_BACK_KM, detail=row["KSP turns the body from"])
        if low is not None and high is not None:
            checks.check("%s: the search brought the altitude within 0.5 km" % body, low - high <= 0.5 + 1e-9,
                         detail=row["KSP turns the body from"])

    log = {row["line"]: row["count"] for row in tables.get("KSP.log", [[]])[0]}
    wanted = "1" if fixed else "0"
    checks.check("KSP.log: Statics fix installed %s time(s)" % wanted, log.get("Statics installed") == wanted,
                 fix=fixed, detail=log.get("Statics installed", "not read"))
    orbits = log.get("Set Orbit in KSP.log (setting new dominant body, the flight beginning left out)")
    checks.check("KSP.log: a Set Orbit for each reading, %s" % protocol.get("readings", "not read"),
                 orbits is not None and orbits == protocol.get("readings"), detail=orbits or "not read")
    disagree = log.get("readings whose frame KSP.log does not give as KSP Diag - Floating Origin read it")
    checks.check("KSP.log: at every reading, the frame KSP Diag - Floating Origin read", disagree == "0",
                 detail=disagree or "not read")
    where = {r["what"]: r["statics"] for r in tables.get("The statics of this mod", [[]])[0]}
    taken = where.get("taken out over the run", "not read")
    if fixed:
        home = statics.TURNING_BODIES[system][0]
        expected = HOME_STATICS[system]
        start = set(where.get("taken out as the flight begins, the rover on the runway", "none").split(", "))
        checks.check("KSP.log, at Debug: the statics of %s within reach of the runway taken out of their sphere as "
                     "the flight begins: %s" % (home, ", ".join(sorted(expected))), expected <= start, fix=True,
                     detail=", ".join(sorted(start)))
        turning = log.get("readings with a static out of its sphere while KSP turns its body")
        checks.check("KSP.log, at Debug: at every reading, no static out of its sphere while KSP turns its body "
                     "(the frame Inertial, or another body kept still), with statics taken out before",
                     taken != "none" and turning == "0", fix=True,
                     detail=where.get("out at a reading while KSP turns their body", "not read"))
        inside = log.get("statics taken out while KSP turns their body")
        checks.check("KSP.log, at Debug: no static taken out of its sphere while KSP turns its body",
                     taken != "none" and inside == "0", fix=True,
                     detail=where.get("taken out while KSP turns their body", "not read"))
    else:
        checks.check("KSP.log: no line of the Statics fix taking a static out of its sphere", taken == "none",
                     detail=taken)
    checks.check("KSP.log: no warning of the Statics fix", log.get("warnings of the Statics fix") == "0",
                 detail=log.get("warnings of the Statics fix", "not read"))
    mine = log.get("errors and exceptions with this mod in their stack")
    checks.check("KSP.log: no error or exception with this mod in its stack", mine == "0", detail=mine or "not read")
    checks.exit()


if __name__ == "__main__":
    main()
