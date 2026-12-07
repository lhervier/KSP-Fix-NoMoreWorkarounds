"""Extracts the results of "The seam between subdivision levels" from the raw log of run.py and the KSP.log of its
session, as Markdown.

    python extract.py reverts-stock.txt reverts-stock.log.gz > out.md
    python extract.py reverts-stock.txt reverts-stock.log.gz --images <the Screenshots folder of KSP> > out.md

The tables of the page: every load, the loads worth looking at, and over the loads (the medians of the largest gap and
of the mean gap among them), in metres on the Earth and in millimetres on Kerbin; then the screenshots, as the page shows them: the
pair of the load worth looking at with the largest step first, the others folded under it. With --images, it copies
the screenshots the raw log names from that folder into the folder of images of the page; without, it shows those
already there. Then a section the page does not show, which counts in KSP.log what this mod wrote about the terrain,
and gives the versions of Real Solar System and what it requires (validate.py reads both). Python 3 alone.
"""
import argparse
import os
import shutil
import statistics
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import terrain  # noqa: E402
from terrain import ksptest  # noqa: E402

# The folder of images of the page, and the same seen from the page.
IMAGES = os.path.join(terrain.AUTOMATION, "..", "..", "..", "..", "docs", "ground", "terrain", "imgs", "limits",
                      "stock", terrain.SEAM)
FROM_THE_PAGE = "../../imgs/limits/stock/%s/" % terrain.SEAM
BODIES = {"kerbin": "Kerbin", "earth": "Earth"}


def read_run(raw):
    """The protocol of a raw log of run.py and its loads, in order: dicts with load, reading, screenshots (kind:
    file) and camera (None)."""
    protocol, loads = {}, []
    for title, entries in ksptest.parse_log(raw):
        for e in entries:
            if e["source"] == "protocol":
                protocol = e["data"]
        if not (title or "").startswith("load "):
            continue
        load = {"load": int(title.split()[1]), "reading": {}, "screenshots": {}, "camera": None}
        for e in entries:
            if e["source"] == "reading":
                load["reading"] = e["data"]
            elif e["source"] == "screenshot":
                load["screenshots"][e["data"]["kind"]] = e["data"]["file"]
            elif e["source"] == "camera":
                load["camera"] = e["data"]
        loads.append(load)
    return protocol, loads


