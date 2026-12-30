"""What the scripts of several wheel fixes share, on top of ksptest.py: the saves two fixes load, the vessels they
hold, and the helpers of their scripts. No fix's script reads another fix's folder: what two of them need is here.

The saves, made without this mod, each in its folder here. A fix whose pages load one made again with this mod
makes it in its own _setup, under a name of its own, and keeps the one its published runs loaded in its own folder.

    landing-leg/      wheels-landing-leg: Bill Kerman on EVA by a lander on LT-1 legs, on Kerbin
    light-rover-eve/  wheels-light-rover-eve: a rover of a quarter of a ton on four RoveMax S2 wheels at rest on Eve
    tank-graze/       wheels-tank-graze: an FL-T400 tank standing on the runway, docked by a pair of Clamp-O-Tron Jr.
                      ports to a probe of about 400 kg with an F-12 rotation servo (Breaking Ground) and an LT-2 landing
                      leg on it; loaded as made: the game docks the two again as the save loads, and a save made again
                      would hold one vessel where this one holds two

The helpers:

    sub, dot, cross, unit, flat     vectors as lists of three numbers
    median, turned, cell            a median, a turn between two headings, a number in a cell
    speed, percent, metres          a speed and a share written in a cell, a speed read back from one
    retried, undock                 a tool called until the game takes it; the Undock of a docked port
    the save made again             what construction.py asks of the module of a group (TUNING, terrain_module,
                                    read_scene, extract_scene, in_save, read_files, extract_files, check_files), and
                                    the same with the setting Fixed Tuning keeps (read_files_tuned,
                                    extract_files_tuned, check_tuned)

A script of a fix imports it from its automation/ folder:

    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "common"))
    import wheels
"""
import math
import os
import sys
import types

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
import ksptest  # noqa: E402
sys.path.insert(0, os.path.join(HERE, "..", "..", "construction"))
import construction  # noqa: E402
from construction import first  # noqa: E402


# --- The saves two fixes load ------------------------------------------------------------------------------------

def save_zip(folder, save):
    """The archive of a save of this folder."""
    return os.path.join(HERE, folder, save + ".sfs.zip")


# The lander and Bill, by the lander on Kerbin: the leg Bill takes off, by persistent id; the camera then, around Bill.
LEG_FOLDER = "landing-leg"
LEG_START = "wheels-landing-leg"
LANDER, KERBAL = "SuspensionBounce Lander", "Bill Kerman"
LEG_LANDED = [(LANDER, "11"), (KERBAL, "1")]
LANDING_LEG = 1627742187
LEG_CAMERA = dict(distance=12, heading=17.19, pitch=20)

# The light rover on Eve: its wheels by persistent id, its parts.
ROVER_FOLDER = "light-rover-eve"
ROVER_START = "wheels-light-rover-eve"
ROVER_NAME = "SuspensionBounce Light Rover"
ROVER_LANDED = [(ROVER_NAME, "8")]
ROVER_WHEELS = [676211534, 1142815800, 2431374773, 2754713754]
ROVER_PARTS = 8

# The tank and the probe docked to it: the probe's leg by persistent id, its parts, its F-12 servo.
TANK_FOLDER = "tank-graze"
TANK_START = "wheels-tank-graze"
TANK_NAME, TANK_PROBE = "SuspensionBounceCulprit3", "SuspensionBounceCulprit3 Probe"
TANK_WHEELS = [743591245]
TANK_PARTS = 7
SERVO = 3831043543


# --- Vectors and numbers -----------------------------------------------------------------------------------------

def sub(a, b):
    return [x - y for x, y in zip(a, b)]


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def cross(a, b):
    return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]


def unit(a):
    n = math.sqrt(dot(a, a))
    return [x / n for x in a] if n > 0 else [0.0, 0.0, 0.0]


def flat(a, up):
    """a less its part along up."""
    d = dot(a, up)
    return [x - d * u for x, u in zip(a, up)]


def median(values):
    values = sorted(v for v in values if v is not None)
    if not values:
        return None
    middle = len(values) // 2
    return values[middle] if len(values) % 2 else (values[middle - 1] + values[middle]) / 2


