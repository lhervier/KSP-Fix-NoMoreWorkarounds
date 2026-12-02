"""Extracts the results of "Making the save: saved again with this mod" from the raw log of run-save-again.py and
the KSP.log of its session, as Markdown.

    python extract-save-again.py ../checking/loading/save-again.txt ../checking/loading/save-again.log.gz > out.md

First the table the page shows, then a section the page does not show, for the non-regression tests only
(validate-save-again.py reads both): what this mod's fix wrote in KSP.log, the time the parts took to come to rest,
and the vessels of the save as the game wrote it on the disk. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
import ksptest  # noqa: E402
import loneparts  # noqa: E402

# What the fix writes in KSP.log: once when installed, at the Info level; for each part given back its own mass,
# at the Debug level only.
LOG_LINES = [("installed", r"\[NMW/LonePartMass\] Lone part mass fix installed"),
             ("given back its own mass", r"\[NMW/LonePartMass\] .*given back its own mass")]


def main():
    sections = dict(ksptest.parse_log(sys.argv[1]))

    print("## Saved again with this mod")
    print()
    print(loneparts.parts_table(loneparts.parts(sections.get("records", [])), ["highest", "moved", "at rest"]))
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
    print(loneparts.rest_table(sections.get("rest", [])))
    print()
    print("### The save on the disk")
    print()
    print(loneparts.save_table(sections.get("save", [])))


if __name__ == "__main__":
    main()
