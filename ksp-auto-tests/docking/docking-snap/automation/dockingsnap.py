"""What the scripts of "Checking autostruts across the ports" share, on top of ksptest.py: the installs, the game and its
saves, the protocol, and the tables of its page.

Two installs, one game: stock (without this mod) and fix (with it, as installed), both playing the sandbox game
docking-snap. This mod is checked whole: no install turns one of its fixes off.

The saves hold a station in orbit around the Mun and a lander about 70 cm from one of its ports, coming at 5 cm/s: the
lander docks a few seconds after the load. They differ by the autostrut mode of the lander's parts that have one:
heaviest part, root, grandparent. A fourth save holds the two already docked in place by this mod, the alignment
30 % through its course, the lander's parts on heaviest part.

What is read is what a player sees: the state of the ports and the window of the lander's port (the switch Align ports
and the share aligned), the autostruts as Show Autostruts of the Alt+F12 menu draws them (list_autostruts), and the
lines this mod writes in KSP.log. Only the non-regression tests also read how far apart the two ports' docking nodes
stand (list_docking_ports), to tell a lander that comes in steadily from one that jumps.

A script of a page, in a folder of automation/, imports it from there:

    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
    import dockingsnap
    from dockingsnap import ksptest
"""
import os
import re
import sys
import time

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
import ksptest  # noqa: E402

AUTOMATION = os.path.dirname(os.path.abspath(__file__))
CHECKING = os.path.join(os.path.dirname(AUTOMATION), "checking")
INSTALLS = {"stock": "mods-stock.txt", "fix": "mods-fix.txt"}
GAME = "docking-snap"

# The page "Autostruts across the ports", and its four saves: the case and its save, in the order they are played.
AUTOSTRUTS = "autostruts"
CASES = [("heaviest", "docking-snap-heaviest-mun"), ("root", "docking-snap-root-mun"),
         ("grandparent", "docking-snap-grandparent-mun"), ("aligning", "docking-snap-aligning-mun")]
# The case loaded docked in place, the alignment begun: this mod's alone.
ALIGNING = "aligning"

STATION = "Station Mu"
LANDER = "Mu Att. X2"
# The lander's port that docks (the docker), and the station's port it docks to: their ids in every save.
LANDER_PORT = 4164927613
STATION_PORT = 1768768252

PROVIDED = {GAME: [os.path.join(CHECKING, AUTOSTRUTS, save + ".sfs.zip") for _, save in CASES]}
SAVES = {AUTOSTRUTS: {"stock": [s for c, s in CASES if c != ALIGNING], "fix": [s for _, s in CASES]}}

GROUP = ksptest.Group(AUTOMATION, INSTALLS, PROVIDED, SAVES, name=GAME)

# How long the lander may take to dock after the load, and the alignment to end, in seconds.
DOCK_WITHIN = 60
ALIGN_WITHIN = 60
# How often the alignment is read, in seconds.
EVERY = 0.5

# --- Playing -----------------------------------------------------------------------------------------------------


def lander_port():
    """The lander's port as list_docking_ports gives it, among the station's ports; None while the lander is a vessel of
    its own."""
    for port in ksptest.call("list_docking_ports", vessel=STATION):
        if port["id"] == LANDER_PORT:
            return port
    return None


def wait_for_docking():
    """Waits until the lander's port is docked to the station, as a player watches it come in. Writes the ports and the
    autostruts once docked; raises when it has not docked within DOCK_WITHIN seconds."""
    began = time.time()
    while time.time() - began < DOCK_WITHIN:
        port = lander_port()
        if port and port["state"].startswith("Docked"):
            # The game builds the autostruts again a physics step after the docking.
            ksptest.wait(2)
            ksptest.entry("docked", {"seconds": round(time.time() - began, 1)})
            ksptest.read("list_docking_ports", vessel=STATION)
            ksptest.read("list_autostruts", vessel=STATION)
            return
        ksptest.wait(1)
    raise SystemExit("the lander has not docked within %d s" % DOCK_WITHIN)


def port_window():
    """The window of the lander's port, as read_part_menus gives it; None when it is not open."""
    for window in ksptest.call("read_part_menus"):
        if window["part"] == LANDER_PORT:
            return window
    return None


