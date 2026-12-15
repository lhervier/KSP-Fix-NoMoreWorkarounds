"""What the scripts of "Checking Construction Collider" share, on top of ksptest.py: the installs, the game and its
saves, the stand and its foot, and the protocol: a foot of a stand of girders selected in EVA construction mode,
switched between the Move and Rotate tools while selected (or not, the control), released; then the engineer walks
into the stand from its side.

Two installs, one game: stock (without this mod) and fix (with it, as installed), both playing the sandbox game
construction-collider. This mod is checked whole: no install turns one of its fixes off. With this mod, the page sets
logLevel = Debug in its ConstructionCollider node, for KSP.log to tell each time it put a part's colliders back.

The stand, on Minmus, the one of the GIF of the page of the fix: a Mk1 command pod on two Modular Girder Segment XL,
resting on three Modular Girder Segments, its feet: one alone on one side, the other two side by side. Bill, an
engineer, is out on EVA at the side of the stand, facing it, about a metre from the nearest foot, the active vessel.

Each gesture is played from the save loaded again, on the same foot, the one alone: the construction panel opens, the
foot is clicked, the other tool picked while it is still selected (not for the control), the Place tool releases it,
the panel closes. Nothing moves yet: the stand does not move until something unsettles it. Bill then walks 1.2 m
straight at the stand, a step that ends against the frame, the nudge of the GIF. A foot alone that no longer
collides lets the stand lean over it; a foot that collides holds it up, and the stand only moves back a little.

What the scripts read: how many of the foot's colliders are triggers (a trigger collides with nothing), and how far
the pod leans from the vertical (locate_part, colliders, triggers, tilt); how far Bill's step took him (walk).

A script of a page, in a folder of automation/, imports it from there:

    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
    import constructioncollider
    from constructioncollider import ksptest
"""
import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
import ksptest  # noqa: E402

AUTOMATION = os.path.dirname(os.path.abspath(__file__))
CHECKING = os.path.join(os.path.dirname(AUTOMATION), "checking")
INSTALLS = {"stock": "mods-stock.txt", "fix": "mods-fix.txt"}
WITH_THIS_MOD = {"fix"}
GAME = "construction-collider"

# The page, its save made on stock (the starting point), and the save step 2 of _setup/setup.py makes from it with
# this mod, which both installs load.
TOOL_SWITCH = "tool-switch"
START = {TOOL_SWITCH: "construction-collider-tool-switch"}
SAVE_AGAIN = {page: START[page] + "-save-again" for page in START}

PROVIDED = {GAME: [os.path.join(CHECKING, page, START[page] + ".sfs.zip") for page in START]}
SAVES = {page: {i: [SAVE_AGAIN[page]] for i in INSTALLS} for page in START}

GROUP = ksptest.Group(AUTOMATION, INSTALLS, PROVIDED, SAVES, name=GAME)

# The parts read, by persistent id (list_parts): kept by every save made from the one made on stock.
POD = 2215873206
FOOT = 1639178341        # the foot every gesture edits: the one alone, across the pod from the other two
FEET = [2038749591, FOOT, 1663308478]
STAND_VESSEL = "ConstructionCollider"
# The gestures, all on FOOT: (name, the tools picked while the foot is selected, the first selecting it).
GESTURES = [("move-rotate", ["move", "rotate"]),
            ("rotate-move", ["rotate", "move"]),
            ("rotate", ["rotate"])]
SWITCHED = {name for name, tools in GESTURES if len(tools) > 1}
# Bill's step, from where he stands in the save: straight at the centre of the stand, released after 1.2 m. On
# Minmus, each step is a long hop: he goes on about 0.3 m past the release, against the frame, the nearest foot,
# which then moves the stand back a few centimetres. A longer walk would take him under the frame, lifting the stand
# on his helmet (seen while probing, 2026-12-15).
STEP_HEADING = 223.1
STEP_M = 1.2
# How far the camera stands from the foot to click it, in metres.
FOOT_DISTANCE = 6
# Where the pointer goes once the foot is clicked: off the gizmo, which, under the pointer, keeps the game from
# switching tools (seen while probing this protocol, 2026-12-15).
POINTER_ASIDE = (1000, 650)

# What this mod writes in KSP.log about this fix: once at startup, then at Debug, each time it put the colliders of a
# part back before the construction mode recorded them again.
LOG = [("Construction Collider on", r"\[NMW/ConstructionCollider\] enabled True"),
       ("colliders put back", r"\[NMW/ConstructionCollider\] \[DEBUG\] .* put back before the construction mode"),
       ("initializing flight mode", r"initializing flight mode")]

