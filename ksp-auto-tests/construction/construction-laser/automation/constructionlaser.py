"""What the scripts of "Checking Construction Laser" share, on top of ksptest.py: the installs, the game and its
saves, the tripod and the kerbal next to it, and the protocol: in a French game, a nose cone of the tripod picked in
EVA construction mode with the Place tool and attached to the side of the tripod's pod, Bill, an engineer, then
expected to weld it.

Two installs, one game: stock (without this mod) and fix (with it, as installed), both playing the sandbox game
construction-laser. This mod is checked whole: no install turns one of its fixes off. With this mod, the page sets
logLevel = Debug in its ConstructionLaser node, for KSP.log to tell each stock method it patched.

The game must be in French: the stock code compares the translated title of the kerbal's trait with its English
name, and the two only differ in a translated game. The install of the tests must hold the French dictionary of KSP
(a French KSP).

The scene, on Kerbin, west of the space centre: the Construction Tripod, a Mk1 pod holding three small nose cones
under it; Bill Kerman, an engineer, on EVA beside it, the active vessel.

The gesture, played from the save loaded: the construction panel opens with the Place tool; the camera is aimed at a
nose cone, which is clicked: it leaves the pod for Bill's hands; the camera is turned to the pod, as ATTACH_CAMERA
says, and the side of the pod clicked at ATTACH: the cone is attached there. An engineer then turns to it and welds
it.

What the scripts read: Bill's state (the state of his KerbalEVA, as get_state gives it), at every frame from the click
that attaches the cone, for SAMPLE_S; the parts of the tripod, and the part the new cone hangs from (locate_part).

A script of a page, in a folder of automation/, imports it from there:

    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
    import constructionlaser
    from constructionlaser import ksptest
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
import ksptest  # noqa: E402
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
import construction  # noqa: E402
from construction import (WITH_THIS_MOD, THIS_MOD_SETTINGS, terrain_module, pick, open_tool, select,  # noqa: E402,F401
                          close_panel, read_markdown, first, load)

AUTOMATION = os.path.dirname(os.path.abspath(__file__))
CHECKING = os.path.join(os.path.dirname(AUTOMATION), "checking")
INSTALLS = {"stock": "mods-stock.txt", "fix": "mods-fix.txt"}
GAME = "construction-laser"

# The page, its save made without this mod (the starting point), and the save step 2 of _setup/setup.py makes from
# it with this mod, which both installs load.
WELD = "weld"
START = {WELD: "construction-laser-weld"}
SAVE_AGAIN = {page: START[page] + "-save-again" for page in START}

PROVIDED = {GAME: [os.path.join(CHECKING, page, START[page] + ".sfs.zip") for page in START]}
SAVES = {page: {i: [SAVE_AGAIN[page]] for i in INSTALLS} for page in START}

GROUP = ksptest.Group(AUTOMATION, INSTALLS, PROVIDED, SAVES, name=GAME)

# The craft loaded in every save, and their parts: the tripod, Bill on EVA. The save holds a third craft, far away,
# never loaded: it is left out.
TRIPOD = "Construction Tripod"
KERBAL = "Bill Kerman"
CRAFT = {TRIPOD: 4, KERBAL: 1}
# The parts, by persistent id (list_parts): kept by every save made from the one made without this mod.
POD = 1689798324         # the Mk1 pod of the tripod (mk1pod.v2), where the cone is attached
CONE = 3100000001        # a small nose cone under the pod (standardNoseCone), the part the gesture picks
CONE_NAME = "standardNoseCone"
# The title of the cone in a French game: the game shows it in French, and so the defect.
CONE_TITLE = "Petite coiffe"
# How far the camera stands from the cone to click it, in metres.
CONE_DISTANCE = 6
# Where the cone is attached: the camera aimed at the pod, turned as set_camera says, and a click at ATTACH, on the
# left side of the pod, in the pixels of a 1280 x 720 window (2026-12-16: the cone shows green there, and the click
# attaches it to the pod).
ATTACH_CAMERA = {"distance": 6, "heading": 107, "pitch": 20}
ATTACH = (598, 360)
# How long Bill's state is read after the click, in seconds of real time, and one frame out of SAMPLE_EVERY. With
# this mod, he turns to the cone for 0.4 s, then welds it for 2.4 s (2026-12-16).
SAMPLE_S = 6
SAMPLE_EVERY = 6
# The states of an engineer welding a part (KerbalEVA), and how long he welds at least.
TURN_STATE = "Weld Turn to face Part"
WELD_STATE = "Welding part"
WELD_MIN_S = 1

# What this mod writes in KSP.log about this fix: once at startup, then at Debug, one line per stock method patched
# (four), and the line that ends the patching; what the game writes when it does not see an engineer in the kerbal.
LOG = [("Construction Laser on", r"\[NMW/ConstructionLaser\] enabled True"),
       ("method patched", r"\[NMW/ConstructionLaser\] \[DEBUG\] .*comparison\(s\) by internal name"),
       ("installed in 4 stock methods", r"\[NMW/ConstructionLaser\] .*installed in 4 stock method"),
       ("Kerbal is not an engineer!", r"Kerbal is not an engineer!"),
       ("initializing flight mode", r"initializing flight mode")]
METHODS = 4

NODE = "ConstructionLaser"


# --- Setting up --------------------------------------------------------------------------------------------------

def setup_page(description, page):
    """The setup of a page: GROUP.setup_page; then, on an install with this mod, logLevel = Debug in its
    ConstructionLaser node."""
    construction.setup_page(GROUP, description, page, NODE)


# --- Playing -----------------------------------------------------------------------------------------------------

def read_parts():
    """Reads how many parts each craft holds, the cones of the tripod and their titles, in the language of the game;
    one entry per craft in the raw log."""
    for craft in CRAFT:
        parts = ksptest.call("list_parts", vessel=craft)
        data = {"vessel": craft, "parts": len(parts)}
        if craft == TRIPOD:
            data["cones"] = [p["id"] for p in parts if p["name"] == CONE_NAME]
            data["titles"] = sorted({p["title"] for p in parts if p["name"] == CONE_NAME})
        ksptest.entry("craft", data)


def read_kerbal():
    """Reads Bill's state; one entry in the raw log."""
    eva = (ksptest.call("get_state").get("vessel") or {}).get("eva") or {}
    ksptest.entry("kerbal", {"state": eva.get("state"), "held": eva.get("held")})