def item(window, name):
    """An item of a window by the name of its field; None when the window does not show it."""
    for i in (window or {}).get("items", []):
        if i.get("name") == name:
            return i
    return None


def align():
    """What the protocol asks a player once docked: open the window of the lander's port, turn Align ports on, and watch
    the window until the switch is gone (the ports aligned) or turned off (the alignment stopped), reading it every
    EVERY seconds with the ports and, halfway through, the autostruts. Then the ports and the autostruts once more."""
    ksptest.read("part_menu", action="open", part=LANDER_PORT)
    if item(port_window(), "aligning") is None:
        ksptest.entry("align", {"shown": False})
        return
    ksptest.read("click_part_menu_field", part=LANDER_PORT, field="aligning")
    began, halfway = time.time(), False
    while time.time() - began < ALIGN_WITHIN:
        window = port_window()
        switch, shown = item(window, "aligning"), item(window, "shownProgress")
        ports = ksptest.call("list_docking_ports", vessel=STATION)
        gap = [p for p in ports if p["id"] == LANDER_PORT]
        ksptest.entry("reading", {"seconds": round(time.time() - began, 2),
                                  "switch": switch["value"] if switch else None,
                                  "shown": shown["text"] if shown else None,
                                  "nodeGapMm": gap[0].get("nodeGapMm") if gap else None})
        if switch is None:
            break
        if not switch["value"]:
            # At the end the switch turns off a frame before the window drops it: read again before calling it a
            # stop.
            ksptest.wait(1)
            again = item(port_window(), "aligning")
            ksptest.entry("reading", {"seconds": round(time.time() - began, 2),
                                      "switch": again["value"] if again else None,
                                      "shown": shown["text"] if shown else None,
                                      "nodeGapMm": gap[0].get("nodeGapMm") if gap else None})
            break
        if not halfway and shown and shown_percent(shown["text"]) >= 50:
            ksptest.read("list_autostruts", vessel=STATION)
            halfway = True
        ksptest.wait(EVERY)
    # The fix waits for the ports to settle, then builds the autostruts across them again a physics step later.
    ksptest.wait(3)
    ksptest.read("list_docking_ports", vessel=STATION)
    ksptest.read("list_autostruts", vessel=STATION)


def shown_percent(text):
    """The share an Alignment field shows, "Alignment: 42 %" → 42; None for another text."""
    match = re.search(r"(\d+)\s*%", text or "")
    return int(match.group(1)) if match else None


def play_autostruts(options):
    """Plays the protocol of "Autostruts across the ports": for each save of the install, loads it, reads the lander's
    parts while it is a vessel of its own, waits for it to dock, and with this mod aligns the ports. It never saves the
    game."""
    ksptest.begin(options)
    folder = GROUP.folder(options)
    ksptest.open_game(folder)
    saves = SAVES[AUTOSTRUTS][options.install]
    for case, save in CASES:
        if save not in saves:
            continue
        ksptest.section("%s: load" % case)
        ksptest.read("load_save", folder=folder, save=save)
        ksptest.read("set_camera", distance=25)
        if case != ALIGNING:
            ksptest.read("list_parts", vessel=LANDER)
            ksptest.section("%s: docking" % case)
            wait_for_docking()
        else:
            ksptest.read("list_docking_ports", vessel=STATION)
            ksptest.read("list_autostruts", vessel=STATION)
        if options.install == "fix":
            ksptest.section("%s: aligning" % case)
            align()
    ksptest.finish(options)


# --- Reading the raw log -------------------------------------------------------------------------------------------

def cases(raw):
    """The cases of a raw log: {case: {step: [entries]}}, the steps load, docking and aligning."""
    found = {}
    for title, entries in ksptest.parse_log(raw):
        if not title or ": " not in title:
            continue
        case, step = title.split(": ", 1)
        found.setdefault(case, {})[step] = entries
    return found


def last(entries, source):
    """The data of the last entry of a source among entries; None when there is none."""
    data = [e["data"] for e in entries or [] if e["source"] == source]
    return data[-1] if data else None


def lander_ids(found):
    """The ids of the lander's parts, read while it was a vessel of its own, in any case."""
    for steps in found.values():
        parts = last(steps.get("load"), "list_parts")
        if parts:
            return {p["id"] for p in parts}
    return set()


