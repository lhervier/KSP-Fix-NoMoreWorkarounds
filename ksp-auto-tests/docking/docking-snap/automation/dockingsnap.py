"""What the scripts of the pages of Docking Snap share, on top of ksptest.py: the installs, the game and its saves, the
protocols, and the tables of the pages.

Two installs, one game: stock (without this mod) and fix (with it, as installed), both playing the sandbox game
docking-snap. This mod is checked whole: no install turns one of its fixes off.

The saves hold a station in orbit around the Mun and a lander about 70 cm from one of its ports, coming at 5 cm/s: the
lander docks a few seconds after the load. They differ by the autostrut mode of the lander's parts that have one:
heaviest part, root, grandparent. A fourth save holds the two already docked in place by this mod, the alignment
30 % through its course, the lander's parts on heaviest part. The page auto-align plays the first one again, and a rover
of 1.17 t on the runway, driven at 0.8 m/s against the port of a base standing on girders, 11 m ahead. The page
several-pairs has four saves of its own: two modules of a base, 20 t each, that face each other with two or three ports.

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
import threading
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

# The page "Ports that align by themselves": the lander, and a rover driven to a base.
AUTO = "auto-align"
ORBIT, ROVER = "lander in orbit", "rover on the runway"
ROVER_SAVE = "docking-snap-rover-runway"
AUTO_CASES = [(ORBIT, "docking-snap-heaviest-mun"), (ROVER, ROVER_SAVE)]
# The rover's port, among those of the rover; how it is driven.
ROVER_PORT = 4200003
ROVER_SPEED, ROVER_DISTANCE = 0.8, 20
CAMERA = 25

# The page "Several pairs of ports at once": two modules of a base, docked by every pair of ports they face each other with.
PAIRS = "several-pairs"
UNMATCHED = "two pairs, one 30 mm off, in orbit"
PAIR_CASES = [("two pairs, on the runway", "docking-snap-two-pairs-runway"),
              ("three pairs, on the runway", "docking-snap-three-pairs-runway"),
              ("two pairs, in orbit", "docking-snap-two-pairs-orbit"), (UNMATCHED, "docking-snap-unmatched-orbit")]
MODULE_SPEED, MODULE_DISTANCE = 0.5, 5

STATION = "Station Mu"
LANDER = "Mu Att. X2"
# The lander's port that docks (the docker), and the station's port it docks to: their ids in every save.
LANDER_PORT = 4164927613
STATION_PORT = 1768768252

PROVIDED = {GAME: [os.path.join(CHECKING, AUTOSTRUTS, save + ".sfs.zip") for _, save in CASES]
            + [os.path.join(CHECKING, AUTO, ROVER_SAVE + ".sfs.zip")]
            + [os.path.join(CHECKING, PAIRS, save + ".sfs.zip") for _, save in PAIR_CASES]}
SAVES = {AUTOSTRUTS: {"stock": [s for c, s in CASES if c != ALIGNING], "fix": [s for _, s in CASES]},
         AUTO: {install: [s for _, s in AUTO_CASES] for install in INSTALLS},
         PAIRS: {install: [s for _, s in PAIR_CASES] for install in INSTALLS}}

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


def port_window(port=LANDER_PORT):
    """The window of a port, the lander's by default, as read_part_menus gives it; None when it is not open."""
    for window in ksptest.call("read_part_menus"):
        if window["part"] == port:
            return window
    return None


def item(window, name):
    """An item of a window by the name of its field; None when the window does not show it."""
    for i in (window or {}).get("items", []):
        if i.get("name") == name:
            return i
    return None


def set_manual():
    """The lander's port set to manual in its window: the page aligns the ports by hand. The game refuses clicks for a
    few seconds after a load, about as long as the lander takes to dock; the ports then wait up to 3 s before they
    align, and a port set to manual meanwhile stops them."""
    for _ in range(20):
        try:
            ksptest.call("part_menu", action="open", part=LANDER_PORT)
            ksptest.read("click_part_menu_field", part=LANDER_PORT, field="autoAlign")
            return
        except RuntimeError as e:
            refused = e
            ksptest.wait(0.5)
    raise SystemExit("the lander's port could not be set to manual: %s" % refused)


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
            # Before the window: the lander may dock while the game still refuses clicks.
            ksptest.read("list_parts", vessel=LANDER)
            if options.install == "fix":
                set_manual()
            ksptest.section("%s: docking" % case)
            wait_for_docking()
        else:
            ksptest.read("list_docking_ports", vessel=STATION)
            ksptest.read("list_autostruts", vessel=STATION)
        if options.install == "fix":
            ksptest.section("%s: aligning" % case)
            align()
    ksptest.finish(options)