THIS_MOD_SETTINGS = os.path.join("GameData", "KSPFixNoMoreWorkarounds", "PluginData", "settings.cfg")


def terrain_module():
    """terrain.py, the module of the tests of the ground: what it takes out of a save (strip_this_mod), for the save
    _setup makes again with this mod."""
    folder = os.path.join(AUTOMATION, "..", "..", "..", "ground", "terrain", "automation")
    if folder not in sys.path:
        sys.path.insert(0, folder)
    import terrain
    return terrain


# --- Setting up --------------------------------------------------------------------------------------------------

def set_log_level(ksp, level="Debug"):
    """Sets logLevel in the ConstructionCollider node of this mod's settings.cfg in ksp, KSP closed, and leaves every
    other node and line as it is. Stops when the file, the node or its logLevel is not found."""
    path = os.path.join(ksp, THIS_MOD_SETTINGS)
    if not os.path.isfile(path):
        raise SystemExit("no %s: this mod is not installed" % path)
    with open(path, encoding="utf-8", newline="") as f:
        lines = f.readlines()
    node = next((i for i, line in enumerate(lines) if line.strip() == "ConstructionCollider"), None)
    if node is None or node + 1 >= len(lines) or lines[node + 1].strip() != "{":
        raise SystemExit("%s: no ConstructionCollider node" % path)
    for i in range(node + 2, len(lines)):
        if lines[i].strip() == "}":
            break
        match = re.match(r"^(\s*logLevel\s*=\s*)(\S+)(\s*)$", lines[i])
        if match:
            lines[i] = match.group(1) + level + match.group(3)
            with open(path, "w", encoding="utf-8", newline="") as f:
                f.writelines(lines)
            ksptest.say("%s: logLevel = %s in the ConstructionCollider node (was %s)"
                        % (THIS_MOD_SETTINGS.replace(os.sep, "/"), level, match.group(2)))
            return
    raise SystemExit("%s: no logLevel in the ConstructionCollider node" % path)


def setup_page(description, page):
    """The setup of a page: GROUP.setup_page; then, on an install with this mod, logLevel = Debug in its
    ConstructionCollider node."""
    GROUP.setup_page(description, page)
    if "--list-installs" in sys.argv[1:]:
        return
    import argparse
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument("--install")
    if parser.parse_known_args()[0].install in WITH_THIS_MOD:
        set_log_level(ksptest.ksp_folder())


# --- Playing -----------------------------------------------------------------------------------------------------

def load(folder, save):
    """Loads save, the windows of the Diags hidden, and waits until every craft lies still."""
    ksptest.read("load_save", folder=folder, save=save)
    ksptest.hide_diag_windows()
    ksptest.wait_for_rest(speed=0.005, least=10, most=120)


def read_stand():
    """Reads the pod (how far it leans) and the foot (its colliders, how many are triggers) with locate_part."""
    ksptest.read("locate_part", part=POD)
    ksptest.read("locate_part", part=FOOT)


def read_feet():
    """Reads the pod and the three feet with locate_part."""
    ksptest.read("locate_part", part=POD)
    for foot in FEET:
        ksptest.read("locate_part", part=foot)


def step():
    """Bill's step at the stand, with walk, which lets go of him after STEP_M; its answer goes to the raw log."""
    ksptest.read("walk", heading=STEP_HEADING, distance=STEP_M)


def pick(tool):
    """Picks tool, as the button of the construction panel does, and returns the tool the game is on then."""
    return (ksptest.read("construction_tool", tool=tool).get("tool") or "").lower()


def open_tool(tool):
    """Opens the construction panel, then picks tool, and checks the game took it. The game refuses Move and Rotate,
    and puts its tools back on Place, while the gizmo tools are input-locked (seen in the runs of Construction Snap,
    right after the camera was turned, for over a second). Picks it again every half second for 5 s at most; stops
    when it still does not take. Only before a part is selected: a refused pick with the foot selected would release
    it, which the validation sees in the tools the game was on."""
    ksptest.read("construction_tool", panel="open")
    for _ in range(10):
        taken = pick(tool)
        if taken == tool:
            return
        ksptest.wait(0.5)
    raise SystemExit("the construction panel stays on %s: the %s tool did not take" % (taken, tool))


