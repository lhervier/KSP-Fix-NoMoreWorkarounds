"""Validates the results of "Making the save: the parts set down", from the Markdown of extract-set-down.py alone.

    python extract-set-down.py ../checking/loading/set-down.txt > set-down.md
    python validate-set-down.py set-down.md

One PASS or FAIL per claim, exit code 0 when every claim passes. The protocol is played on stock, without this mod:
its claims are those of stock (the wheels jump), none is marked (fix). With Lone Part Mass, the wheels would not
jump, and the claim on the jump would fail: the save is made on stock. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
import ksptest  # noqa: E402
import loneparts  # noqa: E402

# A wheel set down alone is thrown by metres on the Mun (0.7 to 5.3 m in "a wheel dropped in EVA construction"):
# above this, it jumped.
WHEEL_JUMP_MM = 500
# A part without a suspension drops from where it was set down onto the ground: it goes no higher than this.
STILL_MM = 10
REST_MAX_S = 150


def main():
    with open(sys.argv[1], encoding="utf-8") as f:
        tables = ksptest.read_tables(f.read())
    checks = ksptest.Checks()

    table = tables.get("The parts set down", [[]])[0]
    rows = {row[""]: row for row in table}
    highest, at_rest = rows.get("Highest (mm)", {}), rows.get("at rest", {})
    checks.check("the six parts are read", all(p in highest for p in loneparts.PARTS),
                 detail=", ".join(p for p in highest if p))

    set_down = tables.get("Set down", [[]])[0]
    checks.check("the six parts are set down", len(set_down) == 6 and all(r["placed"] == "yes" for r in set_down),
                 detail="%d set down" % sum(r["placed"] == "yes" for r in set_down))

    for wheel in ("wheel 1", "wheel 2"):
        jump = ksptest.number(highest.get(wheel))
        checks.check("%s jumps once set down" % wheel, jump is not None and jump > WHEEL_JUMP_MM,
                     detail="Highest %s mm" % highest.get(wheel))
        checks.check("%s comes to rest on its tyre" % wheel, at_rest.get(wheel) == "on its tyre",
                     detail=at_rest.get(wheel, "not read"))
    for part in ("battery 1", "battery 2", "solar panels", "strut"):
        rise = ksptest.number(highest.get(part))
        checks.check("%s does not jump" % part, rise is not None and rise <= STILL_MM,
                     detail="Highest %s mm" % highest.get(part))

    rest = tables.get("Rest", [[]])[0]
    seconds = ksptest.number(rest[0]["seconds"]) if rest else None
    checks.check("every part comes to rest", seconds is not None and seconds <= REST_MAX_S,
                 detail="%s s" % seconds)

    loneparts.check_save(checks, tables)
    checks.exit()


if __name__ == "__main__":
    main()