def attach():
    """Attaches the cone in hand to the pod: the camera aimed at the pod, turned as ATTACH_CAMERA says, the pointer
    moved to ATTACH, then a click there, written to the raw log; then Bill's state read at every SAMPLE_EVERY frame
    for SAMPLE_S, written as runs: each state, when it starts and ends, in seconds from the click."""
    ksptest.call("aim_camera", part=POD)
    ksptest.call("set_camera", **ATTACH_CAMERA)
    ksptest.call("mouse_move", x=ATTACH[0], y=ATTACH[1])
    ksptest.wait(0.5)
    clicked = ksptest.call("mouse_click", x=ATTACH[0], y=ATTACH[1])
    ksptest.entry("attach", {"point": list(ATTACH), "ui": clicked.get("ui") if isinstance(clicked, dict) else None})
    sampled = ksptest.call("sample_members", seconds=SAMPLE_S, frames=5000, interval=SAMPLE_EVERY,
                           reads=[{"type": "KerbalEVA", "member": "fsm.currentStateName", "label": "state"}])
    runs = []
    for row in sampled.get("rows", []):
        time, state = round(row[1], 2), row[3]
        if runs and runs[-1]["state"] == state:
            runs[-1]["to"] = time
        else:
            runs.append({"state": state, "from": time, "to": time})
    ksptest.entry("states", {"runs": runs, "samples": len(sampled.get("rows", []))})


def read_attached():
    """Finds the cone attached: not by its id, which the game changes once attached, but as the cone of the tripod
    that was not there once loaded; reads the part it hangs from. One entry in the raw log."""
    cones = [p["id"] for p in ksptest.call("list_parts", vessel=TRIPOD, brief=True) if p["name"] == CONE_NAME]
    new = [c for c in cones if c not in (CONE, CONE + 1, CONE + 2)]
    parent = None
    if len(new) == 1:
        parent = (ksptest.call("locate_part", part=new[0]).get("attachment") or {}).get("parent")
    ksptest.entry("attached", {"cones": cones, "new": new, "parent": parent})