def read_auto(case, port, began):
    """One reading of a docking that nobody touches: the gap between the nodes, what the port's window would show (the
    switch Align ports, None once gone, and the share aligned: the server opens no window during a drive), the camera,
    and the speed of the craft up or down."""
    ports = ksptest.call("list_docking_ports", **({"vessel": STATION} if case == ORBIT else {}))
    found = next((p for p in ports if p["id"] == port), None)
    try:
        snap = ksptest.call("get_member", type="ModuleDockingSnap", match="part.persistentId=%d" % port,
                            members=["active", "aligning", "shownProgress"])["values"]
    except RuntimeError:
        snap = {}  # Without this mod, no such module.
    switch = snap.get("aligning") if snap.get("active") else None
    camera = ksptest.call("get_member", type="FlightCamera", members=["distance", "targetMode"])["values"]
    vertical = ksptest.call("get_member", type="FlightGlobals", member="ActiveVessel.verticalSpeed")["value"]
    ksptest.entry("reading", {"seconds": round(time.time() - began, 2), "state": found["state"] if found else None,
                              "nodeGapMm": found.get("nodeGapMm") if found else None,
                              "switch": switch, "shown": snap.get("shownProgress"), "camera": camera["distance"],
                              "target": camera["targetMode"], "vertical": vertical})
    return switch


def drive_rover(heading, ended, speed=ROVER_SPEED, distance=ROVER_DISTANCE):
    """Drives the rover straight ahead until it stalls against the base, or the docking makes another craft active."""
    try:
        ksptest.call("drive", heading=heading, speed=speed, distance=distance)
        ended.append("stalled or done")
    except Exception as e:  # noqa: BLE001 -- told in the raw log by the main thread
        ended.append(str(e))


def play_auto(options):
    """Plays the protocol of "Ports that align by themselves": the lander left to dock, then the rover driven to its base.
    Once docked, nothing is touched, and the rover's brakes stay off: the ports are read every EVERY seconds until 5 s
    after their switch is gone, the camera back. It never saves the game."""
    ksptest.begin(options)
    folder = GROUP.folder(options)
    ksptest.open_game(folder)
    for case, save in AUTO_CASES:
        port = LANDER_PORT if case == ORBIT else ROVER_PORT
        ksptest.section("%s: docking" % case)
        ksptest.read("load_save", folder=folder, save=save)
        ksptest.read("set_camera", distance=CAMERA)
        thread, ended = None, []
        if case == ROVER:
            heading = ksptest.call("get_state")["vessel"]["roverHeading"]
            thread = threading.Thread(target=drive_rover, args=(heading, ended), daemon=True)
            thread.start()
        began = time.time()
        while True:
            found = next((p for p in ksptest.call("list_docking_ports", **({"vessel": STATION} if case == ORBIT else {}))
                          if p["id"] == port), None)
            if found and found["state"].startswith("Docked"):
                break
            if time.time() - began > DOCK_WITHIN:
                raise SystemExit("%s: not docked within %d s" % (case, DOCK_WITHIN))
            time.sleep(0.3)
        began = time.time()
        gone = None
        while time.time() - began < ALIGN_WITHIN:
            switch = read_auto(case, port, began)
            gone = None if switch is not None else gone or time.time()
            # The camera stays a moment on the aligned ports, then takes a moment to go back.
            if gone and time.time() - gone > 5:
                break
            time.sleep(EVERY)
        if thread:
            # Not before: stopping the drive puts the brakes on, and a braked rover does not follow its port.
            if not ended:
                ksptest.call("stop_drive")
            thread.join(30)
            ksptest.note("drive ended: %s" % (ended[0] if ended else "still running"))
    ksptest.finish(options)


def docked_pairs():
    """The pairs of ports docked within the active vessel, the one that carries the hierarchy first: [(ports of the pair,
    whether it is the first, the gap in mm)]. The game calls a port of each other pair "Docked (same vessel)"."""
    ports = {p["id"]: p for p in ksptest.call("list_docking_ports") if p["state"].startswith("Docked")}
    pairs = {}
    for p in ports.values():
        other = ports.get(p["dockedTo"])
        if other:
            first = "same vessel" not in p["state"] and "same vessel" not in other["state"]
            pairs[tuple(sorted((p["id"], other["id"])))] = (first, p["nodeGapMm"])
    return sorted(((ids, first, gap) for ids, (first, gap) in pairs.items()), key=lambda q: (not q[1], q[0]))


