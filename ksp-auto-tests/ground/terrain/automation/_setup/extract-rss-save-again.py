"""Extracts the results of the saves of Real Solar System made again with this mod, from the raw log of
run-rss-save-again.py and the KSP.log of its session, as Markdown.

    python extract-rss-save-again.py rss-save-again.txt rss-save-again.log.gz > out.md

First the table the pages show: for each save made, where the craft recorded came to rest, read by KSP Diag - Landed
Vessel. Then a section the pages do not show (validate-rss-save-again.py reads it): what this mod wrote in KSP.log
and what it left in each save, the release of Real Solar System, KSP's own moves, and the craft of each save, before
and after. Python 3 alone.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import terrain  # noqa: E402
from terrain import ksptest  # noqa: E402

# The craft a save holds on the ground, as the pages count them.
GROUNDED = ("LANDED", "PRELAUNCH", "SPLASHED")


def crafts(saved):
    """The craft of a save on the ground: "Capsule PRELAUNCH 2" for each, sorted."""
    return "; ".join(sorted("%s %s %d" % (v["name"], v["sit"], len(v["parts"]))
                            for v in (saved or {}).get("vessels", []) if v.get("sit") in GROUNDED)) or "none"


def main():
    raw, log = sys.argv[1], sys.argv[2]
    # One section per save made, the one that reads the save it starts from (not "end", which finish writes).
    made = [(title, {e["source"]: e for e in entries}) for title, entries in ksptest.parse_log(raw)
            if any(e["source"] == "start" for e in entries)]

    print("## Saved again with this mod")
    print()
    rows = []
    for title, e in made:
        landed = e.get("landedvessel_record", {}).get("data")
        opened = e.get("opened", {}).get("data", {})
        rows.append([title, opened.get("flown") or "none", opened.get("target") or "—",
                     terrain.mm3(terrain.value(landed, "MovedMm")), terrain.mm3(terrain.value(landed, "HighestMm"))])
    print(ksptest.table(["save", "flown", "target", "*Moved*", "*Highest*"], rows))
    print()

    print("## Non-regression only")
    print()
    print("### KSP.log")
    print()
    print(ksptest.table(["line", "count"], [
        ["Terrain installed", len(ksptest.log_lines(log, terrain.TERRAIN_INSTALLED))],
        ["Moving Vessel", len(ksptest.log_lines(log, r"ground contact! - error\. Moving Vessel"))]] +
        [[name, len(ksptest.log_lines(log, pattern))] for name, pattern in terrain.RSS_LOG]))
    print()
    print("### Versions")
    print()
    print(terrain.versions_table(log, terrain.RSS_VERSIONS))
    print()
    print("### Moving Vessel")
    print()
    moves = [re.search(r"Moving Vessel\s+(.*)$", l).group(1).strip()
             for l in ksptest.log_lines(log, r"ground contact! - error\. Moving Vessel")]
    print(ksptest.table(["move"], [[m] for m in moves] or [["none"]]))
    print()
    print("### The saves")
    print()
    rows = []
    for title, e in made:
        rest = e.get("rest", {}).get("data", {})
        mod = e.get("this mod", {}).get("data", {})
        rows.append([title, "none" if rest.get("timeout") or "seconds" not in rest else rest["seconds"],
                     "kept" if mod.get("removed") is None else mod["removed"],
                     mod.get("nodes", "none"), mod.get("skipGroundPositioning True", "none"),
                     crafts(e.get("start", {}).get("data")), crafts(e.get("made", {}).get("data"))])
    print(ksptest.table(["save", "rest (s)", "nodes removed", "nodes left", "skipGroundPositioning True",
                         "craft before", "craft after"], rows))


if __name__ == "__main__":
    main()
