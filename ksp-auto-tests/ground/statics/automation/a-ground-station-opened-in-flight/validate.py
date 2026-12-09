"""Validates the results of "Kerbal Konstructs: a ground station opened in flight" from the Markdown of extract.py
alone.

    python extract.py ../../non-regression/kerbal-konstructs/a-ground-station-opened-in-flight/kk-career-fix.txt ../../non-regression/kerbal-konstructs/a-ground-station-opened-in-flight/kk-career-fix.log.gz > out.md
    python validate.py out.md --install kk-career-fix

--install names the install the run was played in, and so the claims checked:

    kk-career-stock  Kerbal Konstructs, without this mod: the protocol played as it says, the pod linked by CommNet,
                     its first hop to the KSC before the station is opened; Kerbal Konstructs adding the station once,
                     as Open is clicked; the first hop then to the station, the distance at which the pod sees it; no
                     error or exception from then until the run quits KSP; no static taken out of its sphere
    kk-career-fix    the same, with this mod as installed, its Statics fix at logLevel = Debug (setup.py): the static
                     of the station out of its sphere as Kerbal Konstructs adds it, put back under it then taken out
                     again within a second after (the Start of its ground station, lent its sphere); the KSC taken out
                     once and never put back before the run quits KSP: never lent its sphere for the Start of a ground
                     station, on the way from the space centre into flight

One PASS or FAIL per claim, exit code 0 when every claim passes. The claims marked (fix) are what this mod promises:
the results of a run without it, checked with --install kk-career-fix, fail on those only; any other failing means the
protocol is broken. Python 3 alone.
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import statics  # noqa: E402
from statics import ksptest  # noqa: E402

# The KSC as CommNet names its ground station (the first hop of a craft on the launchpad), and how far the pod of the
# save stands from it: 447.4 m in every run of 2026-12-09, with this mod and without it.
KSC_NODE = "Kerbin: KSC"
KSC_HOP_M = (400.0, 500.0)
# Kerbal Konstructs names the ground station it adds after the object of the static, the group's name first
# (PadGroundStation_KSC_WaterTower_0).
STATION_NODE = statics.GROUND_STATION_STATIC
# The first hop once the station is open against the distance from the pod to the station that locate_static reads:
# CommNet links the pod's part to the tower's object, a few centimetres from the points locate_static measures between
# (-0.00 to -0.02 m in the runs of 2026-12-09).
HOP_M = 1.0


def number(cell):
    """The number a cell starts with: "31.2 m" → 31.2; None when it holds none."""
    return ksptest.number((cell or "").split(" ")[0])


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("markdown", help="what extract.py wrote")
    parser.add_argument("--install", required=True, choices=sorted(statics.SAVES[statics.GROUND_STATION_OPENED]))
    options = parser.parse_args()
    with open(options.markdown, encoding="utf-8") as f:
        tables = ksptest.read_tables(f.read())
    checks = ksptest.Checks()
    fixed = options.install == "kk-career-fix"

    protocol = {r["what"]: r["value"] for r in tables.get("The protocol", [[]])[0]}
    opened = {r["what"]: r["value"] for r in tables.get("The station opened", [[]])[0]}
    hops = {r["reading"]: r for r in tables.get("The first hop", [[]])[0]}
    log = {r["line"]: r["count"] for r in tables.get("KSP.log", [[]])[0]}

    loaded = protocol.get("the pod loaded", "not read")
    checks.check("the save loaded: the pod PRELAUNCH on Kerbin", loaded == "PRELAUNCH on Kerbin", detail=loaded)
    wanted = ", ".join(statics.STATION_SECTIONS)
    checks.check("every step played: %s" % wanted, protocol.get("steps") == wanted, detail=protocol.get("steps"))
    checks.check("the pod linked by CommNet before and after", protocol.get(
        "the pod linked by CommNet, before and after") == "True, True",
        detail=protocol.get("the pod linked by CommNet, before and after", "not read"))
    over = protocol.get("the station located on screen, the mouse over", "nothing")
    checks.check("the station found on screen, the mouse over it clear of the interface", over != "nothing"
                 and (number(protocol.get("its rays clear of the interface")) or 0) > 0, detail=over)
    first = hops.get(statics.STATION_SECTIONS[0]) or {}
    length = number(first.get("its length"))
    checks.check("before the station is opened, the first hop to %s, %g to %g m" % ((KSC_NODE,) + KSC_HOP_M),
                 first.get("the first hop goes to") == KSC_NODE and length is not None
                 and KSC_HOP_M[0] <= length <= KSC_HOP_M[1],
                 detail="%s, %s" % (first.get("the first hop goes to", "not read"), first.get("its length", "not read")))
    added = opened.get("Kerbal Konstructs adds it to CommNet", "never")
    checks.check("KSP.log: Kerbal Konstructs adds the station to CommNet once, between the clicks on Open",
                 log.get("Kerbal Konstructs adds a ground station") == "1"
                 and added == "between the clicks, as %s" % statics.GROUND_STATION_STATIC, detail=added)
    last = hops.get(statics.STATION_SECTIONS[3]) or {}
    gap = number(protocol.get("the first hop minus the station from the pod"))
    checks.check("once the station is open, the first hop to it, its length the distance to it within %g m" % HOP_M,
                 (last.get("the first hop goes to") or "").startswith(STATION_NODE + "_") and gap is not None
                 and abs(gap) <= HOP_M,
                 detail="%s, %s, %s" % (last.get("the first hop goes to", "not read"), last.get("its length", "not read"),
                                        protocol.get("the first hop minus the station from the pod", "not read")))
    for kind in ("errors", "exceptions"):
        key = "%s, from the station added until the run quits KSP" % kind
        checks.check("KSP.log: no %s from the station added until the run quits KSP" % kind[:-1], log.get(key) == "0",
                     detail=log.get(key, "not read"))
    installed = "1" if fixed else "0"
    checks.check("KSP.log: Statics fix installed %s time(s)" % installed, log.get("Statics installed") == installed,
                 fix=fixed, detail=log.get("Statics installed", "not read"))
    if fixed:
        state = opened.get("its static, as it is added", "not read")
        checks.check("KSP.log, at Debug: the static of the station out of its sphere as Kerbal Konstructs adds it",
                     state == "out of its sphere", fix=True, detail=state)
        lend = opened.get("its static, within a second after", "no line")
        checks.check("KSP.log, at Debug: within a second, the static of the station put back under its sphere, then "
                     "taken out again: the Start of its ground station lent the sphere",
                     lend.startswith("back under its sphere") and ", then out of it" in lend
                     and lend.count(", then ") == 1, fix=True, detail=lend)
        ksc = opened.get("the KSC, before the run quits KSP", "not read")
        checks.check("KSP.log, at Debug: the KSC taken out once and never put back before the run quits KSP: never "
                     "lent its sphere for the Start of a ground station", ksc == "out of its sphere", fix=True,
                     detail=ksc)
    else:
        taken = log.get("statics of Kerbin taken out of their sphere (Debug)")
        checks.check("KSP.log: no line of the Statics fix taking a static out of its sphere", taken == "0",
                     detail=taken or "not read")
    checks.check("KSP.log: no warning of the Statics fix", log.get("warnings of the Statics fix") == "0",
                 detail=log.get("warnings of the Statics fix", "not read"))
    mine = log.get("errors and exceptions with this mod in their stack")
    checks.check("KSP.log: no error or exception with this mod in its stack", mine == "0", detail=mine or "not read")
    checks.exit()


if __name__ == "__main__":
    main()