def watch_pairs():
    """Reads the gap of every pair every EVERY seconds, until 3 s after the switch of the first one is gone."""
    began, gone = time.time(), None
    while time.time() - began < ALIGN_WITHIN:
        pairs = docked_pairs()
        active = None
        if pairs and pairs[0][1]:
            try:
                active = ksptest.call("get_member", type="ModuleDockingSnap", member="active",
                                      match="part.persistentId=%d" % pairs[0][0][0])["value"]
            except RuntimeError:
                pass  # Without this mod, no such module.
        ksptest.entry("pairs", {"seconds": round(time.time() - began, 2), "switch": bool(active),
                                "pairs": [{"ports": ids, "first": first, "mm": gap} for ids, first, gap in pairs]})
        gone = None if active else gone or time.time()
        if gone and time.time() - gone > 3:
            return
        time.sleep(EVERY)


def undock_first():
    """Undocks the pair that carries the hierarchy, in the window of its port, as a player does."""
    port = next(p["id"] for p in ksptest.call("list_docking_ports")
                if p["offersUndock"] and "same vessel" not in p["state"])
    ksptest.call("part_menu", action="open", part=port)
    ksptest.wait(0.5)
    ksptest.read("press_part_button", part=port, button="Undock")
    ksptest.wait(1)


def play_pairs(options):
    """Plays the protocol of "Several pairs of ports at once": one module driven to the other on the runway, or drifting to
    it in orbit, then nothing touched; in the last scene, the first pair undocked at the end. It never saves the game."""
    ksptest.begin(options)
    folder = GROUP.folder(options)
    ksptest.open_game(folder)
    for case, save in PAIR_CASES:
        ksptest.section("%s: docking" % case)
        ksptest.read("load_save", folder=folder, save=save)
        ksptest.read("set_camera", distance=CAMERA)
        thread, ended = None, []
        if save.endswith("runway"):
            heading = ksptest.call("get_state")["vessel"]["roverHeading"]
            thread = threading.Thread(target=drive_rover, daemon=True,
                                      args=(heading, ended, MODULE_SPEED, MODULE_DISTANCE))
            thread.start()
        began = time.time()
        while len(docked_pairs()) < (3 if "three" in save else 2):
            if time.time() - began > DOCK_WITHIN:
                raise SystemExit("%s: not docked by every pair within %d s" % (case, DOCK_WITHIN))
            time.sleep(0.2)
        watch_pairs()
        if thread:
            if not ended:
                ksptest.call("stop_drive")
            thread.join(30)
            ksptest.note("drive ended: %s" % (ended[0] if ended else "still running"))
        if case == UNMATCHED:
            ksptest.section("%s: first pair undocked" % case)
            undock_first()
            watch_pairs()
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
STARTED = r"\[NMW/DockingSnap\] .*: alignment started by itself, ([\d.]+) s after the docking"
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


# --- The page "Ports that align by themselves" ----------------------------------------------------------------------

def extract_auto(raw, log):
    """The page "Ports that align by themselves": what became of the ports, then of the camera."""
    found = cases(raw)
    # One line of each kind per case, in the order they are played.
    docked = [re.search(DOCKED, l).groups() for l in ksptest.log_lines(log, DOCKED)]
    started = [re.search(STARTED, l).group(1) for l in ksptest.log_lines(log, STARTED)]
    ports, camera = [], []
    for n, (case, _) in enumerate(AUTO_CASES):
        read = [e["data"] for e in found.get(case, {}).get("docking") or [] if e["source"] == "reading"]
        if not read:
            continue
        aligning = [r for r in read if r["switch"] is not None]
        ports.append([case, fmt(read[0]["nodeGapMm"]),
                      "%s %%" % docked[n][2] if n < len(docked) else "none",
                      "%s s" % started[n] if n < len(started) else "none",
                      "no switch" if not aligning else "aligned" if read[-1]["switch"] is None else "not aligned",
                      "%.0f s" % next(r["seconds"] for r in read if r["seconds"] > aligning[-1]["seconds"])
                      if aligning and read[-1]["switch"] is None else "none",
                      fmt(read[-1]["nodeGapMm"]), "%.3f m/s" % max(abs(r["vertical"]) for r in read)])
        nearest = min(read, key=lambda r: r["camera"])
        camera.append([case, "%.1f m" % nearest["camera"], nearest["target"], "%.1f m" % read[-1]["camera"],
                       read[-1]["target"]])
    print("## The ports")
    print()
    print(ksptest.table(["scene", "gap once docked (mm)", "aligned at the capture (KSP.log)", "started after (KSP.log)",
                         "end", "aligned after", "gap at the end (mm)", "top vertical speed"], ports))
    print()
    print("## The camera")
    print()
    print(ksptest.table(["scene", "nearest", "aimed at, then", "at the end", "aimed at, at the end"], camera))
    print()
    print("## Non-regression only")
    print()
    print("### KSP.log")
    print()
    print(ksptest.table(["line", "count"], [
        ["ports aligned", len(ksptest.log_lines(log, ALIGNED))],
        ["alignment stopped", len(ksptest.log_lines(log, STOPPED))],
        ["Docking Snap warnings and errors", len(ksptest.log_lines(log, WARNING))]]))
    print()
    print("### Versions")
    print()
    print(versions_table(log))


