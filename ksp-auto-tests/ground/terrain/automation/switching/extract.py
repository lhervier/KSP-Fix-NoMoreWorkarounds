"""Extracts the results of "Checking the culprit: switching to a craft far away" from the raw log of run.py and the
KSP.log of its session, as Markdown.

    python extract.py ../../checking/switching/switches-stock.txt ../../checking/switching/switches-stock.log.gz > out.md

First the tables the page shows: the capsule, Moved once the switch has handed it to physics, round by round; the
ground, Difference (the collision surface minus the height KSP computes) as the save opens and after the switch; the
spreads over the whole series, against the step of a float there. Then a section the page does not show, for the
non-regression tests only (validate.py reads both): what KSP.log says of this mod, and each line of the protocol with
the craft flown when it was recorded. Python 3 alone.
"""
import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import terrain  # noqa: E402
from terrain import ksptest  # noqa: E402


def lines(raw):
    """The lines of the protocol, in order: dicts with round, line, the two records, the craft flown and the target
    of the round (its name, its distance)."""
    found, target = [], None
    for title, entries in ksptest.parse_log(raw):
        for e in entries:
            if e["source"] == "target":
                target = e["data"]
        match = re.match(r"^round (\d+) line (\d+)$", title or "")
        if not match:
            continue
        line = {"round": int(match.group(1)), "line": int(match.group(2)), "landed": None, "ground": None,
                "flying": None, "target": target}
        for e in entries:
            if e["source"] == "landedvessel_record":
                line["landed"] = e["data"]
            elif e["source"] == "terrainheight_record":
                line["ground"] = e["data"]
            elif e["source"] == "flying":
                line["flying"] = e["data"]
        found.append(line)
    return found


def at(found, round_, line):
    return next((l for l in found if l["round"] == round_ and l["line"] == line), None)


def main(raw, log):
    found = lines(raw)
    rounds = sorted({l["round"] for l in found})

    def landed(l, key):
        return terrain.value(l and l["landed"], key)

    def ground(l):
        return None if l is None else terrain.difference(l)

    print("## The capsule (mm)")
    print()
    print(ksptest.table(["round", "*Moved*, after the switch"],
                        [[r, terrain.mm3(landed(at(found, r, 2), "MovedMm"))] for r in rounds]))
    print()

    print("## The ground (mm)")
    print()
    rows = []
    for r in rounds:
        before, after = ground(at(found, r, 1)), ground(at(found, r, 2))
        moved = landed(at(found, r, 2), "MovedMm")
        rows.append([r, terrain.mm3(before), terrain.mm3(after),
                     terrain.mm3(None if before is None or after is None else after - before),
                     "**%s**" % terrain.mm3(None if moved is None or after is None else moved - after)])
    print(ksptest.table(["round", "line 1, the save opened", "line 2, after the switch", "across the switch",
                         "*Moved* minus *Difference*"], rows))
    print()

    print("## Over the series")
    print()
    firsts = [at(found, r, 1) for r in rounds]
    seconds = [at(found, r, 2) for r in rounds]
    rails = [landed(l, "OnRailsMm") for l in found]
    known = [v for v in rails if v is not None]
    switch = [abs(ground(b) - ground(a)) for a, b in zip(firsts, seconds)
              if ground(a) is not None and ground(b) is not None]
    gap = [landed(b, "MovedMm") - ground(b) for b in seconds
           if landed(b, "MovedMm") is not None and ground(b) is not None]
    computed = [terrain.value(l["ground"], "ComputedTerrainMm") for l in found]

    def mm(v):
        return "none" if v is None else "%.3f mm" % v

    print(ksptest.table(["what", "spread"], [
        ["distance to the centre", "%s km" % format(known[0] / 1e6, ",.1f") if known else "none"],
        ["float step there", "%.3g mm" % terrain.float_step_mm(known[0]) if known else "none"],
        ["*On rails*, every line read", mm(terrain.spread(rails))],
        ["*Settled*, after the switch", mm(terrain.spread([landed(l, "SettledMm") for l in seconds]))],
        ["*Difference*, the save opened", mm(terrain.spread([ground(l) for l in firsts]))],
        ["*Difference*, after the switch", mm(terrain.spread([ground(l) for l in seconds]))],
        ["*Difference*, across the switch, at most", mm(max(switch) if switch else None)],
        ["*Moved* minus *Difference*, after the switch", mm(terrain.spread(gap))],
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
    print(ksptest.table(["round", "line", "target", "distance (m)", "flying", "*Moved*"], [
        [l["round"], l["line"], (l["target"] or {}).get("name") or "none",
         "none" if (l["target"] or {}).get("distance") is None else "%.0f" % l["target"]["distance"],
         l["flying"] or "none", terrain.mm3(landed(l, "MovedMm"))] for l in found]))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