def select(part):
    """Clicks the foot with the mouse, as a player does: the camera aimed at it as its Aim Camera button does,
    FOOT_DISTANCE away, turned to where it shows best, then a click where locate_part says the game sees the pointer
    over it; once more a second later when the game took no notice. The pointer then goes aside, off the gizmo. Each
    try is written to the raw log. Stops when it is not the foot selected then."""
    ksptest.call("aim_camera", part=part)
    ksptest.call("set_camera", distance=FOOT_DISTANCE)
    for attempt in (1, 2):
        located = ksptest.call("locate_part", part=part, find_view=True)
        if not located.get("point"):
            raise SystemExit("part %d does not show anywhere the camera was turned" % part)
        ksptest.call("mouse_click", x=located["point"]["x"], y=located["point"]["y"])
        ksptest.wait(0.5)
        selected = ksptest.call("construction_tool")["selectedPart"]
        if selected == part or attempt == 2:
            break
        ksptest.entry("select missed", {"part": part, "point": located["point"], "selected": selected})
        ksptest.wait(1)
    ksptest.call("mouse_move", x=POINTER_ASIDE[0], y=POINTER_ASIDE[1])
    ksptest.entry("select", {"part": part, "point": located["point"], "selected": selected, "tries": attempt})
    if selected != part:
        raise SystemExit("clicked part %d, selected %s" % (part, selected))


def close_panel():
    """Closes the construction panel. The game may have closed it already: the tool then answers an error."""
    try:
        ksptest.read("construction_tool", panel="close")
    except RuntimeError as error:
        ksptest.entry("close", {"error": str(error)})


def gesture(name, tools):
    """One gesture: the panel open with the first tool, a click on the foot, the other
    tool picked while it is still selected (when there is one), the Place tool, which releases it; the panel closed,
    the stand read. Then Bill's step at the stand; every craft waited still, the stand read."""
    ksptest.section(name)
    open_tool(tools[0])
    select(FOOT)
    for tool in tools[1:]:
        pick(tool)
    pick("place")
    close_panel()
    ksptest.section("released %s" % name)
    read_stand()
    ksptest.section("walked %s" % name)
    step()
    ksptest.wait_for_rest(speed=0.005, least=10, most=180)
    read_feet()


def play(options, page):
    """Plays the protocol of the page on the save of its install: for each gesture, the save loaded, every craft still,
    the stand read, the gesture played."""
    save, = SAVES[page][options.install]
    folder = GROUP.folder(options)
    ksptest.begin(options)
    ksptest.open_game(folder)
    for name, tools in GESTURES:
        ksptest.section("load %s" % name)
        load(folder, save)
        read_feet()
        gesture(name, tools)
    ksptest.finish(options)


# --- Extracting --------------------------------------------------------------------------------------------------

def located(entries, part):
    """The answer of locate_part for part in the entries of a section, None when not read."""
    return next((e["data"] for e in entries
                 if e["source"] == "locate_part" and e.get("args", {}).get("part") == part), None)


def triggers(entries, part):
    """'<triggers> of <colliders>' for the part in the entries of a section, 'none' when not read."""
    found = located(entries, part)
    return "none" if found is None else "%d of %d" % (found["triggers"], found["colliders"])


def tilt(entries):
    """How far the pod leans in the entries of a section, as text; 'none' when not read."""
    found = located(entries, POD)
    return "none" if found is None else "%.1f°" % found["tilt"]


def tools_taken(entries):
    """The tools the game was on, in the entries of a gesture: the last one picked before the click on the foot (the
    picks open_tool tried again before it are left out), then each one picked after it."""
    picked = [(e["source"], (e["data"].get("tool") or "").lower()) for e in entries
              if e["source"] == "select" or (e["source"] == "construction_tool" and e.get("args", {}).get("tool"))]
    click = next((i for i, (source, _) in enumerate(picked) if source == "select"), None)
    if click is None:
        return []
    return [tool for _, tool in picked[:click][-1:] + picked[click + 1:]]


