"""Extracts the results of "The protocol: a wheel dropped in EVA construction" from the raw log of run-wheel-drop.py
and the KSP.log of its session, as Markdown.

    python extract-wheel-drop.py ../checking/wheel-drop/drops-fix.txt ../checking/wheel-drop/drops-fix.log.gz > out.md

First the table the page shows: one row per drop, Highest and Moved of the wheel, and whether it came to rest on its
tyre. Then a section the page does not show, for the non-regression tests only (validate-wheel-drop.py reads both):
which of this mod's fixes KSP.log says were installed, and for each drop whether the wheel was set down and the
time it took to come to rest. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
import ksptest  # noqa: E402
import loneparts  # noqa: E402

# What this mod writes in KSP.log: each fix once when installed, at the Info level.
LOG_LINES = [("Terrain installed", r"\[NMW/Terrain\] Terrain fix installed"),
             ("LonePartMass installed", r"\[NMW/LonePartMass\] Lone part mass fix installed")]


def main():
    drops = [(title.split()[1], entries) for title, entries in ksptest.parse_log(sys.argv[1])
             if title and title.startswith("drop ")]

    print("## The wheel dropped")
    print()
    rows = []
    for drop, entries in drops:
        wheels = [p for p in loneparts.parts(entries) if p["wheel"]]
        if len(wheels) != 1:
            rows.append([drop, "none", "none", "%d wheels read" % len(wheels)])
            continue
        wheel = wheels[0]
        rows.append([drop, ksptest.signed_mm(wheel["highest"]), ksptest.signed_mm(wheel["moved"]),
                     "on its tyre" if wheel["wheel"]["grounded"] else "off its tyre"])
    print(ksptest.table(["drop", "Highest (mm)", "Moved (mm)", "at rest"], rows))
    print()

    print("## Non-regression only")
    print()
    print("### KSP.log")
    print()
    print(ksptest.table(["line", "count"], [[name, len(ksptest.log_lines(sys.argv[2], pattern))]
                                           for name, pattern in LOG_LINES]))
    print()
    print("### Drops")
    print()
    rows = []
    for drop, entries in drops:
        set_down = [e["data"] for e in entries if e["source"] == "set_down"]
        rest = [e["data"] for e in entries if e["source"] == "rest"]
        rows.append([drop, "yes" if set_down and set_down[0]["placed"] else "no",
                     rest[0]["seconds"] if rest else "none", len(loneparts.parts(entries))])
    print(ksptest.table(["drop", "set down", "seconds", "parts alone"], rows))


if __name__ == "__main__":
    main()
