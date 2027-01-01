"""What the scripts of the page of Lost Undock Button share, on top of ksptest.py: the installs, the game and its saves, the
protocol, the table and its claims.

Two installs, one game: stock (without this mod) and fix (with it, as installed), both playing the sandbox game
lost-undock-button. The saves hold two FL-T800 tanks in orbit that face each other with two ports each, one drifting to the other at
15 cm/s. One module has its tanks half empty: the game gives its roles to the ports from the masses, and two modules of the
same mass get them at random.

What is read is what a player sees: the state of the ports, whether their window offers Undock, how many vessels there are.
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
GAME = "lost-undock-button"

UNDOCKING = "undocking"
LIGHTER, HEAVIER = "lost-undock-button-active-lighter", "lost-undock-button-active-heavier"
# The scene, its save, and when the game is saved and loaded: before the first Undock, or after it.
BEFORE, AFTER = "before", "after"
SCENES = [("the arriving module lighter", LIGHTER, AFTER), ("the arriving module heavier", HEAVIER, AFTER),
          ("the arriving module lighter, loaded while docked", LIGHTER, BEFORE),
          ("the arriving module heavier, loaded while docked", HEAVIER, BEFORE)]
MIDWAY = "lost-undock-button-midway"

PROVIDED = {GAME: [os.path.join(CHECKING, UNDOCKING, save + ".sfs.zip") for save in (LIGHTER, HEAVIER)]}
SAVES = {UNDOCKING: {install: [LIGHTER, HEAVIER] for install in INSTALLS}}
GROUP = ksptest.Group(AUTOMATION, INSTALLS, PROVIDED, SAVES, name=GAME)

# How long the module may take to dock by both pairs, in seconds.
DOCK_WITHIN = 60

# --- Playing -----------------------------------------------------------------------------------------------------


def docked_ports():
    return [p for p in ksptest.call("list_docking_ports") if p["state"].startswith("Docked")]


def press_undock(port):
    """Presses Undock in the window of a port. The game refuses clicks for a few seconds after a load: tried again
    meanwhile. Returns whether it worked: on stock, the button of a pair left after a load throws an exception."""
    for _ in range(12):
        try:
            ksptest.call("part_menu", action="open", part=port)
            ksptest.wait(0.5)
            ksptest.read("press_part_button", part=port, button="Undock")
            ksptest.wait(2)
            return True
        except RuntimeError as e:
            refused = e
            ksptest.wait(0.5)
    ksptest.entry("refused", {"error": str(refused)})
    return False


def look(when):
    """What a player sees: the docked ports, whether one offers Undock, and the vessels. Returns the port that offers it."""
    ports = docked_ports()
    offers = [p["id"] for p in ports if p["offersUndock"]]
    ksptest.entry("look", {"when": when, "states": sorted(p["state"] for p in ports), "offers": len(offers),
                           "vessels": len(ksptest.call("list_vessels", loaded=True))})
    return offers[0] if offers else None


def save_and_load(folder):
    ksptest.read("save_game", save=MIDWAY)
    ksptest.read("load_save", folder=folder, save=MIDWAY)
    ksptest.wait(2)


def play_undocking(options):
    """Plays the protocol of "Checking the undocking of several pairs"."""
    ksptest.begin(options)
    folder = GROUP.folder(options)
    ksptest.open_game(folder)
    for scene, save, load in SCENES:
        ksptest.section(scene)
        ksptest.read("load_save", folder=folder, save=save)
        began = time.time()
        while len(docked_ports()) < 4:
            if time.time() - began > DOCK_WITHIN:
                raise SystemExit("%s: not docked by both pairs within %d s" % (scene, DOCK_WITHIN))
            time.sleep(0.3)
        ksptest.wait(1)
        if load == BEFORE:
            save_and_load(folder)
        first = next(p["id"] for p in docked_ports() if p["offersUndock"] and "same vessel" not in p["state"])
        if not press_undock(first):
            raise SystemExit("%s: the first pair could not be undocked" % scene)
        left = look("first undocked")
        if load == AFTER:
            save_and_load(folder)
            left = look("loaded")
        if left is not None:
            press_undock(left)
        look("end")
    ksptest.finish(options)


# --- Extracting and validating -------------------------------------------------------------------------------------

TAKEN = r"\[NMW/LostUndockButton\] .*: from .* to Docked"
WARNING = r"^\[(WRN|ERR|EXC) [^\]]*\] \[NMW/LostUndockButton\]"
EXCEPTION = r"^\[EXC .*NullReferenceException"


def port_exceptions(log):
    """How many NullReferenceException of a KSP.log come from a docking port: ModuleDockingNode or its state machine in
    their stack, the indented lines below. KSP can throw others of its own, as it quits."""
    count, inside = 0, False
    for line in ksptest.log_lines(log, r"^"):
        if line.startswith("\t"):
            if inside and "ModuleDockingNode" in line:
                count, inside = count + 1, False
        else:
            inside = re.search(EXCEPTION, line) is not None
    return count


def extract_undocking(raw, log):
    rows = []
    for title, entries in ksptest.parse_log(raw):
        seen = {e["data"]["when"]: e["data"] for e in entries if e["source"] == "look"}
        if "end" not in seen:
            continue
        first, loaded = seen["first undocked"], seen.get("loaded")
        rows.append([title, " + ".join(first["states"]), "yes" if first["offers"] else "no",
                     "not played" if not loaded else "yes" if loaded["offers"] else "no",
                     "apart" if seen["end"]["vessels"] == 2 else "still docked"])
    print("## The pair left")
    print()
    print(ksptest.table(["scene", "its ports, once the first pair is undocked", "Undock offered",
                         "Undock offered, after a save and a load", "the modules, at the end"], rows))
    print()
    print("## Non-regression only")
    print()
    print("### KSP.log")
    print()
    print(ksptest.table(["line", "count"], [
        ["pairs handed over by this mod", len(ksptest.log_lines(log, TAKEN))],
        ["NullReferenceException of a docking port", port_exceptions(log)],
        ["Lost Undock Button warnings and errors", len(ksptest.log_lines(log, WARNING))]]))
    print()
    print("### Versions")
    print()
    found = ksptest.log_versions(log, ["KSPFixNoMoreWorkarounds", "KSPUtilMCPServer"])
    print(ksptest.table(["assembly", "version"], [[n, v or "none"] for n, v in found.items()]))


def validate_undocking(tables, install, checks):
    """The claims of "Checking the undocking of several pairs", from the Markdown of its extraction."""
    fixed = install == "fix"
    log = {row["line"]: row["count"] for row in tables.get("KSP.log", [[]])[0]}
    rows = {r["scene"]: r for r in tables.get("The pair left", [[]])[0]}
    checks.check("every scene played", sorted(rows) == sorted(s for s, _, _ in SCENES), detail=", ".join(rows))
    checks.check("KSP.log: no warning or error of Lost Undock Button",
                 log.get("Lost Undock Button warnings and errors") == "0",
                 detail=log.get("Lost Undock Button warnings and errors", "not read"))
    for scene, _, load in SCENES:
        row = rows.get(scene, {})
        states, offered = row.get("its ports, once the first pair is undocked", "none"), row.get("Undock offered")
        end = row.get("the modules, at the end", "none")
        if fixed:
            checks.check("%s: one port docker, the other dockee" % scene,
                         states == "Docked (dockee) + Docked (docker)", fix=True, detail=states)
            checks.check("%s: Undock offered" % scene, offered == "yes", fix=True, detail=offered)
            if load == AFTER:
                again = row.get("Undock offered, after a save and a load")
                checks.check("%s: still offered after a save and a load" % scene, again == "yes", fix=True, detail=again)
            checks.check("%s: the modules apart at the end" % scene, end == "apart", fix=True, detail=end)
        elif load == AFTER:
            checks.check("%s: no Undock, even after a save and a load" % scene,
                         offered == "no" and row.get("Undock offered, after a save and a load") == "no",
                         detail="%s, %s" % (offered, row.get("Undock offered, after a save and a load")))
            checks.check("%s: the modules still docked at the end" % scene, end == "still docked", detail=end)
    exceptions = log.get("NullReferenceException of a docking port", "not read")
    if fixed:
        checks.check("KSP.log: no NullReferenceException of a docking port", exceptions == "0", fix=True, detail=exceptions)
    else:
        for scene, _, load in SCENES:
            end = rows.get(scene, {}).get("the modules, at the end", "none")
            if load == BEFORE:
                checks.check("%s: the modules still docked at the end" % scene, end == "still docked", detail=end)
        checks.check("KSP.log: NullReferenceException of a docking port, in the scenes loaded while docked",
                     exceptions.isdigit() and int(exceptions) > 50, detail=exceptions)
