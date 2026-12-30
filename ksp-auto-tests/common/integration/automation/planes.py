"""What the scripts of "Integration: planes landing" share, on top of integration.py and autoland.py: the planes, the
tables and the claims.

Two planes of the game, the Aeris 3A (5.5 t) and the Stearwing A300 (49 t), full of fuel, each saved in the air 13 km
west of the runway of the space centre, 850 m up, in stock KSP: the saves hold no setting of this mod. MechJeb's
autoland lands them on KSC Runway 09 (autoland.py). The gains of its pitch are raised for the Stearwing: MechJeb's
own make it rock up and down until it hits the ground.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import integration as it  # noqa: E402
from integration import ksptest  # noqa: E402
import autoland  # noqa: E402

PAGE = it.PLANES_LANDING
AERIS, STEARWING = "Aeris 3A", "Stearwing A300"
PLANES = (AERIS, STEARWING)
PLANE = {AERIS: autoland.Plane(AERIS, it.PLANES[0], 18, (87080048, 1823017644, 563231461), 80, 60, False),
         STEARWING: autoland.Plane(STEARWING, it.PLANES[1], 56, (747879650, 4112777921, 428795054), 120, 85, True)}
# How long a landing is sampled: to the stop.
SAMPLE_S = 45


# --- Playing -----------------------------------------------------------------------------------------------------

def run_main(description):
    """The main of run.py."""
    options = it.GROUP.run_arguments(description, PAGE).parse_args()
    ksp = ksptest.begin(options)
    folder = it.GROUP.folder(options)
    ksptest.open_game(folder)
    for plane in PLANES:
        ksptest.section(plane)
        autoland.land(ksp, folder, PLANE[plane], SAMPLE_S)
    ksptest.finish(options)


# --- Extracting --------------------------------------------------------------------------------------------------

def metres(v):
    return "none" if v is None else "%.0f m" % v


def extract_main():
    """The main of extract.py: argv is <raw log> <KSP.log>. Prints the tables of the page, then what only validate.py
    reads."""
    raw, log = sys.argv[1], sys.argv[2]
    sections = ksptest.parse_log(raw)
    tables = {e["data"]["label"]: e["data"] for title, es in sections if title in PLANES
              for e in es if e["source"] == "samples"}
    landings, gears, found, sampled = [], [], [], []
    for plane in PLANES:
        if plane not in tables:
            continue
        data = tables[plane]
        times = [r[data["columns"].index("time")] for r in data["rows"]]
        sampled.append([plane, len(times), "%.1f" % (times[-1] - times[0])])
        s = autoland.summary(PLANE[plane], data)
        if s is None:
            landings.append([plane] + ["none"] * 8 + [data["rows"][-1][data["columns"].index("parts")]])
            continue
        landings.append([plane, "%.1f m/s" % s["speed"], "%.2f m/s" % s["sink"], metres(s["place"][0]),
                         "%.1f m" % s["place"][1], "%.2f s" % s["air"],
                         "none" if s["seconds"] is None else "%.1f s" % s["seconds"], metres(s["roll"]),
                         "none" if s["stop"] is None else metres(s["stop"][0]), s["parts"]])
        gears += [[plane, autoland.GEAR[g], "%.0f %%" % s["most"][g], "%.0f %%" % s["rest"][g]]
                  for g in range(len(PLANE[plane].gears))]
        found.append((PLANE[plane], s))
    print("## The landings\n")
    print(ksptest.table(["plane", "speed at the touch", "sinking at", "touches, past the start of the runway",
                         "off its centre line", "back in the air", "stops after", "rolls", "stops, past the start",
                         "parts"], landings))
    print("\n## The landing gears\n")
    print(ksptest.table(["plane", "gear", "pushed in, at most", "pushed in, at rest"], gears))
    print("\n## The springs, one step before the touch\n")
    print(autoland.springs_table(found))
    print("\n## Sinking, m/s, at the first steps\n")
    print(autoland.sinking_table(found))
    print("\n## Non-regression only\n\n### Samples\n")
    print(ksptest.table(["plane", "samples", "seconds"], sampled))
    print("\n### KSP.log\n")
    counts = [[name, len(ksptest.log_lines(log, pattern))] for name, pattern in it.LOG[:-1]]
    print(ksptest.table(["line", "count"], counts + [[it.LOG[-1][0], len(it.exceptions(log))]]))


# --- Validating --------------------------------------------------------------------------------------------------

def check(checks, tables, install, limits):
    """The claims of the page. limits, by plane: speed, the slowest and the fastest touch (m/s); sink, the fastest
    (m/s); pushed, how far a main gear and the nose's go at most (%), None when the page claims nothing; air, the longest time off the ground (s);
    promised, whether air and pushed are what this mod promises, and stock KSP does not hold."""
    log = {r["line"]: r["count"] for r in it.rows_of(tables, "KSP.log")}
    wanted = "1" if install.endswith("fix") else "0"
    checks.check("KSP.log: Fixed Tuning on %s time(s)" % wanted, log.get("Fixed Tuning on") == wanted,
                 detail=str(log.get("Fixed Tuning on")))
    checks.check("KSP.log: %d flights started" % len(PLANES),
                 log.get("initializing flight mode") == str(len(PLANES)), detail=str(log.get("initializing flight mode")))
    checks.check("KSP.log: nothing exploded", log.get("exploded") == "0", detail=str(log.get("exploded")))
    checks.check("KSP.log: no exception", log.get("exceptions") == "0", detail=str(log.get("exceptions")))
    landings = {r["plane"]: r for r in it.rows_of(tables, "The landings")}
    gears = it.rows_of(tables, "The landing gears")
    springs = it.rows_of(tables, "The springs, one step before the touch")
    for plane in PLANES:
        r, limit = landings.get(plane, {}), limits[plane]
        found = [it.first(s["spring"]) for s in springs if s["plane"] == plane]
        checks.check("%s: its gears have a spring before they touch" % plane,
                     len(found) == len(PLANE[plane].gears) and all(v is not None and v > 0 for v in found), fix=True,
                     detail=str(found))

        def read(column):
            return it.first(r.get(column, ""))
        speed, sink, start, off = (read(c) for c in ("speed at the touch", "sinking at",
                                                     "touches, past the start of the runway", "off its centre line"))
        air, stop = read("back in the air"), read("stops, past the start")
        length = (autoland.END[1] - autoland.START[1]) * autoland.DEGREE
        checks.check("%s: it touches the runway, within 20 m of its centre line" % plane,
                     None not in (start, off) and 0 < start < length and abs(off) < 20, detail="%s, %s" % (start, off))
        checks.check("%s: it touches at %g to %g m/s, sinking at less than %g m/s" % ((plane,) + limit["speed"] + (limit["sink"],)),
                     None not in (speed, sink) and limit["speed"][0] <= speed <= limit["speed"][1] and sink < limit["sink"],
                     detail="%s, %s" % (speed, sink))
        checks.check("%s: it is back in the air for less than %g s" % (plane, limit["air"]),
                     air is not None and air < limit["air"], fix=limit["promised"], detail=str(air))
        checks.check("%s: it stops on the runway" % plane, stop is not None and 0 < stop < length, detail=str(stop))
        checks.check("%s: it keeps its %d parts" % (plane, PLANE[plane].parts), r.get("parts") == str(PLANE[plane].parts),
                     detail=str(r.get("parts")))
        for name, most in zip(("main", "nose"), limit["pushed"]):
            if most is None:
                continue
            found = [it.first(g["pushed in, at most"]) for g in gears if g["plane"] == plane and g["gear"].startswith(name)]
            checks.check("%s: its %s gear is pushed in by less than %g %%" % (plane, name, most),
                         bool(found) and all(v is not None and v < most for v in found), fix=limit["promised"],
                         detail=str(found))


def validate_main(description, limits):
    """The main of validate.py: argv is <Markdown of extract.py> --install <install>."""
    import argparse
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument("markdown", help="what extract.py wrote")
    parser.add_argument("--install", required=True, choices=sorted(it.SAVES[PAGE]))
    options = parser.parse_args()
    checks = ksptest.Checks()
    check(checks, it.read_markdown(options.markdown), options.install, limits)
    checks.exit()