def extract(raw, log):
    """The Markdown of a run: for each gesture, how far the pod leans before it, how
    many of the foot's colliders are triggers once released and after Bill's step, how far the pod leans after it;
    then a section the page does not show, for the non-regression tests only (validate.py reads every table)."""
    sections = dict(ksptest.parse_log(raw))

    print("## The stand after each gesture")
    print()
    rows = []
    for name, _ in GESTURES:
        rows.append([name, tilt(sections.get("load %s" % name, [])),
                     triggers(sections.get("released %s" % name, []), FOOT),
                     triggers(sections.get("walked %s" % name, []), FOOT),
                     tilt(sections.get("walked %s" % name, []))])
    print(ksptest.table(["gesture", "the pod leaning, before", "triggers, released", "triggers, after Bill's step",
                         "the pod leaning, after Bill's step"], rows))
    print()

    print("## Non-regression only")
    print()
    print("### KSP.log")
    print()
    print(ksptest.table(["line", "count"], [[name, len(ksptest.log_lines(log, pattern))] for name, pattern in LOG]))
    print()
    print("### Selected")
    print()
    rows = []
    for name, _ in GESTURES:
        clicks = [e["data"] for e in sections.get(name, []) if e["source"] == "select"]
        rows.append([name, clicks[-1]["part"] if clicks else "none", clicks[-1]["selected"] if clicks else "none",
                     " ".join(tools_taken(sections.get(name, []))) or "none"])
    print(ksptest.table(["gesture", "part", "selected", "tools"], rows))
    print()
    print("### Bill's step")
    print()
    rows = []
    for name, _ in GESTURES:
        walks = [e["data"] for e in sections.get("walked %s" % name, []) if e["source"] == "walk"]
        w = walks[-1] if walks else {}
        rows.append([name, w.get("stoppedBecause", "none"),
                     "%.2f m" % w["walkedAtRelease"] if "walkedAtRelease" in w else "none",
                     "%.2f m" % w["walked"] if "walked" in w else "none"])
    print(ksptest.table(["gesture", "stopped because", "walked at release", "walked"], rows))
    print()
    print("### Rest")
    print()
    rows = []
    for name, _ in GESTURES:
        for title in ("load %s" % name, "walked %s" % name):
            rest = [e["data"] for e in sections.get(title, []) if e["source"] == "rest"]
            rows.append([title] + (["none" if rest[-1].get("timeout") else rest[-1]["seconds"]] if rest else ["none"]))
    print(ksptest.table(["when", "seconds"], rows))


# --- Validating --------------------------------------------------------------------------------------------------

REST_MAX_S = 120
# The craft of every save: the stand and Bill on Minmus, and a pod left on the Mun.
SITUATIONS = ("LANDED", "PRELAUNCH")
CRAFT = {STAND_VESSEL: 6, "Bill Kerman": 1, "Vaisseau sans nom": 1}


def read_markdown(path):
    with open(path, encoding="utf-8") as f:
        return ksptest.read_tables(f.read())


def first(cell):
    """The number a cell starts with: "0.1°" → 0.1, "1 of 1" → 1; None when it holds none."""
    return ksptest.number((cell or "").split(" ")[0].rstrip("°"))


def stand(tables):
    """{gesture: row} from the table of the stand."""
    return {r["gesture"]: r for r in tables.get("The stand after each gesture", [[]])[0]}


def check_common(checks, tables, install):
    """The claims that do not depend on what this mod promises: the protocol ran as written."""
    fixed = install in WITH_THIS_MOD
    log = {row["line"]: row["count"] for row in tables.get("KSP.log", [[]])[0]}
    wanted = "1" if fixed else "0"
    checks.check("KSP.log: Construction Collider on %s time(s)" % wanted,
                 log.get("Construction Collider on") == wanted, fix=fixed,
                 detail=log.get("Construction Collider on", "not read"))
    checks.check("KSP.log: %d loads of a save" % len(GESTURES),
                 log.get("initializing flight mode") == str(len(GESTURES)),
                 detail=log.get("initializing flight mode", "not read"))
    selected = {r["gesture"]: r for r in tables.get("Selected", [[]])[0]}
    for name, tools in GESTURES:
        row = selected.get(name, {})
        checks.check("%s: the click selects the foot %d" % (name, FOOT),
                     row.get("part") == row.get("selected") == str(FOOT),
                     detail="%s → %s" % (row.get("part"), row.get("selected")))
        checks.check("%s: the game on the tools %s, then place" % (name, " then ".join(tools)),
                     row.get("tools") == " ".join(tools + ["place"]), detail=row.get("tools", "not read"))
    rest = tables.get("Rest", [[]])[0]
    slow = [r["when"] for r in rest if (ksptest.number(r["seconds"]) or REST_MAX_S + 1) > REST_MAX_S]
    checks.check("every craft comes to rest at each wait", len(rest) == 2 * len(GESTURES) and not slow,
                 detail="not at rest: %s" % (", ".join(slow) or "none"))
    return log
