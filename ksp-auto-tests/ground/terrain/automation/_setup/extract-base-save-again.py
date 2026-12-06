"""Extracts the results of "Kerbal Planetary Base Systems: a base on the ground", the save made again with this mod,
from the raw log of run-base-save-again.py and the KSP.log of its session, as Markdown.

    python extract-base-save-again.py base-save-again.txt base-save-again.log.gz > out.md

First the table the page shows: where the base came to rest, read by KSP Diag - Landed Vessel. Then a section the
page does not show (validate-base-save-again.py reads it): what this mod wrote in KSP.log, the release of Kerbal
Planetary Base Systems, the time the base took to come to rest, and the vessels of the save as the game wrote it on
the disk. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import terrain  # noqa: E402
from terrain import ksptest  # noqa: E402


def main():
    raw, log = sys.argv[1], sys.argv[2]
    sections = dict(ksptest.parse_log(raw))
    records = {e["source"]: e["data"] for e in sections.get("records", [])}
    landed = records.get("landedvessel_record")

    print("## Saved again with this mod")
    print()
    print(ksptest.table(["*On rails*", "*Settled*", "*Moved*", "*Highest*"], [[
        terrain.mm3(terrain.value(landed, "OnRailsMm")), terrain.mm3(terrain.value(landed, "SettledMm")),
        terrain.mm3(terrain.value(landed, "MovedMm")), terrain.mm3(terrain.value(landed, "HighestMm"))]]))
    print()

    print("## Non-regression only")
    print()
    print("### KSP.log")
    print()
    print(ksptest.table(["line", "count"], [
        ["Terrain installed", len(ksptest.log_lines(log, terrain.TERRAIN_INSTALLED))],
        ["Moving Vessel", len(ksptest.log_lines(log, r"ground contact! - error\. Moving Vessel"))]] +
        [[name, len(ksptest.log_lines(log, pattern))] for name, pattern in terrain.KPBS_LOG]))
    print()
    print("### Versions")
    print()
    print(terrain.versions_table(log, terrain.KPBS_VERSIONS))
    print()
    print("### Rest")
    print()
    rest = [e["data"] for e in sections.get("rest", []) if e["source"] == "rest"]
    print(ksptest.table(["seconds"], [["none" if r.get("timeout") else r["seconds"]] for r in rest]))
    print()
    print("### The save on the disk")
    print()
    rows = []
    for saved in [e["data"] for e in sections.get("save", []) if e["source"] == "file"]:
        for vessel in saved["vessels"]:
            if vessel.get("sit") in ("LANDED", "PRELAUNCH", "SPLASHED"):
                rows.append([vessel["name"], vessel["sit"], len(vessel["parts"])])
    print(ksptest.table(["vessel", "situation", "parts"], rows))


if __name__ == "__main__":
    main()
