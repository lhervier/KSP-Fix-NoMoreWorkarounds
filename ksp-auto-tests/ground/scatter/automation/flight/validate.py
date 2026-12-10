"""Validates the results of "Checking the scatter: in flight", from the Markdown of extract.py alone.

    python extract.py ../../checking/flight/flight-fix.txt ../../checking/flight/flight-fix.log.gz > out.md
    python validate.py out.md --install fix

--install names the install the run was played in, and so the claims checked:

    stock   without this mod: as the pod flies on, the object followed moves against the ground under it
    fix     with this mod as installed: it stays where it is against the ground

One PASS or FAIL per claim, exit code 0 when every claim passes. The claims marked (fix) are what this mod promises:
the results of a run without it, checked with --install fix, fail on those only; any other failing means the
protocol is broken. Python 3 alone.
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from scatter import ksptest  # noqa: E402

RECORDS = 5
# Each object is recorded three times: when pinned, 1 s and 4 s later (scatter.FOLLOW).
FOLLOW = 3
# Without this mod, a rock of the Mun followed for 4 s, 2.6 to 3.6 km from the pod, moved against the ground by 7 mm
# (2026-12-10). At least one record of five over a millimetre.
STOCK_MM = 1.0
# With this mod, within 0.09 mm (the same day). The object is kilometres from the origin of the world, where single
# precision steps by a quarter of a millimetre: half a millimetre leaves room.
FIX_MM = 0.5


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
    checks.check("KSP.log: Scatter fix installed %s time(s)" % wanted, log.get("Scatter installed") == wanted,
                 fix=fixed, detail=log.get("Scatter installed", "not read"))
    checks.check("KSP.log: no warning or error of the Scatter fix", log.get("Scatter warnings and errors") == "0",
                 detail=log.get("Scatter warnings and errors", "not read"))

    lines = {r["record"]: r["lines recorded"] for r in tables.get("Records", [[]])[0]}
    checks.check("%d records, each with %d lines" % (RECORDS, FOLLOW),
                 len(lines) == RECORDS and all(v == str(FOLLOW) for v in lines.values()),
                 detail=", ".join("%s: %s" % i for i in lines.items()) or "none")
    rows = tables.get("The object followed, along the flight", [[]])[0]
    named = [r["the nearest object, pinned"] for r in rows]
    checks.check("the same object at the %d lines of each record" % FOLLOW,
                 bool(named) and all(n.count("`") == 2 for n in named), detail="; ".join(named) or "none")
    ranges = [ksptest.number(r["range (mm)"].strip("*")) for r in rows]
    known = [v for v in ranges if v is not None]
    if not fixed:
        checks.check("as the pod flies on, the object moves against the ground: at one record at least, by more "
                     "than %g mm" % STOCK_MM, bool(known) and max(known) > STOCK_MM,
                     detail="%s mm at most" % max(known or [None]))
    else:
        checks.check("as the pod flies on, the object stays where it is against the ground, within %g mm" % FIX_MM,
                     bool(known) and len(known) == len(ranges) and max(known) <= FIX_MM, fix=True,
                     detail="%s mm at most" % max(known or [None]))
    checks.exit()


if __name__ == "__main__":
    main()
