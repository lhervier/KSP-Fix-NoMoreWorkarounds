"""What the scripts of "Integration: one pair of two undocked" share, on top of integration.py: the gestures, the readings,
the tables and the claims.

Played with this mod only. Two crafts, those of the issue 207 of KSP Community Fixes, 21 parts each, launched on the launch
pad: a rover under an arch, its four TR-2L wheels on the ground, held by two attachments. UndockBouncer: two pairs of docking
ports, one of them undocked by the action group 1. DecoupleBouncer: a decoupler, fired by the next stage, and a pair of ports.
Once one attachment lets go, the game docks the two vessels again through the pair left, and rebuilds every wheel: nothing
must jump.

Each craft is launched TRIALS times. What the scripts read, at every physics step (sample_members): the vertical speed, the
altitude and the parts of the craft; then the ports still docked and the vessels there are.
"""
import json
import os
import sys
import threading

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import integration as it  # noqa: E402
from integration import ksptest  # noqa: E402

PAGE = it.ONE_PAIR
# The scene, its craft, the gesture that lets one attachment go, and the parts of the craft.
SCENES = [("two pairs of ports", "UndockBouncer", ("action_group", {"group": 1}), 21),
          ("a decoupler and a pair of ports", "DecoupleBouncer", ("stage", {}), 21)]
TRIALS = 3
# The steps sampled, 50 a second of game time; the attachment is let go LET_GO_S seconds after the first.
STEPS, LET_GO_S = 400, 0.6
READS = [("vertical", "verticalSpeed"), ("altitude", "altitude"), ("parts", "parts.Count")]


# --- Playing -----------------------------------------------------------------------------------------------------

def sample(ksp, gesture):
    """Samples the craft at every physics step, and lets one of its attachments go meanwhile."""
    path = os.path.join(ksp, it.SAMPLES_FILE)
    reads = [dict(type="FlightGlobals", member="ActiveVessel." + member, label=name) for name, member in READS]
    failed = []

    def work():
        try:
            ksptest.call("sample_members", reads=reads, every="physics", frames=STEPS, seconds=60, path=path)
        except Exception as e:  # noqa: BLE001 -- raised again in the main thread
            failed.append(e)

    thread = threading.Thread(target=work)
    thread.start()
    try:
        ksptest.wait(LET_GO_S)
        tool, args = gesture
        ksptest.read(tool, **args)
    finally:
        thread.join()
    if failed:
        raise failed[0]
    with open(path, encoding="utf-8") as f:
        table = json.load(f)
    os.remove(path)
    ksptest.entry("samples", {"columns": table["columns"], "rows": table["rows"]})


def run_main(description):
    """The main of run.py. Each flight is reverted to the editor: nothing of it is left on the launch pad for the next."""
    options = it.GROUP.run_arguments(description, PAGE).parse_args()
    ksp = ksptest.begin(options)
    ksptest.open_game(it.GROUP.folder(options))
    for scene, craft, gesture, _ in SCENES:
        for trial in range(1, TRIALS + 1):
            ksptest.section("%s, trial %d" % (scene, trial))
            ksptest.read("launch_vessel", craft="VAB/%s.craft" % craft, site="LaunchPad")
            ksptest.hide_diag_windows()
            ksptest.wait_for_rest(speed=0.02, hold=3, least=5, most=60)
            sample(ksp, gesture)
            ksptest.entry("end", {"docked": sum(p["state"].startswith("Docked")
                                                for p in ksptest.call("list_docking_ports")),
                                  "vessels": len(ksptest.call("list_vessels", loaded=True))})
            ksptest.call("revert_to_editor")
    ksptest.finish(options)


# --- Extracting --------------------------------------------------------------------------------------------------

def our_exceptions(log):
    """How many exceptions of a KSP.log have this mod in their stack, the indented lines below. Not every exception: KSP
    Community Fixes throws one per part, for a frame, at some launches (BlockMapViewPartClick)."""
    count, inside = 0, False
    for line in ksptest.log_lines(log, r"^"):
        if not line.startswith("\t"):
            inside = line.startswith("[EXC ")
        elif inside and "lhervier.ksp.nmw" in line:
            count, inside = count + 1, False
    return count


