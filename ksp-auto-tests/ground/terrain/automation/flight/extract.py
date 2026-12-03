"""Extracts the results of "Checking the ground: in flight" from the raw log of run.py and the KSP.log of its session,
as Markdown.

    python extract.py ../../checking/flight/flight-kerbin-stock.txt ../../checking/flight/flight-kerbin-stock.log.gz > out.md

First the tables the page shows: the flight (its Logs, how high and fast it went, how often the world moved, the
body and the step of a float there), then the quads of the highest level, the four measures of quads.py in
millimetres. Then a section the page does not show, for the non-regression tests only (validate.py reads both): what
KSP.log says of this mod, and each Log. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import terrain  # noqa: E402
from terrain import ksptest  # noqa: E402

# What this mod writes in KSP.log for the terrain, beyond the line it is installed: its warnings and errors, Unity's
# [WRN] and [ERR], and the warning of a correction refused, once per body.
TERRAIN_WARNING = r"^\[WRN [^\]]*\] \[NMW/Terrain\]"
TERRAIN_ERROR = r"^\[(ERR|EXC) [^\]]*\] \[NMW/Terrain\]"
TERRAIN_REFUSED = r"\[NMW/Terrain\] .*a correction of .* is more than"

MEASURES = [
    ("the same quad, from one *Log* to the next, under 100 m/s", "sameQuadUnder100"),
    ("the same quad, from one *Log* to the next, over 100 m/s", "sameQuadOver100"),
    ("the step between siblings", "siblingSteps"),
    ("the step between cousins both there from the first *Log*, built as the scene opened", "cousinStepsFromFirstLog"),
    ("the step between cousins, one at least built during the flight", "cousinStepsBuiltInFlight"),
]


def read(raw):
    """The Log entries, the end of the flight and the analysis of a raw log of run.py."""
    logs, end, analysis = [], None, None
    for _, entries in ksptest.parse_log(raw):
        for e in entries:
            if e["source"] == "log":
                logs.append(e["data"])
            elif e["source"] == "end":
                end = e["data"]
            elif e["source"] == "analysis":
                analysis = e["data"]
    return logs, end, analysis


def ended(end):
    if end is None:
        return "none"
    if end.get("timeout"):
        return "still flying after %.0f s" % end["timeout"]
    if end.get("vessel") is None:
        return "no active vessel"
    situation = end.get("situation") or "none"
    return situation + ", destroyed" if end.get("destroyed") else situation


def main(raw, log):
    logs, end, analysis = read(raw)
    rows = analysis["logs"] if analysis else []
    after = rows[1:]
    shifted = next((r for r in after if r["originShifts"] > 1), None)
    radius = analysis["radiusM"] if analysis else None
    step = terrain.float_step_mm(radius * 1000.0) if radius else None

    def m(v, unit):
        return "none" if v is None else "%s %s" % (format(v, ",.0f"), unit)

    print("## The flight")
    print()
    print(ksptest.table(["what", "value"], [
        ["Logs", len(rows)],
        ["game time, first to last *Log*", m(rows[-1]["ut"] - rows[0]["ut"] if rows else None, "s")],
        ["highest altitude", m(max([r["altitude"] for r in rows if r["altitude"] is not None] or [None]), "m")],
        ["highest speed", m(max([r["surfaceSpeed"] for r in rows if r["surfaceSpeed"] is not None] or [None]), "m/s")],
        ["altitude at the last *Log*", m(rows[-1]["altitude"] if rows else None, "m")],
        ["how it ended", ended(end)],
        ["origin shifts, at the first *Log*", rows[0]["originShifts"] if rows else "none"],
        ["origin shifts, after the first *Log*", format(sum(r["originShifts"] for r in after), ",")],
        ["origin shifts, after the first *Log*, under 100 m/s",
         sum(r["originShifts"] for r in after if r["surfaceSpeed"] is not None and r["surfaceSpeed"] < 100)],
        ["speed at the first *Log* after more than one shift", m(shifted and shifted["surfaceSpeed"], "m/s")],
        ["body", rows[0]["body"] if rows else "none"],
        ["distance to the centre", "%s km" % format(radius / 1000.0, ",.1f") if radius else "none"],
        ["float step there", "%.3g mm" % step if step else "none"],
        ["highest level", analysis["highestLevel"] if analysis else "none"],
        ["quads of the highest level", analysis["quadsOfHighestLevel"] if analysis else "none"]]))
    print()

    print("## The quads (mm)")
    print()
    table = []
    for label, key in MEASURES:
        s = analysis and analysis.get(key)
        table.append([label] + (["0", "none", "none", "none"] if not s else
                                [format(s["count"], ","), "%.3f" % s["median"], "%.3f" % s["p90"], "%.3f" % s["max"]]))
    print(ksptest.table(["measure", "pairs", "median", "90th percentile", "largest"], table))
    print()

    print("## Non-regression only")
    print()
    print("### KSP.log")
    print()
    print(ksptest.table(["line", "count"], [
        ["Terrain installed", len(ksptest.log_lines(log, terrain.TERRAIN_INSTALLED))],
        ["Terrain warnings", len(ksptest.log_lines(log, TERRAIN_WARNING))],
        ["Terrain errors", len(ksptest.log_lines(log, TERRAIN_ERROR))],
        ["corrections refused", len(ksptest.log_lines(log, TERRAIN_REFUSED))]]))
    print()
    print("### Logs")
    print()
    situations = {l["log"]: l.get("situation") for l in logs}
    print(ksptest.table(["Log", "situation", "altitude (m)", "speed (m/s)", "origin shifts", "quads"], [
        [r["log"], situations.get(r["log"]) or "none", m(r["altitude"], "").strip(),
         m(r["surfaceSpeed"], "").strip(), r["originShifts"], r["quads"]] for r in rows]))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