def across(struts, lander):
    """The parts whose autostruts go across the ports, from a reading of list_autostruts: one end on the lander, the
    other on the station. [(part title, mode, [titles it goes to])]."""
    found = []
    for s in struts or []:
        ends = [t for t in s["to"] if (t["id"] in lander) != (s["id"] in lander)]
        if ends:
            found.append((s["title"], s["mode"], [t["title"] for t in ends]))
    return found


def lander_struts(struts, lander):
    """How many of the lander's parts hold an autostruts, from a reading of list_autostruts."""
    return sum(1 for s in struts or [] if s["id"] in lander and s["to"])


def struts_at(steps, step, which):
    """A reading of list_autostruts in a step: the first (at the docking, or halfway through the alignment) or the
    last."""
    data = [e["data"] for e in steps.get(step) or [] if e["source"] == "list_autostruts"]
    if not data:
        return None
    return data[0] if which == "first" else data[-1]


def readings(steps):
    """The readings of the alignment: [(seconds, switch, shown, nodeGapMm)]."""
    return [(e["data"]["seconds"], e["data"]["switch"], e["data"]["shown"], e["data"]["nodeGapMm"])
            for e in steps.get("aligning") or [] if e["source"] == "reading"]


def port_state(steps, step):
    """The lander's port, as the last reading of list_docking_ports in a step gives it; None if not read."""
    for p in last(steps.get(step), "list_docking_ports") or []:
        if p["id"] == LANDER_PORT:
            return p
    return None


# What this mod writes in KSP.log for a docking in place, its end, and an alignment stopped.
DOCKED = r"\[NMW/DockingSnap\] .* docked in place, nothing moved: ports ([\d.]+) mm and ([\d.]+) degree\(s\) apart" \
         r"(?:, (\d+) % aligned)?"
ALIGNED = r"\[NMW/DockingSnap\] .*: ports aligned( \(not settled\))? after [\d.]+ s, ([\d.]+) mm and ([\d.]+) " \
          r"degree\(s\) from the docked pose, (\d+) part\(s\) with autostruts across the ports cycled"
STOPPED = r"\[NMW/DockingSnap\] .*: alignment stopped at"
WARNING = r"^\[(WRN|ERR|EXC) [^\]]*\] \[NMW/DockingSnap\]"


# --- Writing the tables --------------------------------------------------------------------------------------------

def case_order(found):
    return [c for c, _ in CASES if c in found]


def docking_table(found, lander, log):
    """The table of the dockings: the port's state once docked, the gap this mod logs, the window's switch, and the
    parts whose autostruts go across the ports."""
    docked = [re.search(DOCKED, l).groups() for l in ksptest.log_lines(log, DOCKED)]
    rows = []
    n = 0
    for case in case_order(found):
        steps = found[case]
        if case == ALIGNING:
            port = port_state(steps, "load")
            struts = struts_at(steps, "load", "last")
            logged = "saved, its course 30 % done"
        else:
            port = port_state(steps, "docking")
            struts = struts_at(steps, "docking", "first")
            logged = ("%s mm, %s°%s" % (docked[n][0], docked[n][1], ", %s %% aligned" % docked[n][2] if docked[n][2]
                                         else "")) if n < len(docked) else "none"
            n += 1
        rows.append([case, port["state"] if port else "not docked", logged,
                     len(across(struts, lander)), lander_struts(struts, lander)])
    return ksptest.table(["save", "lander's port", "docked in place (KSP.log)", "parts strutted across the ports",
                          "lander's parts with an autostrut"], rows)


def across_table(found, lander):
    """The autostruts that go across the ports once docked: which part, its mode, where it goes."""
    rows = []
    for case in case_order(found):
        steps = found[case]
        struts = struts_at(steps, "load" if case == ALIGNING else "docking", "last" if case == ALIGNING else "first")
        for title, mode, ends in across(struts, lander):
            rows.append([case, title, mode, ", ".join(ends)])
    return ksptest.table(["save", "part", "mode", "goes to"], rows or [["none", "", "", ""]])


