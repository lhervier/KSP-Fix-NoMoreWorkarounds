"""Extracts the results of "Checking the ground: driving on while the world moves" from the raw log of run.py and the
KSP.log of its session, as Markdown.

    python extract.py ../../checking/driving/shifts-kerbin-stock.txt ../../checking/driving/shifts-kerbin-stock.log.gz > out.md

First the tables the page shows: across each shift of the floating origin, on the same spot, how much the ground under
the rover moved (the collision surface a ray hits), how much the height KSP computes there changed, and Difference (the
first minus the second); then the figures over the series, against the step of a float there. Then a section the page does not show,
for the non-regression tests only (validate.py reads both): what KSP.log says of this mod, and each line of the
protocol as Diag FloatingOrigin read it. Python 3 alone.
"""
import math
import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import terrain  # noqa: E402
from terrain import ksptest  # noqa: E402

# The radius of each body the page drives on, in metres, by the series of its save.
RADII = {"kerbin": 600000.0, "earth": 6371000.0}


def lines(raw):
    """The save loaded, and the lines of the protocol in order: dicts with shift, line, the two records (ground,
    origin), the position of the rover and the seconds its digits took to stop moving."""
    save, found = None, []
    for title, entries in ksptest.parse_log(raw):
        for e in entries:
            if e["source"] == "load_save":
                save = (e.get("args") or {}).get("save")
        match = re.match(r"^shift (\d+) line (\d+)$", title or "")
        if not match:
            continue
        line = {"shift": int(match.group(1)), "line": int(match.group(2)), "ground": None, "origin": None,
                "position": None, "digits": None}
        for e in entries:
            if e["source"] == "terrainheight_record":
                line["ground"] = e["data"]
            elif e["source"] == "floatingorigin_record":
                line["origin"] = e["data"]
            elif e["source"] == "position":
                line["position"] = e["data"]
            elif e["source"] == "digits":
                line["digits"] = e["data"].get("terrainheight")
        found.append(line)
    return save, found


def at(found, shift, line):
    return next((l for l in found if l["shift"] == shift and l["line"] == line), None)


def metres_between(a, b, radius):
    """The distance between two positions on the ground, in metres: short enough for a flat map."""
    if a is None or b is None:
        return None
    north = math.radians(b["latitude"] - a["latitude"]) * radius
    east = math.radians(b["longitude"] - a["longitude"]) * radius * math.cos(math.radians(a["latitude"]))
    return math.hypot(north, east)


def main(raw, log):
    save, found = lines(raw)
    series = terrain.series_of(save) if save else None
    radius = RADII.get(series)
    shifts = sorted({l["shift"] for l in found})

    def ground(l):
        return None if l is None else terrain.difference(l)

    def computed(l):
        return terrain.value(l and l["ground"], "ComputedTerrainMm")

    def origin(l, key):
        return terrain.value(l and l["origin"], key)

    def collision(l):
        return terrain.value(l and l["ground"], "CollisionSurfaceMm")

    def across(read, s):
        """How much a reading changed across shift s, from line 1 to line 2, on the same spot."""
        before, after = read(at(found, s, 1)), read(at(found, s, 2))
        return None if before is None or after is None else after - before

    def apart(s):
        a, b = at(found, s, 1), at(found, s, 2)
        return None if radius is None else metres_between(a and a["position"], b and b["position"], radius)

    print("## Across each shift (mm)")
    print()
    rows = []
    for s in shifts:
        rows.append([s, "**%s**" % terrain.mm3(across(collision, s)), terrain.mm3(across(computed, s)),
                     terrain.mm3(across(ground, s))])
    print(ksptest.table(["shift", "the ground", "the height KSP computes", "*Difference*"], rows))
    print()

    print("## Over the series")
    print()
    heights = [computed(l) for l in found if computed(l) is not None]
    distance = radius * 1000.0 + heights[0] if radius and heights else None

    def most(read):
        values = [abs(across(read, s)) for s in shifts if across(read, s) is not None]
        return max(values) if values else None

    grounds = [abs(across(collision, s)) for s in shifts if across(collision, s) is not None]
    gaps = [apart(s) for s in shifts if apart(s) is not None]

    def mm(v):
        return "none" if v is None else "%.3f mm" % v

    print(ksptest.table(["what", "value"], [
        ["distance to the centre", "%s km" % format(distance / 1e6, ",.1f") if distance else "none"],
        ["float step there", "%.3g mm" % terrain.float_step_mm(distance) if distance else "none"],
        ["the ground, across a shift, at most", mm(max(grounds) if grounds else None)],
        ["the ground, across a shift, at least", mm(min(grounds) if grounds else None)],
        ["the height KSP computes, across a shift, at most", mm(most(computed))],
        ["*Difference*, across a shift, at most", mm(most(ground))],
        ["line 2 from the spot of line 1, at most", "%.3f m" % max(gaps) if gaps else "none"]]))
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
    print(ksptest.table(["save", "shift", "line", "*Difference* (mm)", "origin distance (m)", "shifts",
                         "last shift (m)", "from line 1 (m)", "digits (s)"], [
        [save or "none", l["shift"], l["line"], terrain.mm3(ground(l)),
         "none" if origin(l, "OriginDistance") is None else "%.1f" % origin(l, "OriginDistance"),
         "none" if origin(l, "Shifts") is None else origin(l, "Shifts"),
         "none" if origin(l, "LastShift") is None else "%.1f" % origin(l, "LastShift"),
         "%.3f" % apart(l["shift"]) if l["line"] == 2 and apart(l["shift"]) is not None else "—",
         "none" if l["digits"] is None else l["digits"]] for l in found]))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