def play(options, page):
    """Plays the protocol of the page on the save of its install: the save loaded, every craft still, the craft and
    Bill read; the panel open with the Place tool, the cone clicked, which puts it in Bill's hands; the side of the
    pod clicked, Bill's state read for SAMPLE_S; the craft read, the cone found on the pod; the panel closed."""
    save, = SAVES[page][options.install]
    folder = GROUP.folder(options)
    ksptest.begin(options)
    ksptest.open_game(folder)
    ksptest.section("load")
    load(folder, save)
    read_parts()
    read_kerbal()
    ksptest.section("picked")
    open_tool("place")
    select(CONE, distance=CONE_DISTANCE)
    read_kerbal()
    ksptest.section("attached")
    attach()
    ksptest.read("construction_tool")
    read_parts()
    read_attached()
    read_kerbal()
    close_panel()
    ksptest.finish(options)


# --- Extracting --------------------------------------------------------------------------------------------------

def last(entries, source, vessel=None):
    """The data of the last entry of source in the entries of a section, of vessel when given; None when none."""
    found = [e["data"] for e in entries if e["source"] == source
             and (vessel is None or e["data"].get("vessel") == vessel)]
    return found[-1] if found else None


def log_counts(log):
    """{line: count} of LOG in the KSP.log of a session."""
    return {name: len(ksptest.log_lines(log, pattern)) for name, pattern in LOG}


def extract(raw, log):
    """The Markdown of a run: Bill's states after the click that attaches the cone, how long he welded, and what
    KSP.log says of an engineer missing; then a section the page does not show, for the non-regression tests only
    (validate.py reads every table)."""
    sections = dict(ksptest.parse_log(raw))
    counts = log_counts(log)
    states = last(sections.get("attached", []), "states") or {"runs": []}
    print("## Bill after the click that attaches the cone")
    print()
    print(ksptest.table(["state", "from", "to"], [[r["state"], "%.2f s" % r["from"], "%.2f s" % r["to"]]
                                                   for r in states["runs"]]))
    print()
    welding = sum(r["to"] - r["from"] for r in states["runs"] if r["state"] == WELD_STATE)
    print("## The weld")
    print()
    print(ksptest.table(["turned to the cone", "welding", "Kerbal is not an engineer!"],
                        [[any(r["state"] == TURN_STATE for r in states["runs"]), "%.1f s" % welding,
                          counts["Kerbal is not an engineer!"]]]))
    print()

    print("## Non-regression only")
    print()
    print("### KSP.log")
    print()
    print(ksptest.table(["line", "count"], [[name, counts[name]] for name, _ in LOG]))
    print()
    print("### Craft")
    print()
    table = []
    for craft in CRAFT:
        for when, section in (("loaded", "load"), ("attached", "attached")):
            found = last(sections.get(section, []), "craft", craft)
            table.append([craft, when, "none" if found is None else found["parts"]])
    print(ksptest.table(["craft", "when", "parts"], table))
    print()
    print("### The cone")
    print()
    loaded = last(sections.get("load", []), "craft", TRIPOD) or {}
    picked = last(sections.get("picked", []), "select") or {}
    attached = last(sections.get("attached", []), "attached") or {}
    tools = [(e["data"].get("tool") or "").lower() + ("" if e["data"].get("panelOpen") else " closed")
             for e in sections.get("attached", []) if e["source"] == "construction_tool" and not e.get("args")]
    after = last(sections.get("attached", []), "construction_tool") or {}
    print(ksptest.table(["cones loaded", "title", "selected", "cones attached", "new cone", "hangs from", "tool, selected"],
                        [[" ".join(str(c) for c in loaded.get("cones", [])) or "none",
                          ", ".join(loaded.get("titles", [])) or "none", picked.get("selected", "none"),
                          " ".join(str(c) for c in attached.get("cones", [])) or "none",
                          " ".join(str(c) for c in attached.get("new", [])) or "none",
                          attached.get("parent", "none"),
                          "%s, %s" % (" ".join(tools) or "none", after.get("selectedPart"))]]))
    print()
    print("### Rest and sampling")
    print()
    rest = last(sections.get("load", []), "rest")
    print(ksptest.table(["rest seconds", "samples"], [["none" if rest is None or rest.get("timeout") else rest["seconds"],
                                                       states.get("samples", "none")]]))


# --- Validating --------------------------------------------------------------------------------------------------

REST_MAX_S = 120


def row(tables, title):
    """The only row of the table title; {} when there is none."""
    return (tables.get(title, [[]])[0] or [{}])[0]


