"""Extracts the results of "Checking the culprit: coming back to a craft left parked" from the raw log of run.py and
the KSP.log of its session, as Markdown.

    python extract.py ../../checking/approach/trips-stock.txt ../../checking/approach/trips-stock.log.gz > out.md

First the tables the page shows: the craft, Moved once physics has taken it over again, round trip by round trip;
the ground, Difference (the collision surface minus the height KSP computes) before each round trip, back in range
and once settled; the spreads over the whole series, against the step of a float there. Then a section the page does
not show, for the non-regression tests only (validate.py reads both): what KSP.log says of this mod, and each line
of the protocol with the distance it was recorded at. Python 3 alone.
"""
import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import terrain  # noqa: E402
from terrain import ksptest  # noqa: E402


def lines(raw):
    """The lines of the protocol, in order: dicts with trip, line, the two records and the distance."""
    found = []
    for title, entries in ksptest.parse_log(raw):
        match = re.match(r"^trip (\d+) line (\d+)$", title or "")
        if not match:
            continue
        line = {"trip": int(match.group(1)), "line": int(match.group(2)), "landed": None, "ground": None,
                "distance": None}
        for e in entries:
            if e["source"] == "landedvessel_record":
                line["landed"] = e["data"]
            elif e["source"] == "terrainheight_record":
                line["ground"] = e["data"]
            elif e["source"] == "distance":
                line["distance"] = e["data"]
        found.append(line)
    return found


def at(found, trip, line):
    return next((l for l in found if l["trip"] == trip and l["line"] == line), None)


def main(raw, log):
    found = lines(raw)
    trips = sorted({l["trip"] for l in found})

    def moved(l):
        return terrain.value(l and l["landed"], "MovedMm")

    def ground(l):
        return None if l is None else terrain.difference(l)

    print("## The craft (mm)")
    print()
    rows = [["start: the save loaded", terrain.mm3(moved(at(found, 1, 1)))]]
    rows += [[t, terrain.mm3(moved(at(found, t, 5)))] for t in trips]
    print(ksptest.table(["round trip", "*Moved*, back in physics"], rows))
    print()

    print("## The ground (mm)")
    print()
    rows = []
    for t in trips:
        before, back, settled = ground(at(found, t, 2)), ground(at(found, t, 4)), ground(at(found, t, 5))
        rows.append([t, terrain.mm3(before), terrain.mm3(back), terrain.mm3(settled),
                     "**%s**" % terrain.mm3(None if before is None or settled is None else settled - before)])
    print(ksptest.table(["round trip", "line 2, before", "line 4, back in range", "line 5, settled",
                         "across the round trip"], rows))
    print()

    print("## Over the series")
    print()
    def rails(trip, line):
        l = at(found, trip, line)
        return terrain.value(l and l["landed"], "OnRailsMm")

    known = [rails(t, 4) for t in trips if rails(t, 4) is not None]
    away = [abs(rails(t, 4) - rails(t, 2)) for t in trips if rails(t, 4) is not None and rails(t, 2) is not None]
    ends = [at(found, 1, 1)] + [at(found, t, 5) for t in trips]
    settled = [terrain.value(l and l["landed"], "SettledMm") for l in ends]
    steps = [abs(ground(at(found, t, 5)) - ground(at(found, t, 4))) for t in trips
             if ground(at(found, t, 5)) is not None and ground(at(found, t, 4)) is not None]
    computed = [terrain.value(l["ground"], "ComputedTerrainMm") for l in found if l["line"] != 3]

    def mm(v):
        return "none" if v is None else "%.3f mm" % v

    print(ksptest.table(["what", "spread"], [
        ["distance to the centre", "%s km" % format(known[0] / 1e6, ",.1f") if known else "none"],
        ["float step there", "%.3g mm" % terrain.float_step_mm(known[0]) if known else "none"],
        ["*On rails*, from line 2 to line 4, at most", mm(max(away) if away else None)],
        ["*Settled*, at the start and after each round trip", mm(terrain.spread(settled))],
        ["*Difference*, the same", mm(terrain.spread([ground(l) for l in ends]))],
        ["*Difference*, from line 4 to line 5, at most", mm(max(steps) if steps else None)],
        ["the height KSP computes, every line read", mm(terrain.spread(computed))]]))
    print()

    print("## Non-regression only")
    print()
    print("### KSP.log")
    print()
    print(ksptest.table(["line", "count"],
                        [["Terrain installed", len(ksptest.log_lines(log, terrain.TERRAIN_INSTALLED))]]))
    print()
    print("### Lines")
    print()
    print(ksptest.table(["trip", "line", "distance (m)", "read"],
                        [[l["trip"], l["line"], "none" if l["distance"] is None else "%.0f" % l["distance"],
                          "yes" if terrain.value(l["landed"], "SettledMm") is not None else "no"] for l in found]))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
