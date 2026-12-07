"""Reads the two CSV files the Logs of KSP Diag - Terrain Quads write, for run.py: the quads of the highest level, how
much each one moves from one Log to the next, and the step between two of them that share an edge.

The quads file holds some 40 MB per flight: run.py reads it right after the flight, and writes what this module
computes to its raw log, which keeps the figures, not the file. The method, in millimetres, as median, 90th
percentile and largest:

- the same quad, from one Log to the next it appears in: the largest change of the distance from one of its
  vertices to the centre of the body (a quad keeps its name for as long as it lives, and takes it again when it is
  built again at the same place); split by the speed of the craft at the second Log, under or over 100 m/s;
- the step between two quads of the highest level that share an edge, in the same Log: siblings (split from the
  same parent, so built together) and cousins (any other pair), the cousins split again into the pairs both written
  from the first Log on (built as the scene opened) and the others (one at least built during the flight).

The files give no neighbours, only names and distances: two edges are taken as one shared edge when the distances
along them rise and fall the same way, to within PROFILE_MM between each pair of vertices, and are apart by the same
amount all along, to within 1 mm. An edge along which the ground rises and falls by less than RELIEF_M in all is left
out: flat ground would match any other flat ground. Python 3 alone.
"""
import csv
import statistics
from collections import defaultdict

SIDE = 15                  # vertices along a side of a quad
SLOW = 100.0               # m/s: under it, stock places the quads of the highest level again at each shift
PROFILE_MM = 20.0          # mm to which the profile of an edge is rounded
RELIEF_M = 1.0             # m of relief an edge needs to be compared
APART_MM = 1.0             # mm: how evenly two edges must be apart to be one shared edge


def read_logs(path, numbers):
    """The rows of the Logs file whose Log is in numbers, as dicts keyed by its header."""
    with open(path, newline="", encoding="utf-8") as f:
        return [row for row in csv.DictReader(f, delimiter=";") if int(row["Log"]) in numbers]


def read_quads(path, numbers):
    """Quad name → {Log number: distances, in mm}, and quad name → level, for the Logs in numbers."""
    quads, levels = defaultdict(dict), {}
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.reader(f, delimiter=";")
        next(reader)
        for row in reader:
            number = int(row[0])
            if number in numbers:
                quads[row[1]][number] = [float(x) for x in row[4:]]
                levels[row[1]] = int(row[2])
    return quads, levels


def stats(values):
    if not values:
        return None
    values = sorted(values)
    return {"count": len(values), "median": round(statistics.median(values), 4),
            "p90": round(values[int(len(values) * 0.9)], 4), "max": round(values[-1], 4)}


def edges(distances):
    """The four edges of a quad, each as the distances of its vertices in order."""
    grid = [distances[z * SIDE:(z + 1) * SIDE] for z in range(SIDE)]
    return [grid[0], grid[-1], [row[0] for row in grid], [row[-1] for row in grid]]


def profile(edge):
    """How the distances rise and fall along an edge, rounded: the same for both quads of a shared edge, whatever
    step lies between them."""
    return tuple(round((b - a) / PROFILE_MM) for a, b in zip(edge, edge[1:]))


def same_quad_changes(quads, levels, speeds, level):
    """The largest change of a vertex of each quad of level, between two Logs it appears in one after the other,
    sorted by the speed at the second one: (under SLOW, over)."""
    slow, fast = [], []
    for name, logs in quads.items():
        if levels[name] != level:
            continue
        numbers = sorted(logs)
        for a, b in zip(numbers, numbers[1:]):
            change = max(abs(y - x) for x, y in zip(logs[a], logs[b]))
            speed = speeds.get(b)
            (slow if speed is not None and speed < SLOW else fast).append(change)
    return slow, fast


def steps(quads, levels, level):
    """The step across each shared edge between two quads of level, Log by Log: (siblings, cousins both written from
    the first Log on, other cousins)."""
    siblings, cousins_first, cousins_flight = [], [], []
    first = {name: min(logs) for name, logs in quads.items()}
    opening = min(first.values())
    for number in sorted({n for logs in quads.values() for n in logs}):
        present = [(name, logs[number]) for name, logs in quads.items() if number in logs and levels[name] == level]
        index = defaultdict(list)
        for name, distances in present:
            for edge in edges(distances):
                if sum(abs(b - a) for a, b in zip(edge, edge[1:])) >= RELIEF_M * 1000.0:
                    index[profile(edge)].append((name, edge))
        seen = set()
        for name, distances in present:
            for edge in edges(distances):
                # The neighbour runs along the same edge the other way round as often as not.
                for candidate in (edge, edge[::-1]):
                    for other, other_edge in index.get(profile(candidate), []):
                        pair = (min(name, other), max(name, other))
                        if other == name or pair in seen:
                            continue
                        apart = [y - x for x, y in zip(candidate, other_edge)]
                        if max(apart) - min(apart) > APART_MM:
                            continue
                        seen.add(pair)
                        step = abs(statistics.mean(apart))
                        if name[:-1] == other[:-1]:
                            siblings.append(step)
                        elif first[name] == opening and first[other] == opening:
                            cousins_first.append(step)
                        else:
                            cousins_flight.append(step)
    return siblings, cousins_first, cousins_flight


def analyse(logs_file, quads_file, numbers):
    """What the Logs numbered numbers wrote, read from the two files: the rows of the Logs file (Log, UT, altitude,
    speed, origin shifts, quads), the highest level and its quads, the distance of their vertices to the centre of the
    body at the first Log (m), and the four measures (stats: count, median, p90, max, in mm)."""
    numbers = set(numbers)
    rows = read_logs(logs_file, numbers)
    speeds = {int(r["Log"]): float(r["Surface speed (m/s)"]) if r["Surface speed (m/s)"] else None for r in rows}
    quads, levels = read_quads(quads_file, numbers)
    level = max(levels.values())
    opening = min(n for name, logs in quads.items() if levels[name] == level for n in logs)
    radius = statistics.median(d for name, logs in quads.items() if levels[name] == level and opening in logs
                               for d in logs[opening]) / 1000.0
    slow, fast = same_quad_changes(quads, levels, speeds, level)
    siblings, cousins_first, cousins_flight = steps(quads, levels, level)
    return {
        "logs": [{"log": int(r["Log"]), "ut": float(r["UT"]), "body": r["Body"],
                  "altitude": float(r["Altitude (m)"]) if r["Altitude (m)"] else None,
                  "surfaceSpeed": speeds[int(r["Log"])],
                  "originShifts": int(r["Origin shifts since previous Log"]), "quads": int(r["Quads"])}
                 for r in rows],
        "highestLevel": level,
        "quadsOfHighestLevel": sum(1 for n in levels if levels[n] == level),
        "radiusM": round(radius, 3),
        "sameQuadUnder100": stats(slow), "sameQuadOver100": stats(fast),
        "siblingSteps": stats(siblings),
        "cousinStepsFromFirstLog": stats(cousins_first), "cousinStepsBuiltInFlight": stats(cousins_flight),
    }