def alignment_table(found, lander, log):
    """The table of the alignments: the share shown at the first and last readings, how it ended, the autostruts across
    the ports halfway through and at the end, and what this mod logs at the end."""
    aligned = [re.search(ALIGNED, l).groups() for l in ksptest.log_lines(log, ALIGNED)]
    rows = []
    for n, case in enumerate(case_order(found)):
        steps = found[case]
        read = readings(steps)
        if not read:
            rows.append([case, "none", "none", "not aligned", "none", "none", "none"])
            continue
        first, end = read[0], read[-1]
        ended = "switch gone: aligned" if end[1] is None else ("switch off: stopped" if not end[1] else "still on")
        halfway = struts_at(steps, "aligning", "first")
        after = struts_at(steps, "aligning", "last")
        line = aligned[n] if n < len(aligned) else None
        logged = "none" if line is None else "%s mm, %s°, %s cycled%s" % (line[1], line[2], line[3],
                                                                           " (not settled)" if line[0] else "")
        rows.append([case, first[2] or "none", read[-2][2] if len(read) > 1 else "none", ended,
                     len(across(halfway, lander)) if halfway is not None and halfway is not after else "none",
                     len(across(after, lander)), logged])
    return ksptest.table(["save", "first shown", "last shown", "end", "parts strutted across, halfway",
                          "parts strutted across, at the end", "ports aligned (KSP.log)"], rows)


def versions_table(log):
    names = ["KSPFixNoMoreWorkarounds", "KSPUtilMCPServer"]
    found = ksptest.log_versions(log, names)
    return ksptest.table(["assembly", "version"], [[n, v or "none"] for n, v in found.items()])


def non_regression_tail(found, log):
    """The section for the non-regression tests only: the gap between the docking nodes over each alignment, its
    largest step from one reading to the next, KSP.log and the versions."""
    print("## Non-regression only")
    print()
    print("### Gap between the ports")
    print()
    rows = []
    for case in case_order(found):
        steps = found[case]
        docked = port_state(steps, "load" if case == ALIGNING else "docking")
        gaps = [g for _, _, _, g in readings(steps) if g is not None]
        end = port_state(steps, "aligning")
        steps_mm = [a - b for a, b in zip(gaps, gaps[1:])]
        rows.append([case, fmt(docked.get("nodeGapMm") if docked else None),
                     fmt(max(steps_mm)) if steps_mm else "none", fmt(end.get("nodeGapMm") if end else None)])
    print(ksptest.table(["save", "once docked (mm)", "largest closing step between two readings (mm)",
                         "at the end (mm)"], rows))
    print()
    print("### KSP.log")
    print()
    print(ksptest.table(["line", "count"], [
        ["docked in place", len(ksptest.log_lines(log, DOCKED))],
        ["ports aligned", len(ksptest.log_lines(log, ALIGNED))],
        ["alignment stopped", len(ksptest.log_lines(log, STOPPED))],
        ["Docking Snap warnings and errors", len(ksptest.log_lines(log, WARNING))]]))
    print()
    print("### Versions")
    print()
    print(versions_table(log))


def fmt(v):
    return "none" if v is None else format(v, ",.1f")


# --- The page ------------------------------------------------------------------------------------------------------

def extract_autostruts(raw, log):
    """The page "Autostruts across the ports": the dockings and the autostruts across the ports, then the
    alignments."""
    found = cases(raw)
    lander = lander_ids(found)
    print("## The dockings")
    print()
    print(docking_table(found, lander, log))
    print()
    print("## Autostruts across the ports once docked")
    print()
    print(across_table(found, lander))
    print()
    print("## The alignments")
    print()
    print(alignment_table(found, lander, log))
    print()
    non_regression_tail(found, log)