def turned(before, after):
    """The turn from heading before to heading after, in degrees, between -180 and 180."""
    if before is None or after is None:
        return None
    return (after - before + 180) % 360 - 180


def cell(value, form):
    return "not read" if value is None else form % value


def speed(value):
    """A speed in m/s, or in mm/s below 0.1 m/s."""
    if value is None:
        return "none"
    return "%.2f m/s" % value if abs(value) >= 0.1 else "%.2f mm/s" % (value * 1000)


def percent(value):
    return "none" if value is None else "%.1f %%" % (value * 100)


def metres(cell):
    """A speed of a cell, in m/s."""
    number = first(cell or "")
    return None if number is None else number / 1000 if "mm/s" in cell else number


# --- Gestures ----------------------------------------------------------------------------------------------------

def retried(tool, tries=20, **args):
    """Calls a tool until the game takes it, half a second apart: a port offers Undock once the docking is over, and
    the game refuses to switch to a vessel while the one it leaves still moves."""
    for attempt in range(tries):
        try:
            return ksptest.read(tool, **args)
        except RuntimeError:
            if attempt == tries - 1:
                raise
            ksptest.wait(0.5)


def undock():
    """Undocks the two vessels with the Undock button of the port that offers it, as a player does in its window."""
    for attempt in range(20):
        ports = [p for p in ksptest.call("list_docking_ports") if p.get("offersUndock")]
        if ports:
            part = ports[0]["id"]
            ksptest.call("part_menu", action="open", part=part)
            try:
                ksptest.read("press_part_button", part=part, button="Undock")
                ksptest.call("part_menu", action="close")
                return
            except RuntimeError:
                pass
        ksptest.wait(0.5)
    raise SystemExit("no docking port offers to undock")


# --- The save made again with this mod (_setup/, construction.py) -------------------------------------------------

# What Fixed Tuning writes into a save: the setting of each suspension, and who carries whom at each decoupler and port.
TUNING = "ModuleSuspensionTuning"
TUNING_MODULES = (TUNING, "ModuleSuspensionLink")


def strip_tuning(path):
    """Takes the modules of Fixed Tuning (TUNING_MODULES) out of every part of a save; returns how many it took
    out."""
    with open(path, encoding="utf-8", newline="") as f:
        lines = f.read().splitlines(keepends=True)
    kept, removed, i = [], 0, 0
    while i < len(lines):
        if (lines[i].strip() == "MODULE" and i + 2 < len(lines) and lines[i + 1].strip() == "{"
                and lines[i + 2].strip() in ["name = " + m for m in TUNING_MODULES]):
            depth, i = 0, i + 1
            while i < len(lines):
                text = lines[i].strip()
                depth += (text == "{") - (text == "}")
                i += 1
                if depth == 0:
                    break
            removed += 1
            continue
        kept.append(lines[i])
        i += 1
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write("".join(kept))
    return removed


def terrain_module():
    """What _setup takes out of a save it made again (construction.run_save_again_main): what terrain.py takes out,
    and the modules Fixed Tuning wrote into the wheels, the decouplers and the ports; a line of them left is
    counted."""
    terrain = construction.terrain_module()
    return types.SimpleNamespace(
        THIS_MOD_NODES=tuple(terrain.THIS_MOD_NODES) + tuple("name = " + m for m in TUNING_MODULES),
        strip_this_mod=lambda path: terrain.strip_this_mod(path) + strip_tuning(path))


def read_scene(page):
    """The craft as loaded."""
    ksptest.read("list_vessels", loaded=True)


def extract_scene(loaded, page):
    """The craft loaded."""
    vessels = next((e["data"] for e in reversed(loaded) if e["source"] == "list_vessels"), [])
    print(ksptest.table(["vessel", "situation"], [[v["name"], v["situation"]] for v in vessels]))


def in_save(vessel, page):
    """The landed craft."""
    return vessel.get("sit") in ("LANDED", "PRELAUNCH")


