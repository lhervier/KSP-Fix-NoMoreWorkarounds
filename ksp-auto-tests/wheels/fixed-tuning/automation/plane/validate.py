"""Validates the results of "Features: a plane, on the runway and landed", from the Markdown of extract.py alone.

    python extract.py plane-mechjeb-fix.txt plane-mechjeb-fix.log.gz > out.md
    python validate.py out.md --install mechjeb-fix

What it checks: on the runway, its tanks full, in automatic, the three landing gears sink alike, a little past the target;
the flight and the load change no spring; landed nearly empty, it neither bounces nor loses a part, and its gears sink
alike again, a little short of the target. One PASS or FAIL per claim, exit code 0 when every claim passes. A Features
page checks what this mod adds: it is played with this mod only. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import automatic  # noqa: E402
import fixedtuning as ft  # noqa: E402

# How far the gears sink at rest, in % of the travel, the target being 33, and how far apart they are at most: the centre
# of mass moves as the tanks empty, so the three cannot be alike to the point both times.
FULL, EMPTY, APART = (30, 42), (27, 36), 10
# The main gears never reach their end-stops; the nose gear does as the plane brakes to a stop.
MAIN_MOST = 90


def validate(checks, tables, fixed, install):
    automatic.Read(checks, tables)  # this mod running, no part exploded
    steps = {}
    for row in tables.get("The plane", [[]])[0]:
        steps.setdefault(row["step"], []).append(row)
    full, empty = steps.get("tanks full, before take-off", []), steps.get("nearly empty, landed", [])
    for step, rows, (low, high) in (("tanks full", full, FULL), ("nearly empty", empty, EMPTY)):
        sunk = [ft.first(g["compression"]) for g in rows]
        checks.check("%s: three gears in automatic" % step, [g["how"] for g in rows] == ["auto"] * 3)
        checks.check("%s: every gear between %d and %d %% of its travel" % (step, low, high),
                     len(sunk) == 3 and all(low <= v <= high for v in sunk), detail=str(sunk))
        checks.check("%s: within %d points of each other" % (step, APART), len(sunk) == 3 and max(sunk) - min(sunk) <= APART,
                     detail=str(sunk))
    springs = [[g["spring"] for g in rows] for rows in (full, empty)]
    checks.check("the flight changes no spring", len(springs[0]) == 3 and springs[0] == springs[1], detail=str(springs))
    log = {row["line"]: row["count"] for row in tables.get("KSP.log", [[]])[0]}
    checks.check("KSP.log: set in automatic once, at the launch", log.get("suspensions set in automatic") == "1",
                 detail=str(log.get("suspensions set in automatic")))
    masses = [ft.first(rows[0]["mass"]) if rows else None for rows in (full, empty)]
    checks.check("lighter by 0.8 to 1.2 t as it lands", None not in masses and 0.8 <= masses[0] - masses[1] <= 1.2,
                 detail=str(masses))
    landing = ft.row(tables, "The landing") or {}
    speed, sink, air = (ft.first(landing.get(c, "")) for c in ("speed at the touch", "sinking at", "back in the air"))
    checks.check("it touches at 58 to 62 m/s, sinking at less than 2 m/s", None not in (speed, sink) and 58 <= speed <= 62
                 and sink < 2, detail="%s, %s" % (speed, sink))
    checks.check("it does not bounce", air is not None and air < 0.5, detail=str(air))
    checks.check("it keeps its %d parts" % ft.AERIS.parts, landing.get("parts") == str(ft.AERIS.parts),
                 detail=str(landing.get("parts")))
    for g in ft.rows_of_table(tables, "The landing gears, pushed in at most"):
        if g["gear"].startswith("main"):
            most = max(ft.first(g["at the touch"]), ft.first(g["later"]))
            checks.check("%s: never past %d %% of its travel" % (g["gear"], MAIN_MOST), most < MAIN_MOST, detail=str(most))


if __name__ == "__main__":
    ft.validate_main(__doc__.splitlines()[0], validate)
