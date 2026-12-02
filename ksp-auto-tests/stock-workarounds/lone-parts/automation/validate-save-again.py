"""Validates the results of "Making the save: saved again with this mod", from the Markdown of
extract-save-again.py alone.

    python extract-save-again.py ../checking/loading/save-again.txt ../checking/loading/save-again.log.gz > out.md
    python validate-save-again.py out.md

One PASS or FAIL per claim, exit code 0 when every claim passes. The claims marked (fix) are what this mod promises:
played without it, only those fail; any other failing means the protocol is broken. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
import ksptest  # noqa: E402
import loneparts  # noqa: E402

# Stock throws a wheel lying alone by metres at every load on the Mun (0.9 to 5.6 m on this mod's ground with the
# extra mass, "Checking parts lying alone: loading the same save"). A wheel that only follows the ground, a few
# centimetres higher or lower than stock's, stays far below this.
WHEEL_THROWN_MM = 500
REST_MAX_S = 150


def main():
    with open(sys.argv[1], encoding="utf-8") as f:
        tables = ksptest.read_tables(f.read())
    checks = ksptest.Checks()

    log = {row["line"]: row["count"] for row in tables.get("KSP.log", [[]])[0]}
    checks.check("Lone Part Mass is installed", log.get("installed") == "1", fix=True,
                 detail="%s line(s) in KSP.log" % log.get("installed"))

    rows = {row[""]: row for row in tables.get("Saved again with this mod", [[]])[0]}
    highest = rows.get("Highest (mm)", {})
    checks.check("the six parts are read", all(p in highest for p in loneparts.PARTS),
                 detail=", ".join(p for p in highest if p))
    # No claim on "at rest": with this mod, a TR-2L alone rests on its bracket, its tyre off the ground (the
    # SuspensionColliders node); the table shows it.
    for wheel in ("wheel 1", "wheel 2"):
        rise = ksptest.number(highest.get(wheel))
        checks.check("%s is not thrown at the load" % wheel, rise is not None and rise < WHEEL_THROWN_MM, fix=True,
                     detail="Highest %s mm" % highest.get(wheel))

    rest = tables.get("Rest", [[]])[0]
    seconds = ksptest.number(rest[0]["seconds"]) if rest else None
    checks.check("every part comes to rest", seconds is not None and seconds <= REST_MAX_S,
                 detail="%s s" % seconds)

    loneparts.check_save(checks, tables)
    checks.exit()


if __name__ == "__main__":
    main()