def worth(load, protocol):
    largest = load["reading"].get("largest")
    return (bool(largest) and largest["finerAbove"] and not largest["underSea"]
            and largest["verticalMm"] >= protocol.get("minStepMm", 0.0))


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("raw", help="the raw log of run.py")
    parser.add_argument("log", help="the KSP.log of its session (plain or .gz)")
    parser.add_argument("--images", help="the Screenshots folder of the KSP the run played in: copy them from there")
    options = parser.parse_args()
    protocol, loads = read_run(options.raw)
    body = protocol.get("body", "kerbin")
    install = protocol.get("install", "")
    metres = body == "earth"
    unit = "m" if metres else "mm"

    def length(mm):
        return "none" if mm is None else ("%.2f" % (mm / 1000.0) if metres else "%.1f" % mm)

    def row(load):
        r, largest = load["reading"], load["reading"].get("largest")
        if not largest:
            return [load["load"], length(r.get("meanGapMm")), length(r.get("maxGapMm")), "none", "none", "none", "none"]
        return [load["load"], length(r["meanGapMm"]), length(r["maxGapMm"]),
                "%s %s" % (length(largest["verticalMm"]), "above" if largest["finerAbove"] else "below"),
                length(largest["horizontalMm"]), "%.1f km" % largest["distanceKm"],
                "under the sea" if largest["underSea"] else "on land"]

    headers = ["Load", "Gap, mean", "Gap, max", "Finer quad at the largest gap", "Beside", "From the craft",
               "Largest gap"]
    print("## The loads (%s)" % unit)
    print()
    print(ksptest.table(headers, [row(l) for l in loads]))
    print()
    worthy = [l for l in loads if worth(l, protocol)]
    print("## The loads worth looking at (%s)" % unit)
    print()
    print(ksptest.table(headers, [row(l) for l in worthy]))
    print()

    read = [l["reading"] for l in loads if l["reading"].get("largest")]
    maxima = [r["maxGapMm"] for r in read]
    means = [r["meanGapMm"] for r in read]

    def span(values):
        if not values:
            return "none"
        low, high = min(values), max(values)
        return "%s %s" % (length(low), unit) if length(low) == length(high) else \
            "%s to %s %s" % (length(low), length(high), unit)

    def count(key):
        values = [r.get(key) for r in read if r.get(key) is not None]
        return "none" if not values else str(min(values)) if min(values) == max(values) else \
            "%d to %d" % (min(values), max(values))

    print("## Over the loads")
    print()
    def median(values):
        return "%s %s" % (length(statistics.median(values)), unit) if values else "none"

    print(ksptest.table(["Loads", "Gap, max", "Median of the gap max", "Gap, mean", "Median of the gap mean",
                         "Finer quad above", "Worth looking at"],
                        [[len(loads), span(maxima), median(maxima), span(means), median(means),
                          "%d of %d" % (sum(1 for r in read if r["largest"]["finerAbove"]), len(loads)),
                          "%d of %d" % (len(worthy), len(loads))]]))
    print()
    levels = sorted({(r.get("level"), r["largest"].get("coarseLevel")) for r in read})
    print(ksptest.table(["Seams", "Finer quads", "Coarser quads", "Shared vertices", "Levels"],
                        [[count("seams"), count("fineQuads"), count("coarseQuads"), count("sharedVertices"),
                          ", ".join("%s against %s" % lv for lv in levels) or "none"]]))
    print()

    print("## Screenshots")
    print()
    shot = [l for l in loads if l["screenshots"]]
    if options.images:
        os.makedirs(IMAGES, exist_ok=True)
        for l in shot:
            for name in l["screenshots"].values():
                shutil.copy2(os.path.join(options.images, name), os.path.join(IMAGES, name))
    # The pair shown first: the load worth looking at with the largest step.
    shot.sort(key=lambda l: -l["reading"]["largest"]["verticalMm"])
    fix = "without this fix" if install.endswith("stock") else "with this fix"

    def pair(load):
        largest = load["reading"]["largest"]
        lines = ["**Load %d, the finer quad %s %s above**, the camera %.1f km from the craft:" % (
            load["load"], length(largest["verticalMm"]), unit, (load["camera"] or {}).get("distance", 0.0) / 1000.0)]
        for kind, what in (("largest-gap", "the yellow line of the largest gap"), ("seams", "the seams drawn too")):
            name = load["screenshots"].get(kind)
            if name and os.path.isfile(os.path.join(IMAGES, name)):
                lines += ["", "![%s, %s, load %d: %s](%s%s)" % (BODIES[body], fix, load["load"], what,
                                                               FROM_THE_PAGE, name)]
            else:
                lines += ["", "*%s: not in the folder of images of the page*" % (name or kind)]
        return lines

    if shot:
        print("\n".join(pair(shot[0])))
    else:
        print("No load worth looking at.")
    if shot[1:]:
        print()
        print("<details>")
        print("<summary>The other loads worth looking at</summary>")
        for l in shot[1:]:
            print()
            print("\n".join(pair(l)))
        print()
        print("</details>")
    print()

    print("## Non-regression only")
    print()
    print("### KSP.log")
    print()
    print(ksptest.table(["line", "count"], [
        ["Terrain installed", len(ksptest.log_lines(options.log, terrain.TERRAIN_INSTALLED))],
        ["initializing flight mode", len(ksptest.log_lines(options.log, r"initializing flight mode"))]] +
        [[name, len(ksptest.log_lines(options.log, pattern))] for name, pattern in terrain.KOPERNICUS_LOG]))
    if install.startswith("rss"):
        print()
        print("### Versions")
        print()
        print(terrain.versions_table(options.log, terrain.RSS_VERSIONS))
    print()
    print("### Loads")
    print()
    print(ksptest.table(["load", "settled after (s)", "worth looking at", "screenshots"],
                        [[l["load"], "timeout" if l["reading"].get("timeout") else l["reading"].get("settledAfter",
                                                                                                    "none"),
                          "yes" if worth(l, protocol) else "no", len(l["screenshots"])] for l in loads]))


if __name__ == "__main__":
    main()