def extract_main():
    """The main of extract.py: argv is <raw log> <KSP.log>. Prints the table of the page, then what only validate.py
    reads."""
    raw, log = sys.argv[1], sys.argv[2]
    rows, sampled = [], []
    for title, entries in ksptest.parse_log(raw):
        found = {e["source"]: e["data"] for e in entries}
        if "samples" not in found or "end" not in found:
            continue
        columns = found["samples"]["columns"]
        vertical, altitude, parts = [[r[columns.index(name)] for r in found["samples"]["rows"]] for name, _ in READS]
        scene, _, trial = title.rpartition(", trial ")
        rows.append([scene, trial, "%.1f cm" % (100 * (max(altitude) - altitude[0])), "%.2f m/s" % max(vertical),
                     parts[-1], found["end"]["docked"], found["end"]["vessels"]])
        sampled.append([scene, trial, len(altitude)])
    print("## The craft, one attachment let go")
    print()
    print(ksptest.table(["held by", "trial", "rises by", "top speed upwards", "parts", "ports docked", "vessels"], rows))
    print()
    print("## Non-regression only")
    print()
    print("### Samples")
    print()
    print(ksptest.table(["held by", "trial", "samples"], sampled))
    print()
    print("### KSP.log")
    print()
    counts = [[name, len(ksptest.log_lines(log, pattern))] for name, pattern in it.LOG[:-1]]
    counts.append(["docked again", len(ksptest.log_lines(log, r"\] Docking to vessel "))])
    print(ksptest.table(["line", "count"], counts + [["exceptions of this mod", our_exceptions(log)]]))


# --- Validating --------------------------------------------------------------------------------------------------

def check(checks, tables, rise):
    """The claims of the page. rise: the most a craft may rise, in cm."""
    log = {r["line"]: r["count"] for r in it.rows_of(tables, "KSP.log")}
    flights = str(len(SCENES) * TRIALS)
    for line, wanted in (("Fixed Tuning on", "1"), ("initializing flight mode", flights), ("docked again", flights),
                         ("exploded", "0"), ("exceptions of this mod", "0")):
        checks.check("KSP.log: %s, %s time(s)" % (line, wanted), log.get(line) == wanted, detail=str(log.get(line)))
    rows, sampled = it.rows_of(tables, "The craft, one attachment let go"), it.rows_of(tables, "Samples")
    for scene, _, _, parts in SCENES:
        mine = [r for r in rows if r["held by"] == scene]
        counts = [r["samples"] for r in sampled if r["held by"] == scene]
        checks.check("%s: %d trials, %d steps each" % (scene, TRIALS, STEPS), counts == [str(STEPS)] * TRIALS,
                     detail=", ".join(counts))
        rises = [it.first(r["rises by"]) for r in mine]
        checks.check("%s: it does not jump: it rises by less than %g cm" % (scene, rise),
                     len(mine) == TRIALS and all(r is not None and r < rise for r in rises),
                     detail=", ".join(r["rises by"] for r in mine))
        checks.check("%s: one vessel, its %d parts, held by the pair left" % (scene, parts),
                     len(mine) == TRIALS and all((r["parts"], r["ports docked"], r["vessels"]) == (str(parts), "2", "1")
                                                 for r in mine),
                     detail="; ".join("%s, %s, %s" % (r["parts"], r["ports docked"], r["vessels"]) for r in mine))


def validate_main(description, rise):
    """The main of validate.py: argv is <Markdown of extract.py> --install fix."""
    import argparse
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument("markdown", help="what extract.py wrote")
    parser.add_argument("--install", required=True, choices=sorted(it.SAVES[PAGE]))
    options = parser.parse_args()
    checks = ksptest.Checks()
    check(checks, it.read_markdown(options.markdown), rise)
    checks.exit()
