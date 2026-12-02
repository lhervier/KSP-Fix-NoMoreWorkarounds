"""Extracts the results of "The protocol: loading the same save" from the raw log of run-loads.py and the KSP.log of
its session, as Markdown.

    python extract-loads.py ../checking/loading/loads-fix.txt ../checking/loading/loads-fix.log.gz > out.md

First the tables the page shows: Highest and Moved, one row per load, one column per part. Then a section the page
does not show, for the non-regression tests only (validate-loads.py reads both): which of this mod's fixes KSP.log
says were installed, and for each load the time the parts took to come to rest and whether each wheel touched the
ground. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
import ksptest  # noqa: E402
import loneparts  # noqa: E402

# What this mod writes in KSP.log: each fix once when installed, at the Info level; Lone Part Mass for each part
# given back its own mass, at the Debug level only.
LOG_LINES = [("Terrain installed", r"\[NMW/Terrain\] Terrain fix installed"),
             ("LonePartMass installed", r"\[NMW/LonePartMass\] Lone part mass fix installed"),
             ("given back its own mass", r"\[NMW/LonePartMass\] .*given back its own mass")]


def main():
    loads = [(title, loneparts.parts(entries), entries) for title, entries in ksptest.parse_log(sys.argv[1])
             if title and title.startswith("load ")]
    # The columns: the parts found at any load, in the order of loneparts.ORDER.
    labels = [label for label in loneparts.ORDER if any(p["label"] == label for _, found, _ in loads for p in found)]

    def by_load(value):
        rows = []
        for title, found, _ in loads:
            cells = {p["label"]: value(p) for p in found}
            rows.append([title.split()[1]] + [cells.get(label, "none") for label in labels])
        return ksptest.table(["load"] + labels, rows)

    print("## Highest (mm)")
    print()
    print(by_load(lambda p: ksptest.signed_mm(p["highest"])))
    print()
    print("## Moved (mm)")
    print()
    print(by_load(lambda p: ksptest.signed_mm(p["moved"])))
    print()

    print("## Non-regression only")
    print()
    print("### KSP.log")
    print()
    print(ksptest.table(["line", "count"], [[name, len(ksptest.log_lines(sys.argv[2], pattern))]
                                           for name, pattern in LOG_LINES]))
    print()
    print("### Rest")
    print()
    rows = []
    for title, found, entries in loads:
        rest = [e["data"] for e in entries if e["source"] == "rest"]
        wheels = {p["label"]: ("on its tyre" if p["wheel"]["grounded"] else "off its tyre") for p in found
                  if p["wheel"]}
        rows.append([title.split()[1], rest[0]["seconds"] if rest else "none",
                     wheels.get("wheel 1", "none"), wheels.get("wheel 2", "none")])
    print(ksptest.table(["load", "seconds", "wheel 1", "wheel 2"], rows))


if __name__ == "__main__":
    main()
