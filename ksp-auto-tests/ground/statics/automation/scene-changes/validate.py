"""Validates the results of "Scene changes" from the Markdown of extract.py alone.

    python extract.py ../../non-regression/stock/scene-changes/career-fix.txt ../../non-regression/stock/scene-changes/career-fix.log.gz > out.md
    python validate.py out.md --install career-fix

--install names the install the run was played in, and so the claims checked:

    career-stock      on Kerbin, without this mod: the protocol played as it says, every building of the space centre
                      opened and closed, the craft on the launchpad at eleven arrivals, within a kilometre of where the
                      KSC of the home body places it, the rover on the runway, and the launchpad moving from one
                      arrival to the next
    career-fix        on Kerbin, with this mod as installed, its Statics fix at logLevel = Debug (setup.py): the same,
                      the KSC out of its sphere in every flight and back under it as each flight ends, or as the rover
                      reaches the Mun, the KSC alone taken out, and the launchpad where it was at every arrival
    rss-career-stock  the same as career-stock, on Earth in Real Solar System, the launchpad at Cape Canaveral, where
                      Kopernicus moves the KSC for it
    rss-career-fix    the same as career-fix, on Earth, the KSC and the tracking station of Cape Canaveral taken out

One PASS or FAIL per claim, exit code 0 when every claim passes. The claims marked (fix) are what this mod promises:
the results of a run without it, checked with --install career-fix (or rss-career-fix), fail on those only; any other
failing means the protocol is broken. Python 3 alone.
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import statics  # noqa: E402
from statics import ksptest  # noqa: E402

ARRIVALS = [("launched from the space centre", "launchpad"), ("reverted to launch (1)", "launchpad"),
            ("reverted to launch (2)", "launchpad"), ("quickloaded (1)", "launchpad"), ("quickloaded (2)", "launchpad"),
            ("flown from the tracking station", "launchpad"), ("launched from the VAB", "launchpad"),
            ("launched after a revert to the VAB", "launchpad"), ("launched after a recovery", "launchpad"),
            ("loaded after the main menu", "launchpad"), ("the rover launched from the SPH", "runway"),
            ("switched back from the other body", "launchpad")]
ROVER = "the rover launched from the SPH"
# The buildings that open a screen over the space centre: each closed by close_screen as that screen, not as a dialog
# saying it is closed in that mode, as in a sandbox.
SCREENS = ["AstronautComplex", "RnD", "MissionControl", "Administration"]
HOME = {"career-stock": "Kerbin", "career-fix": "Kerbin", "rss-career-stock": "Earth", "rss-career-fix": "Earth"}
# The statics of the home body within reach of a craft on the launchpad, which this mod takes out of their sphere: on
# Kerbin, the KSC alone, the Island Airfield 33 km away staying under its sphere; on Earth, the KSC and the tracking
# station of Cape Canaveral (the runs before the scripts, 2026-10-12).
REACHED = {"Kerbin": {"KSC"}, "Earth": {"KSC", "CanaveralTrackingStation"}}
# The launchpad and the runway stand metres above the height KSP computes for the ground under them: an arrival whose
# Difference reads less than a metre was not read on them.
DECK_MM = 1000.0
# With this mod, the launchpad stands where it was at every arrival: within 0.5 mm, as the other pages of the statics
# ask (0.105 mm on Kerbin and 0.135 mm on Earth over eleven arrivals in the runs before the scripts, 2026-10-12).
FIX_MM = 0.5
# Without this mod, KSP places the KSC again at every arrival, rounded each time in a different way: the launchpad
# moved over its eleven arrivals by 120.5 mm on Kerbin (the float step there 62.5 mm) and 599.1 mm on Earth (500 mm)
# in the runs before the scripts (2026-10-12): by more than a tenth of a step.
STOCK_STEPS = 0.1
# Where the KSC of each home body places its launchpad: the first spawn point of LaunchPad, (latitude, longitude), as
# list_launch_sites of KSP-Util-MCPServer reads it (KSP 1.12.5, 2026-12-09) and as KSP gives it to the point "Launch Pad"
# of Waypoint Manager (SiteNode.SetupWaypoint). On Kerbin, stock. On Earth, Real Solar System 20.2.0.0 on Kopernicus
# 257: 448 m east of the SpaceCenter node of its Earth.cfg (28.608389, -80.604333), where Kopernicus puts the KSC's
# PQSCity (Components/KSC.cs, Start).
KSC_LAUNCHPAD = {"Kerbin": (-0.097207789347344531, -74.557681229243173),
                 "Earth": (28.608386174772491, -80.59974604543514)}
# A craft on the launchpad lies within a few metres of that point; the launchpad of another KSC lies thousands of
# kilometres away.
KSC_WITHIN_M = 1000.0


def first(cell):
    """The number a cell starts with: "0.111 mm" → 0.111; None when it holds none."""
    return ksptest.number((cell or "").split(" ")[0])


def validate(tables, install, checks):
    """Checks the claims of this page on tables, the Markdown of extract.py read by ksptest.read_tables, for a run
    played on install (one of --install), into checks. The page of BurstPQS checks the same claims on its runs
    (statics.page_validation)."""
    fixed = not install.endswith("stock")
    home = HOME[install]

    log = {row["line"]: row["count"] for row in tables.get("KSP.log", [[]])[0]}
    wanted = "1" if fixed else "0"
    checks.check("KSP.log: Statics fix installed %s time(s)" % wanted, log.get("Statics installed") == wanted,
                 fix=fixed, detail=log.get("Statics installed", "not read"))
    placed = "home body: statics placed in double precision, first one 'KSC'"
    checks.check("KSP.log: the KSC taken out of its sphere first on the home body, %s time(s)" % wanted,
                 log.get(placed) == wanted, fix=fixed, detail=log.get(placed, "not read"))
    entered = log.get("flights the run entered (launches, reverts, loads, the tracking station, the switch)")
    seen = log.get("flights in KSP.log")
    checks.check("KSP.log: a flight for each arrival of the run, %d" % len(ARRIVALS),
                 entered == seen == str(len(ARRIVALS)),
                 detail="%s entered, %s in KSP.log" % (entered or "not read", seen or "not read"))
    flights = tables.get("The KSC, flight by flight", [[]])[0]
    if fixed:
        # Out once in every flight; back once as each flight ends, but the last, which ends as the run quits KSP; the
        # flight of the rover ends with the KSC already back, put there once the rover reached the other body.
        wrong = []
        for i, f in enumerate(flights):
            back = "0" if i == len(flights) - 1 else "1"
            away = "1" if f["flight"] == ROVER else "0"
            if (f["KSC out of its sphere (Debug)"], f["KSC back under its sphere (Debug)"],
                    f["KSC back, a craft at another body"]) != ("1", back, away):
                wrong.append("%s (out %s, back %s, of which a craft at another body %s)" % (
                    f["flight"], f["KSC out of its sphere (Debug)"], f["KSC back under its sphere (Debug)"],
                    f["KSC back, a craft at another body"]))
        checks.check("KSP.log, at Debug: in every flight, the KSC taken out of its sphere once, and put back under it "
                     "once before the scene changes, but as KSP quits", bool(flights) and not wrong, fix=True,
                     detail=", ".join(wrong) or "all")
        rover = next((f for f in flights if f["flight"] == ROVER), {})
        checks.check("KSP.log, at Debug: the KSC back under its sphere once the rover reached the other body, before "
                     "the switch", rover.get("KSC back, a craft at another body") == "1", fix=True,
                     detail=rover.get("KSC back, a craft at another body", "no flight of the rover"))
        names = set()
        for f in flights:
            for part in f["statics out of their sphere (Debug)"].split(", "):
                if part != "none":
                    names.add(part.rsplit(" ", 1)[0])
        checks.check("KSP.log, at Debug: the statics taken out of their sphere, %s alone" % " and ".join(
            sorted(REACHED[home])), names == REACHED[home], fix=True, detail=", ".join(sorted(names)) or "none")
    else:
        lines = [f["flight"] for f in flights if f["KSC out of its sphere (Debug)"] != "0"
                 or f["KSC back under its sphere (Debug)"] != "0"]
        checks.check("KSP.log: no line of the Statics fix taking the KSC out of its sphere or putting it back",
                     bool(flights) and not lines, detail=", ".join(lines) or "none")
    checks.check("KSP.log: no warning of the Statics fix", log.get("warnings of the Statics fix") == "0",
                 detail=log.get("warnings of the Statics fix", "not read"))
    mine = log.get("errors and exceptions with this mod in their stack")
    checks.check("KSP.log: no error or exception with this mod in its stack", mine == "0", detail=mine or "not read")

    buildings = {r["building"]: r["closed after it"] for r in tables.get("The buildings of the space centre", [[]])[0]}
    shut = ["%s (%s)" % (b, buildings.get(b, "not opened")) for b in SCREENS
            if b not in buildings.get(b, "").split(", ")]
    checks.check("the space centre: %s each opened and closed as its screen" % ", ".join(SCREENS),
                 bool(buildings) and not shut, detail=", ".join(shut) or "all")
    checks.check("the space centre: the tracking station entered", "TrackingStation" in buildings,
                 detail=buildings.get("TrackingStation", "not opened"))
    report = buildings.get("the recovery report", "not read")
    checks.check("the recovery report: recovered at 100 %, on the launchpad", report.endswith("100.0%"),
                 detail=report)

    lines = tables.get("The arrivals (mm)", [[]])[0]
    checks.check("%d arrivals: eleven on the launchpad, one on the runway, in the order of the protocol" % len(ARRIVALS),
                 [(r["arrival"], r["on"]) for r in lines] == ARRIVALS, detail="%d read" % len(lines))
    readings = tables.get("Readings", [[]])[0]
    off = ["%s (%s mm, %s, %s)" % (r["section"], r["*Difference* (mm)"], r["situation"], r["body"]) for r in readings
           if (ksptest.number(r["*Difference* (mm)"]) or 0) < DECK_MM or r["situation"] not in ("LANDED", "PRELAUNCH")
           or r["body"] != home]
    checks.check("every arrival on the launchpad or the runway of %s, the craft landed: Difference above %g mm"
                 % (home, DECK_MM), bool(readings) and not off, detail=", ".join(off) or "all")
    pad = dict(zip(("latitude", "longitude"), KSC_LAUNCHPAD[home]))
    at, far = [], []
    for r in readings:
        if r["section"] not in [a for a, on in ARRIVALS if on == "launchpad"]:
            continue
        where = {k: ksptest.number(r.get(k)) for k in ("latitude", "longitude")}
        d = None if None in where.values() else statics.metres_between(where, pad, statics.HOME_RADIUS_M[home])
        at.append(d)
        if d is None or d > KSC_WITHIN_M:
            far.append("%s (%s)" % (r["section"], "not read" if d is None else "%.0f m" % d))
    checks.check("every arrival on the launchpad within %g km of the KSC of the home body" % (KSC_WITHIN_M / 1000),
                 len(at) == len([a for a in ARRIVALS if a[1] == "launchpad"]) and not far,
                 detail=", ".join(far) or "%d, at %.1f m at most" % (len(at), max(at)))
    restless = [r["section"] for r in readings if r["rest (s)"] == "not at rest"]
    checks.check("the craft at rest at every arrival", not restless,
                 detail="not at rest at %s" % ", ".join(restless) if restless else "all")

    over = {r["on"]: r for r in tables.get("Over the arrivals", [[]])[0]}
    pad = first(over.get("launchpad", {}).get("spread"))
    where = {r["what"]: r["value"] for r in (tables.get("Over the arrivals", [[], []]) + [[]])[1]}
    step = first(where.get("float step there"))
    if fixed:
        checks.check("the launchpad where it was at every arrival: within %g mm" % FIX_MM,
                     pad is not None and pad <= FIX_MM, fix=True, detail="%s mm" % pad)
    else:
        checks.check("the launchpad moves over its arrivals: by more than %g float step" % STOCK_STEPS,
                     None not in (pad, step) and pad > STOCK_STEPS * step,
                     detail="%s mm (step %s mm)" % (pad, step))


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("markdown", help="what extract.py wrote")
    parser.add_argument("--install", required=True, choices=sorted(HOME))
    options = parser.parse_args()
    with open(options.markdown, encoding="utf-8") as f:
        tables = ksptest.read_tables(f.read())
    checks = ksptest.Checks()
    validate(tables, options.install, checks)
    checks.exit()


if __name__ == "__main__":
    main()