def first_number(cell):
    """The number a cell starts with, "5.2 m" → 5.2; None when it has none."""
    match = re.match(r"-?[\d.]+", cell or "")
    return float(match.group(0)) if match else None


def validate_auto(tables, install, checks):
    """The claims of "Ports that align by themselves", from the Markdown of its extraction."""
    fixed = install == "fix"
    log = {row["line"]: row["count"] for row in tables.get("KSP.log", [[]])[0]}
    checks.check("KSP.log: no warning or error of Docking Snap", log.get("Docking Snap warnings and errors") == "0",
                 detail=log.get("Docking Snap warnings and errors", "not read"))
    ports = {r["scene"]: r for r in tables.get("The ports", [[]])[0]}
    camera = {r["scene"]: r for r in tables.get("The camera", [[]])[0]}
    checks.check("both scenes docked", sorted(ports) == sorted(c for c, _ in AUTO_CASES), detail=", ".join(ports))
    if fixed:
        checks.check("KSP.log: no alignment stopped", log.get("alignment stopped") == "0", fix=True,
                     detail=log.get("alignment stopped", "not read"))
    for case, _ in AUTO_CASES:
        row, view = ports.get(case, {}), camera.get(case, {})
        once = ksptest.number(row.get("gap once docked (mm)"))
        if not fixed:
            # The rover's ports are pulled apart again at once: nothing to claim of their gap.
            if case == ORBIT:
                checks.check("%s: the ports snapped together at the docking, within 2 mm" % case,
                         once is not None and once <= 2.0, detail="%s mm" % row.get("gap once docked (mm)"))
            continue
        checks.check("%s: docked where it stands, over 10 mm apart" % case, once is not None and once > 10.0, fix=True,
                     detail="%s mm" % row.get("gap once docked (mm)"))
        checks.check("%s: aligned by itself, to the end" % case,
                     row.get("started after (KSP.log)", "none") != "none" and row.get("end") == "aligned", fix=True,
                     detail="started after %s, %s" % (row.get("started after (KSP.log)"), row.get("end")))
        end = ksptest.number(row.get("gap at the end (mm)"))
        checks.check("%s: the ports within 5 mm at the end" % case, end is not None and end <= 5.0, fix=True,
                     detail="%s mm" % row.get("gap at the end (mm)"))
        near, back = first_number(view.get("nearest")), first_number(view.get("at the end"))
        checks.check("%s: the camera closed in on the ports, under 8 m" % case,
                     near is not None and near < 8 and view.get("aimed at, then") == "Part", fix=True,
                     detail="%s, %s" % (view.get("nearest"), view.get("aimed at, then")))
        checks.check("%s: the camera back on the vessel, at %d m or more" % (case, CAMERA),
                     back is not None and back >= CAMERA - 0.1 and view.get("aimed at, at the end") == "Vessel", fix=True,
                     detail="%s, %s" % (view.get("at the end"), view.get("aimed at, at the end")))
    if fixed:
        thrown = first_number(ports.get(ROVER, {}).get("top vertical speed"))
        checks.check("%s: not thrown, under 0.1 m/s up or down" % ROVER, thrown is not None and thrown < 0.1, fix=True,
                     detail=ports.get(ROVER, {}).get("top vertical speed", "none"))


# --- The page "Several pairs of ports at once" -----------------------------------------------------------------------

