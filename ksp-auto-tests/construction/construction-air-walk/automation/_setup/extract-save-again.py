"""Extracts the results of the save of "Checking Construction Air Walk" made again with this mod, from the raw log of
run-save-again.py and the KSP.log of its session, as Markdown.

    python extract-save-again.py save-again.txt save-again.log.gz > out.md

First the table the page shows: how many parts each craft holds, and Harraud standing on the crane. Then a section
the page does not show (validate-save-again.py reads it): what KSP.log says, the time every craft took to come to rest, what was
taken out of the save, and the craft of the save as the game wrote it on the disk against those of the save it
started from. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import constructionairwalk  # noqa: E402
from constructionairwalk import ksptest  # noqa: E402


def main():
    raw, log = sys.argv[1], sys.argv[2]
    sections = dict(ksptest.parse_log(raw))
    loaded = sections.get("load", [])
    saved = {e["source"]: e["data"] for e in sections.get("save", [])}
    cc = constructionairwalk

    print("## Saved again with this mod")
    print()
    rows = []
    for craft in cc.CRAFT:
        found = cc.last(loaded, "craft", craft)
        rows.append([craft, "none" if found is None else found["parts"]])
    print(ksptest.table(["craft", "parts"], rows))
    print()
    print("## Harraud")
    print()
    kerbal = cc.last(loaded, "kerbal")
    print(ksptest.table(["contact with the panel", "height above the ground", "landed"],
                        [[cc.contact(kerbal), cc.height(kerbal), cc.landed(kerbal)]]))
    print()
    print("## Non-regression only")
    print()
    print("### KSP.log")
    print()
    print(ksptest.table(["line", "count"], [[name, len(ksptest.log_lines(log, pattern))] for name, pattern in cc.LOG]))
    print()
    print("### Rest")
    print()
    rest = [e["data"] for e in loaded if e["source"] == "rest"]
    print(ksptest.table(["seconds", "craft read"], [["none" if r.get("timeout") else r["seconds"],
                                                     len(r.get("vessels", []))] for r in rest]))
    print()
    print("### This mod taken out")
    print()
    strip = saved.get("strip", {})
    print(ksptest.table(["nodes taken out", "nodes left", "skipGroundPositioning True"], [[
        strip.get("removed", "none"), strip.get("left", "none"), strip.get("skipGroundPositioning True", "none")]]))
    print()
    print("### The save on the disk")
    print()
    rows = []
    for which, key in (("saved again", "file"), ("started from", "file before")):
        for vessel in (saved.get(key) or {}).get("vessels", []):
            if vessel.get("sit") in cc.SITUATIONS:
                rows.append([which, vessel["name"], vessel["sit"], len(vessel["parts"])])
    print(ksptest.table(["save", "vessel", "situation", "parts"], rows))


if __name__ == "__main__":
    main()
