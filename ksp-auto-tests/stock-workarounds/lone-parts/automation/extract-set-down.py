"""Extracts the results of "Making the save: the parts set down" from the raw log of run-set-down.py, as Markdown.

    python extract-set-down.py ../checking/loading/set-down.txt > set-down.md

First the table the page shows, then a section the page does not show, for the non-regression tests only
(validate-set-down.py reads both): each part set down, the time the parts took to come to rest, and the vessels of
the save as the game wrote it on the disk. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
import ksptest  # noqa: E402
import loneparts  # noqa: E402


def main():
    sections = dict(ksptest.parse_log(sys.argv[1]))

    print("## The parts set down")
    print()
    print(loneparts.parts_table(loneparts.parts(sections.get("records", [])), ["highest", "at rest"]))
    print()

    print("## Non-regression only")
    print()
    print("### Set down")
    print()
    print(ksptest.table(["part", "held", "placed"],
                        [[e["data"]["part"], e["data"]["held"], "yes" if e["data"]["placed"] else "no"]
                         for e in sections.get("set down", []) if e["source"] == "set_down"]))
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