def extract_pairs(raw, log):
    """The page "Several pairs of ports at once": the gap of every pair, once docked and at the end, then what becomes of the
    pair left when the first one is undocked."""
    found = cases(raw)

    def gaps(reading):
        return ", ".join(fmt(p["mm"]) for p in reading["pairs"][1:]) or "none"

    def read(case, step):
        return [e["data"] for e in found.get(case, {}).get(step) or [] if e["source"] == "pairs" and e["data"]["pairs"]]

    rows, left = [], []
    for case, _ in PAIR_CASES:
        r = read(case, "docking")
        if r:
            rows.append([case, fmt(r[0]["pairs"][0]["mm"]), gaps(r[0]), fmt(r[-1]["pairs"][0]["mm"]), gaps(r[-1]),
                         "still aligning" if r[-1]["switch"] else "ended"])
        r = read(case, "first pair undocked")
        if r:
            left.append([case, len(r[0]["pairs"]), fmt(r[0]["pairs"][0]["mm"]), fmt(r[-1]["pairs"][0]["mm"])])
    print("## Every pair of ports")
    print()
    print(ksptest.table(["scene", "first pair, once docked (mm)", "the others, once docked (mm)",
                         "first pair, at the end (mm)", "the others, at the end (mm)", "alignment"], rows))
    print()
    print("## The first pair undocked")
    print()
    print(ksptest.table(["scene", "pairs left", "gap once the first is undocked (mm)", "gap at the end (mm)"],
                        left or [["none", "", "", ""]]))
    print()
    print("## Non-regression only")
    print()
    print("### KSP.log")
    print()
    print(ksptest.table(["line", "count"], [
        ["ports aligned", len(ksptest.log_lines(log, ALIGNED))],
        ["alignment stopped", len(ksptest.log_lines(log, STOPPED))],
        ["Docking Snap warnings and errors", len(ksptest.log_lines(log, WARNING))]]))
    print()
    print("### Versions")
    print()
    print(versions_table(log))


def validate_pairs(tables, install, checks):
    """The claims of "Several pairs of ports at once", from the Markdown of its extraction."""
    fixed = install == "fix"
    log = {row["line"]: row["count"] for row in tables.get("KSP.log", [[]])[0]}
    checks.check("KSP.log: no warning or error of Docking Snap", log.get("Docking Snap warnings and errors") == "0",
                 detail=log.get("Docking Snap warnings and errors", "not read"))
    if fixed:
        checks.check("KSP.log: no alignment stopped", log.get("alignment stopped") == "0", fix=True,
                     detail=log.get("alignment stopped", "not read"))
        checks.check("KSP.log: ports aligned 5 time(s)", log.get("ports aligned") == "5", fix=True,
                     detail=log.get("ports aligned", "not read"))
    rows = {r["scene"]: r for r in tables.get("Every pair of ports", [[]])[0]}
    checks.check("every scene docked by every pair", sorted(rows) == sorted(c for c, _ in PAIR_CASES),
                 detail=", ".join(rows))

    def numbers(cell):
        return [float(n) for n in re.findall(r"[\d.]+", cell or "")]

    for case, _ in PAIR_CASES:
        row = rows.get(case, {})
        once = numbers(row.get("first pair, once docked (mm)"))
        if fixed:
            checks.check("%s: docked where it stands, over 5 mm apart" % case, bool(once) and once[0] > 5, fix=True,
                         detail="%s mm" % row.get("first pair, once docked (mm)"))
        end, others = numbers(row.get("first pair, at the end (mm)")), numbers(row.get("the others, at the end (mm)"))
        checks.check("%s: the first pair within 2 mm at the end" % case, bool(end) and end[0] <= 2,
                     detail="%s mm" % row.get("first pair, at the end (mm)"))
        if not fixed:
            continue  # The game closes the first pair alone, and leaves the roll of the capture to the others.
        if case == UNMATCHED:
            checks.check("%s: the other pair as it was built, 30 mm apart, within 1 mm" % case,
                         bool(others) and all(abs(o - 30) <= 1 for o in others), fix=True,
                         detail="%s mm" % row.get("the others, at the end (mm)"))
        else:
            checks.check("%s: the others within 2 mm at the end" % case, bool(others) and all(o <= 2 for o in others),
                         fix=True,
                         detail="%s mm" % row.get("the others, at the end (mm)"))
    for row in tables.get("The first pair undocked", [[]])[0]:
        end = numbers(row.get("gap at the end (mm)"))
        checks.check("the first pair undocked: the other one within 2 mm at the end", bool(end) and end[0] <= 2,
                     detail="%s mm" % row.get("gap at the end (mm)"))