def suspensions(path):
    """The setting of every suspension of a save, by part persistent id: autoSpringDamper, springTweakable and
    damperTweakable of its ModuleWheelSuspension."""
    found, part, module, opened = {}, None, None, False
    with open(path, encoding="utf-8") as f:
        for line in f:
            text = line.strip()
            if text == "PART":
                part, module = None, None
            elif text == "MODULE":
                module, opened = None, True
            elif text.startswith("persistentId = ") and part is None:
                part = text.split(" = ", 1)[1]
            elif text.startswith("name = ") and opened:
                module, opened = text.split(" = ", 1)[1], False
            elif module == "ModuleWheelSuspension" and part is not None and " = " in text:
                key, value = text.split(" = ", 1)
                if key in ("autoSpringDamper", "springTweakable", "damperTweakable"):
                    found.setdefault(part, {})[key] = value
    return found


def read_files(start, saved):
    """The setting of every suspension, in both saves."""
    return {"started from": suspensions(start), "saved again": suspensions(saved)}


def extract_files(files, page):
    """The setting of every suspension, in both saves."""
    print("### The suspensions")
    print()
    rows = []
    for which in ("started from", "saved again"):
        for part, setting in sorted(((files or {}).get(which) or {}).items()):
            rows.append([which, part, setting.get("autoSpringDamper", "none"), setting.get("springTweakable", "none"),
                         setting.get("damperTweakable", "none")])
    print(ksptest.table(["save", "part", "auto", "spring", "damper"], rows))


def check_files(checks, tables, page):
    """Every suspension keeps the setting of the save it started from: left to the game (auto) or set by hand, and
    then its spring and damper; the game sets those of a suspension left to it again as it loads."""
    rows = tables.get("The suspensions", [[]])[0]
    by = {}
    for r in rows:
        auto = r["auto"]
        by.setdefault(r["save"], {})[r["part"]] = (auto,) if auto == "True" else (auto, r["spring"], r["damper"])
    before, after = by.get("started from", {}), by.get("saved again", {})
    manual = sum(1 for s in before.values() if s[0] != "True")
    checks.check("every suspension keeps its setting (%d set by hand)" % manual, bool(before) and before == after,
                 detail="%d suspension(s); changed: %s" % (len(before), ", ".join(
                     p for p in sorted(set(before) | set(after)) if before.get(p) != after.get(p)) or "none"))


def tunings(path):
    """The setting Fixed Tuning keeps in each suspension of a save, in the order of the file: tunedHow, springRate and
    tunedMass of its ModuleSuspensionTuning."""
    found, setting = [], None
    with open(path, encoding="utf-8") as f:
        for line in f:
            key, _, value = (x.strip() for x in line.partition("="))
            if key == "name":
                setting = {} if value == TUNING else None
                if setting is not None:
                    found.append(setting)
            elif setting is not None and key in ("tunedHow", "springRate", "tunedMass"):
                setting[key] = value
    return found


def read_files_tuned(start, saved):
    """The game's setting of every suspension in both saves, and Fixed Tuning's in the save made again."""
    return dict(read_files(start, saved), tunings=tunings(saved))


def extract_files_tuned(files, page):
    """The game's setting of every suspension in both saves, then Fixed Tuning's in the save made again."""
    extract_files(files, page)
    print("\n### Set for the mass they carry\n")
    print(ksptest.table(["suspension", "set for", "spring", "mass"], [
        [n + 1, t.get("tunedHow") or "none", t.get("springRate"), t.get("tunedMass")]
        for n, t in enumerate((files or {}).get("tunings") or [])]))


def check_tuned(checks, tables, page, count):
    """The game's own setting of every suspension unchanged; Fixed Tuning's, set for the current mass, on each of
    count."""
    check_files(checks, tables, page)
    rows = tables.get("Set for the mass they carry", [[]])[0]
    checks.check("the %d suspensions set for the mass they carry now" % count,
                 len(rows) == count and all(r["set for"] == "current" for r in rows),
                 detail=", ".join("%s: %s t" % (r["set for"], r["mass"]) for r in rows) or "none")