def validate_autostruts(tables, install, checks):
    """The claims of "Autostruts across the ports", from the Markdown of its extraction."""
    fixed = install == "fix"
    log = {row["line"]: row["count"] for row in tables.get("KSP.log", [[]])[0]}
    checks.check("KSP.log: no warning or error of Docking Snap",
                 log.get("Docking Snap warnings and errors") == "0",
                 detail=log.get("Docking Snap warnings and errors", "not read"))
    docking = {r["save"]: r for r in tables.get("The dockings", [[]])[0]}
    played = [c for c, _ in CASES if fixed or c != ALIGNING]
    # The save loaded docked in place is played with this mod alone.
    checks.check("every save played: %s" % ", ".join(played), sorted(docking) == sorted(played), fix=fixed,
                 detail=", ".join(docking) or "none")
    checks.check("the lander docked in every save",
                 bool(docking) and all(r["lander's port"].startswith("Docked") for r in docking.values()),
                 detail="; ".join("%s: %s" % (c, r["lander's port"]) for c, r in docking.items()))
    docked_count = "3" if fixed else "0"
    checks.check("KSP.log: docked in place %s time(s)" % docked_count, log.get("docked in place") == docked_count,
                 fix=fixed, detail=log.get("docked in place", "not read"))
    gaps = tables.get("Gap between the ports", [[]])[0]
    gap = {r["save"]: r for r in gaps}
    for case in ("heaviest", "root", "grandparent"):
        row = docking.get(case, {})
        if not fixed:
            checks.check("%s: the lander's parts strutted across the ports once docked" % case,
                         (ksptest.number(row.get("parts strutted across the ports")) or 0) > 0,
                         detail=row.get("parts strutted across the ports", "none"))
            once = ksptest.number(gap.get(case, {}).get("once docked (mm)"))
            checks.check("%s: the ports snapped against each other at the docking, within 2 mm" % case,
                         once is not None and once <= 2.0, detail="%s mm" % gap.get(case, {}).get("once docked (mm)"))
        else:
            checks.check("%s: no autostrut across the ports once docked" % case,
                         row.get("parts strutted across the ports") == "0", fix=True,
                         detail=row.get("parts strutted across the ports", "none"))
            checks.check("%s: the lander's parts keep autostruts on their side" % case,
                         (ksptest.number(row.get("lander's parts with an autostrut")) or 0) > 0, fix=True,
                         detail=row.get("lander's parts with an autostrut", "none"))
    if not fixed:
        return
    checks.check("KSP.log: no alignment stopped", log.get("alignment stopped") == "0", fix=True,
                 detail=log.get("alignment stopped", "not read"))
    checks.check("KSP.log: ports aligned 4 time(s)", log.get("ports aligned") == "4", fix=True,
                 detail=log.get("ports aligned", "not read"))
    alignments = {r["save"]: r for r in tables.get("The alignments", [[]])[0]}
    for case in played:
        row = alignments.get(case, {})
        checks.check("%s: aligned to the end, the switch gone by itself" % case,
                     row.get("end") == "switch gone: aligned", fix=True, detail=row.get("end", "none"))
        checks.check("%s: no autostrut across the ports halfway through" % case,
                     row.get("parts strutted across, halfway") == "0", fix=True,
                     detail=row.get("parts strutted across, halfway", "none"))
        steps = ksptest.number(gap.get(case, {}).get("largest closing step between two readings (mm)"))
        once = ksptest.number(gap.get(case, {}).get("once docked (mm)"))
        checks.check("%s: the ports closed in steps of a third of the gap at most, no jump" % case,
                     steps is not None and once is not None and steps <= once / 3.0, fix=True,
                     detail="largest step %s mm of %s mm" % (gap.get(case, {}).get(
                         "largest closing step between two readings (mm)"), gap.get(case, {}).get("once docked (mm)")))
        end = ksptest.number(gap.get(case, {}).get("at the end (mm)"))
        checks.check("%s: the ports within 2 mm at the end" % case, end is not None and end <= 2.0, fix=True,
                     detail="%s mm" % gap.get(case, {}).get("at the end (mm)"))
    for case in ("heaviest", "root", "grandparent"):
        logged = re.search(r"(\d+) % aligned", docking.get(case, {}).get("docked in place (KSP.log)", ""))
        first = re.search(r"(\d+) %", alignments.get(case, {}).get("first shown", ""))
        checks.check("%s: the window starts at the alignment of the capture, within 3 %%" % case,
                     bool(logged and first) and abs(int(logged.group(1)) - int(first.group(1))) <= 3, fix=True,
                     detail="captured %s %%, first shown %s" % (logged.group(1) if logged else "none",
                                                                alignments.get(case, {}).get("first shown", "none")))
    heaviest = alignments.get("heaviest", {})
    checks.check("heaviest: the autostruts across the ports back at the end",
                 (ksptest.number(heaviest.get("parts strutted across, at the end")) or 0) > 0, fix=True,
                 detail=heaviest.get("parts strutted across, at the end", "none"))