def check_common(checks, tables, install):
    """The claims that do not depend on what this mod promises: the protocol ran as written; and what this mod writes
    in KSP.log at startup."""
    fixed = install in WITH_THIS_MOD
    log = {r["line"]: r["count"] for r in tables.get("KSP.log", [[]])[0]}
    wanted = "1" if fixed else "0"
    checks.check("KSP.log: Construction Laser on %s time(s)" % wanted,
                 log.get("Construction Laser on") == wanted, fix=fixed,
                 detail=log.get("Construction Laser on", "not read"))
    if fixed:
        checks.check("KSP.log: %d stock methods patched, one line each, then the line that ends the patching"
                     % METHODS, log.get("method patched") == str(METHODS)
                     and log.get("installed in 4 stock methods") == "1", fix=True,
                     detail="%s, %s" % (log.get("method patched"), log.get("installed in 4 stock methods")))
    checks.check("KSP.log: 1 load of a save", log.get("initializing flight mode") == "1",
                 detail=log.get("initializing flight mode", "not read"))
    parts = {(r["craft"], r["when"]): r["parts"] for r in tables.get("Craft", [[]])[0]}
    for craft, count in CRAFT.items():
        checks.check("%s holds its %d part(s), loaded and once the cone is attached" % (craft, count),
                     parts.get((craft, "loaded")) == parts.get((craft, "attached")) == str(count),
                     detail="%s, %s" % (parts.get((craft, "loaded")), parts.get((craft, "attached"))))
    rest = row(tables, "Rest and sampling")
    seconds = ksptest.number(rest.get("rest seconds"))
    checks.check("every craft comes to rest once loaded", seconds is not None and seconds <= REST_MAX_S,
                 detail="%s s" % rest.get("rest seconds"))
    cone = row(tables, "The cone")
    checks.check("the game is in French: the cones read %s" % CONE_TITLE, cone.get("title") == CONE_TITLE,
                 detail=cone.get("title", "not read"))
    checks.check("the click on the cone %d puts it in Bill's hands" % CONE, cone.get("selected") == str(CONE),
                 detail="selected %s" % cone.get("selected"))
    checks.check("the click on the side of the pod attaches the cone there: a new cone hangs from the pod %d, the "
                 "Place tool on, nothing in hand" % POD,
                 cone.get("new cone") not in (None, "none") and " " not in cone.get("new cone", "")
                 and cone.get("hangs from") == str(POD) and cone.get("tool, selected") == "place, None",
                 detail="cones %s; new %s, from %s; %s" % (cone.get("cones attached"), cone.get("new cone"),
                                                           cone.get("hangs from"), cone.get("tool, selected")))
    return log


# --- The save made again with this mod (_setup/, construction.py) -------------------------------------------------

SAVED_CLAIM = "the save holds the tripod and Bill, as the save it started from"


def read_scene(page):
    """Reads the craft, and Bill standing beside the tripod."""
    read_parts()
    read_kerbal()


def extract_scene(loaded, page):
    """How many parts each craft holds, and Bill's state."""
    rows = []
    for craft in CRAFT:
        found = last(loaded, "craft", craft)
        rows.append([craft, "none" if found is None else found["parts"]])
    print(ksptest.table(["craft", "parts"], rows))
    print()
    print("## Bill")
    print()
    kerbal = last(loaded, "kerbal") or {}
    print(ksptest.table(["state", "held"], [[kerbal.get("state", "none"), kerbal.get("held")]]))


def in_save(vessel, page):
    """The craft loaded: the save holds a third one, far away, never loaded."""
    return vessel.get("name") in CRAFT


def check_scene(checks, tables, page):
    """The tripod with all its parts, Bill standing idle, nothing in hand."""
    craft = {r["craft"]: r for r in tables.get("Saved again with this mod", [[]])[0]}
    for name, parts in CRAFT.items():
        found = craft.get(name, {})
        checks.check("%s holds its %d part(s)" % (name, parts), found.get("parts") == str(parts),
                     detail="%s parts" % found.get("parts"))
    kerbal = row(tables, "Bill")
    checks.check("Bill stands idle, nothing in hand", (kerbal.get("state") or "").startswith("Idle")
                 and kerbal.get("held") == "None", detail="%s, holding %s" % (kerbal.get("state"), kerbal.get("held")))
