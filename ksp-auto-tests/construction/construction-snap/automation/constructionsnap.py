"""What the scripts of "Checking Construction Snap" share, on top of ksptest.py: the installs, the game and its saves,
the arm and its parts, and the protocol: a handle of the gizmo of a part at the end of a sagging arm clicked in Absolute
mode, snapping on, without any drag; with the Move tool, then, the save loaded again, with the Rotate tool.

Two installs, one game: stock (without this mod) and fix (with it, as installed), both playing the sandbox game
construction-snap. This mod is checked whole: no install turns one of its fixes off. The page turns snapping on, and
with this mod sets logLevel = Debug in its ConstructionSnap node, for KSP.log to tell each part it snapped.

The arm, on the launch pad of Kerbin (Flex-Arm.craft), the one of Construction Drift: a full Kerbodyne S3-3600
standing (its root), a HubMax on it, four Modular Girder Segments sticking out of the hub, a full FL-T400 at their end,
a TD-12 decoupler (40 kg, light enough for an engineer alone on Kerbin) at the end of the tank, and the Mk1 pod Bill
Kerman came out of. The arm sags under the tank by about 1.6 degrees. Bill, an engineer, stands on the pad under it,
the active vessel. The TD-12 is the part the page clicks; it sits on the top node of the tank, its origin 1.0317 m
from the tank's, along the arm.

What the scripts read: how far a click moved or turned the TD-12 (construction_gizmo), and how it sits on the tank
(locate_part, attachment: its position in the tank's frame, the angle between their nodes).

A script of a page, in a folder of automation/, imports it from there:

    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
    import constructionsnap
    from constructionsnap import ksptest
"""
import math
import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
import ksptest  # noqa: E402

AUTOMATION = os.path.dirname(os.path.abspath(__file__))
CHECKING = os.path.join(os.path.dirname(AUTOMATION), "checking")
INSTALLS = {"stock": "mods-stock.txt", "fix": "mods-fix.txt"}
WITH_THIS_MOD = {"fix"}
GAME = "construction-snap"

# The page, its save made by hand on stock (the starting point), and the save step 2 of _setup/setup.py makes from it
# with this mod, which both installs load.
CLICK = "click"
TWO_ARMS = "two-arms"
START = {CLICK: "construction-snap-click", TWO_ARMS: "construction-snap-two-arms"}
SAVE_AGAIN = {page: START[page] + "-save-again" for page in START}

PROVIDED = {GAME: [os.path.join(CHECKING, page, START[page] + ".sfs.zip") for page in START]}
SAVES = {page: {i: [SAVE_AGAIN[page]] for i in INSTALLS} for page in START}

GROUP = ksptest.Group(AUTOMATION, INSTALLS, PROVIDED, SAVES, name=GAME)

# The parts read, by persistent id (list_parts): kept by every save made from the one made by hand.
EDITED_PART = 391200107   # the TD-12 of the page click
TANK = 391200106          # the FL-T400 it sits on
ARM_VESSEL = "Flex-Arm"
# The camera once a save is loaded, around Bill: the TD-12 in view, clear of the tank and of the interface.
CAMERA = dict(distance=6, heading=200, pitch=-5)
# The page two-arms: Flex-Arms.craft, the same arm twice, two girders each, one each side of the hub (east, the
# hub's right node; west, its left one): each sags about its own axis. (label, TD-12, its tank, camera to click it).
ARMS = [("east", 391200105, 391200104, dict(distance=12, heading=300, pitch=10)),
        ("west", 391200112, 391200111, dict(distance=12, heading=60, pitch=10))]
# The TD-12s each page reads.
READ = {CLICK: [EDITED_PART], TWO_ARMS: [part for _, part, _, _ in ARMS]}

# What this mod writes in KSP.log about this fix: once at startup, then at Debug, for each part it snapped.
LOG = [("Construction Snap on", r"\[NMW/ConstructionSnap\] enabled True"),
       ("part snapped in the design frame", r"\[NMW/ConstructionSnap\] \[DEBUG\] .* snapped in the design frame"),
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
    """Sets logLevel in the ConstructionSnap node of this mod's settings.cfg in ksp, KSP closed, and leaves every other
    node and line as it is. Stops when the file, the node or its logLevel is not found."""
    path = os.path.join(ksp, THIS_MOD_SETTINGS)
    if not os.path.isfile(path):
        raise SystemExit("no %s: this mod is not installed" % path)
    with open(path, encoding="utf-8", newline="") as f:
        lines = f.readlines()
    node = next((i for i, line in enumerate(lines) if line.strip() == "ConstructionSnap"), None)
    if node is None or node + 1 >= len(lines) or lines[node + 1].strip() != "{":
        raise SystemExit("%s: no ConstructionSnap node" % path)
    for i in range(node + 2, len(lines)):
        if lines[i].strip() == "}":
            break
        match = re.match(r"^(\s*logLevel\s*=\s*)(\S+)(\s*)$", lines[i])
        if match:
            lines[i] = match.group(1) + level + match.group(3)
            with open(path, "w", encoding="utf-8", newline="") as f:
                f.writelines(lines)
            ksptest.say("%s: logLevel = %s in the ConstructionSnap node (was %s)"
                        % (THIS_MOD_SETTINGS.replace(os.sep, "/"), level, match.group(2)))
            return
    raise SystemExit("%s: no logLevel in the ConstructionSnap node" % path)


def set_snap(ksp, on):
    """Sets VAB_USE_ANGLE_SNAP, the snapping of the gizmos (the editors' and EVA construction mode's alike), in the
    settings.cfg of ksp, KSP closed, and leaves every other line as it is. Stops when the line is not found."""
    if ksptest.ksp_running():
        raise SystemExit("quit KSP first: it writes settings.cfg back as it quits")
    path = os.path.join(ksp, "settings.cfg")
    with open(path, encoding="utf-8", newline="") as f:
        lines = f.readlines()
    for i, line in enumerate(lines):
        match = re.match(r"^(VAB_USE_ANGLE_SNAP\s*=\s*)(\S+)(\s*)$", line)
        if match:
            lines[i] = match.group(1) + str(on) + match.group(3)
            with open(path, "w", encoding="utf-8", newline="") as f:
                f.writelines(lines)
            ksptest.say("settings.cfg: VAB_USE_ANGLE_SNAP = %s (was %s)" % (on, match.group(2)))
            return
    raise SystemExit("%s: no VAB_USE_ANGLE_SNAP" % path)


def setup_page(description, page):
    """The setup of a page: GROUP.setup_page; then snapping on in the settings.cfg it wrote, the setting this page
    checks; then, on an install with this mod, logLevel = Debug in its ConstructionSnap node."""
    GROUP.setup_page(description, page)
    if "--list-installs" in sys.argv[1:]:
        return
    set_snap(ksptest.ksp_folder(), True)
    import argparse
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument("--install")
    if parser.parse_known_args()[0].install in WITH_THIS_MOD:
        set_log_level(ksptest.ksp_folder())


# --- Playing -----------------------------------------------------------------------------------------------------

def load(folder, save):
    """Loads save, the windows of the Diags hidden, waits until every craft lies still, and turns the camera to the
    arm."""
    ksptest.read("load_save", folder=folder, save=save)
    ksptest.hide_diag_windows()
    ksptest.wait_for_rest(speed=0.005, least=10, most=120)
    ksptest.call("set_camera", **CAMERA)


def read_part(page=CLICK):
    """Reads how each TD-12 of the page sits on its tank with locate_part."""
    for part in READ[page]:
        ksptest.read("locate_part", part=part)


def select(part):
    """Clicks the part with the mouse, as a player does, where locate_part says the game sees the pointer over it, and
    once more a second later when the game took no notice (a panel just opened again may let the first click through:
    seen once in a run of two-arms, the same point selecting the part in the run before); each try is written to the
    raw log. Stops when it is not the part selected then."""
    for attempt in (1, 2):
        located = ksptest.call("locate_part", part=part)
        if located["shown"] < 0.5 or not located.get("point"):
            raise SystemExit("part %d hardly shows (%.2f): the camera does not see it" % (part, located["shown"]))
        ksptest.call("mouse_click", x=located["point"]["x"], y=located["point"]["y"])
        ksptest.wait(0.5)
        selected = ksptest.call("construction_tool")["selectedPart"]
        if selected == part or attempt == 2:
            break
        ksptest.entry("select missed", {"part": part, "point": located["point"], "selected": selected})
        ksptest.wait(1)
    ksptest.entry("select", {"part": part, "point": located["point"], "selected": selected, "tries": attempt})
    if selected != part:
        raise SystemExit("clicked part %d, selected %s" % (part, selected))


def open_tool(tool):
    """Opens the construction panel, then picks tool, and checks the game took it. The game refuses Move and Rotate,
    and puts its tools back on Place, while the gizmo tools are input-locked: seen in runs of two-arms, right after the
    camera was turned, for over a second (the click then picked the part up instead of selecting it). Picks it again
    every half second for 5 s at most; stops when it still does not take."""
    ksptest.read("construction_tool", panel="open")
    for attempt in range(10):
        answer = ksptest.read("construction_tool", tool=tool)
        if (answer.get("tool") or "").lower() == tool:
            return
        ksptest.wait(0.5)
    raise SystemExit("the construction panel stays on %s: the %s tool did not take" % (answer.get("tool"), tool))


def close_panel():
    """Closes the construction panel. After a gizmo, the game may have closed it already: the tool then answers an
    error, and the part was released all the same."""
    try:
        ksptest.read("construction_tool", panel="close")
    except RuntimeError as error:
        ksptest.entry("close", {"error": str(error)})


def click(tool, folder):
    """With tool (move or rotate): open the panel, click the TD-12, the gizmo in Absolute mode, click a handle without
    dragging (twice with the Move tool: the second click shows whether the first left the part on the grid); release
    it with the Place tool, wait until every craft lies still, read it, close the panel."""
    ksptest.section(tool)
    open_tool(tool)
    select(EDITED_PART)
    ksptest.read("construction_tool", space="absolute")
    for _ in range(2 if tool == "move" else 1):
        if tool == "move":
            ksptest.read("construction_gizmo", axis="y", distance=0)
        else:
            ksptest.read("construction_gizmo", axis="x", angle=0)
    ksptest.section("released after %s" % tool)
    ksptest.read("construction_tool", tool="place")
    ksptest.wait_for_rest(speed=0.005, least=5, most=120)
    read_part()
    close_panel()


def click_arms(page, tool):
    """For each TD-12 of the page two-arms, east then west: its own camera, the panel open with tool, a click on it, its
    gizmo in Absolute mode, a handle clicked without dragging (twice with the Move tool, once with the Rotate tool);
    released with the Place tool, every craft still, both read again, the panel closed."""
    for label, part, _, camera in ARMS:
        ksptest.section("%s %s" % (tool, label))
        open_tool(tool)
        ksptest.call("set_camera", **camera)
        select(part)
        ksptest.read("construction_tool", space="absolute")
        for _ in range(2 if tool == "move" else 1):
            if tool == "move":
                ksptest.read("construction_gizmo", axis="y", distance=0)
            else:
                ksptest.read("construction_gizmo", axis="x", angle=0)
        ksptest.section("released after %s %s" % (tool, label))
        ksptest.read("construction_tool", tool="place")
        ksptest.wait_for_rest(speed=0.005, least=5, most=120)
        read_part(page)
        close_panel()


def play_two_arms(options, page):
    """Plays the protocol of the page two-arms on the save of its install: read both TD-12s; click each with the Move
    tool (click_arms); load the save again, read both; click each with the Rotate tool."""
    save, = SAVES[page][options.install]
    folder = GROUP.folder(options)
    ksptest.begin(options)
    ksptest.open_game(folder)

    ksptest.section("load")
    load(folder, save)
    ksptest.section("start")
    read_part(page)
    click_arms(page, "move")

    ksptest.section("reload")
    load(folder, save)
    ksptest.section("start again")
    read_part(page)
    click_arms(page, "rotate")
    ksptest.finish(options)


def play(options, page):
    """Plays the protocol of the page on the save of its install. The page click: read the TD-12; click it with the
    Move tool; load the save again; click it with the Rotate tool. The page two-arms: play_two_arms."""
    if page == TWO_ARMS:
        play_two_arms(options, page)
        return
    save, = SAVES[page][options.install]
    folder = GROUP.folder(options)
    ksptest.begin(options)
    ksptest.open_game(folder)

    ksptest.section("load")
    load(folder, save)
    ksptest.section("start")
    read_part()
    click("move", folder)

    ksptest.section("reload")
    load(folder, save)
    ksptest.section("start again")
    read_part()
    click("rotate", folder)
    ksptest.finish(options)


# --- Extracting --------------------------------------------------------------------------------------------------

READINGS = [("start", "at the start"), ("released after move", "after the Move click"),
            ("start again", "loaded again"), ("released after rotate", "after the Rotate click")]


def located(entries, part):
    """The answer of locate_part for part in the entries of a section, None when not read."""
    return next((e["data"] for e in entries
                 if e["source"] == "locate_part" and e.get("args", {}).get("part") == part), None)


def sitting(attachment):
    """(along the arm in m, aside in mm, angle in degrees) of the TD-12 on the tank, from its attachment; None each
    when not read. Along: its y in the tank's frame; aside: its distance from the tank's axis."""
    position = (attachment or {}).get("position")
    if not position:
        return None, None, (attachment or {}).get("nodeAngle")
    return position["y"], math.hypot(position["x"], position["z"]) * 1000, attachment.get("nodeAngle")


def text(value, unit, digits=2):
    if value is None:
        return "none"
    return ("%." + str(digits) + "f") % value + ("" if unit == "°" else " ") + unit


def extract(raw, log):
    """The Markdown of a run: the clicks, how the TD-12 sits on the tank at each reading; then a section the page does
    not show, for the non-regression tests only (validate.py reads every table)."""
    sections = dict(ksptest.parse_log(raw))

    print("## The clicks")
    print()
    rows = []
    for tool in ("move", "rotate"):
        n = 0
        for e in sections.get(tool, []):
            if e["source"] != "construction_gizmo":
                continue
            n += 1
            d = e["data"]
            if d["tool"] == "Move":
                done = math.hypot(d["moved"], d["movedOffAxis"]) * 1000
                rows.append(["Move", str(n), d["coordSpace"], "on" if d["snap"] else "off", text(done, "mm"), "—"])
            else:
                rows.append(["Rotate", str(n), d["coordSpace"], "on" if d["snap"] else "off", "—",
                             text(abs(d["rotated"]), "°")])
    print(ksptest.table(["tool", "click", "gizmo", "snapping", "moved", "turned"], rows))
    print()

    print("## The TD-12 on its tank")
    print()
    rows = []
    for title, name in READINGS:
        along, aside, angle = sitting((located(sections.get(title, []), EDITED_PART) or {}).get("attachment"))
        rows.append([name, text(along, "m", 4), text(aside, "mm"), text(angle, "°")])
    print(ksptest.table(["", "along the arm", "aside the axis", "angle between the nodes"], rows))
    print()

    print("## Non-regression only")
    print()
    print("### KSP.log")
    print()
    print(ksptest.table(["line", "count"], [[name, len(ksptest.log_lines(log, pattern))] for name, pattern in LOG]))
    print()
    print("### Selected")
    print()
    print(ksptest.table(["tool", "part", "selected", "space"], [
        [tool, e["data"]["part"], e["data"]["selected"],
         next((x["data"].get("space") for x in sections.get(tool, [])
               if x["source"] == "construction_tool" and x.get("args", {}).get("space")), "none")]
        for tool in ("move", "rotate") for e in sections.get(tool, []) if e["source"] == "select"]))
    print()
    print("### Rest")
    print()
    rows = []
    for title in ("load", "released after move", "reload", "released after rotate"):
        rest = [e["data"] for e in sections.get(title, []) if e["source"] == "rest"]
        rows.append([title] + (["none" if rest[-1].get("timeout") else rest[-1]["seconds"]] if rest else ["none"]))
    print(ksptest.table(["when", "seconds"], rows))


# --- Validating --------------------------------------------------------------------------------------------------

REST_MAX_S = 120
# The craft of every save, on the launch pad: Bill Kerman (one part) and the arm (nine; two arms: eleven).
SITUATIONS = ("LANDED", "PRELAUNCH")
CRAFT = {"Bill Kerman": 1, ARM_VESSEL: 9}
CRAFTS = {CLICK: CRAFT, TWO_ARMS: {"Bill Kerman": 1, "Flex-Arms": 11}}


def read_markdown(path):
    with open(path, encoding="utf-8") as f:
        return ksptest.read_tables(f.read())


def first(cell):
    """The number a cell starts with: "0.700 m" → 0.7, "12.30°" → 12.3; None when it holds none."""
    return ksptest.number((cell or "").split(" ")[0].rstrip("°"))


def check_common(checks, tables, install):
    """The claims that do not depend on what this mod promises: the protocol ran as written."""
    fixed = install in WITH_THIS_MOD
    log = {row["line"]: row["count"] for row in tables.get("KSP.log", [[]])[0]}
    wanted = "1" if fixed else "0"
    checks.check("KSP.log: Construction Snap on %s time(s)" % wanted, log.get("Construction Snap on") == wanted,
                 fix=fixed, detail=log.get("Construction Snap on", "not read"))
    checks.check("KSP.log: two loads of a save", log.get("initializing flight mode") == "2",
                 detail=log.get("initializing flight mode", "not read"))
    selected = tables.get("Selected", [[]])[0]
    checks.check("each click selects the TD-12, its gizmo in Absolute mode",
                 len(selected) == 2 and all(r["part"] == r["selected"] == str(EDITED_PART) and r["space"] == "absolute"
                                            for r in selected),
                 detail=", ".join("%s %s → %s %s" % (r["tool"], r["part"], r["selected"], r["space"])
                                  for r in selected) or "none")
    clicks = tables.get("The clicks", [[]])[0]
    checks.check("three clicks without a drag, in Absolute mode, snapping on",
                 [r["tool"] for r in clicks] == ["Move", "Move", "Rotate"]
                 and all(r["gizmo"] == "World" and r["snapping"] == "on" for r in clicks),
                 detail="; ".join("%s %s %s %s" % (r["tool"], r["click"], r["gizmo"], r["snapping"]) for r in clicks))
    rest = tables.get("Rest", [[]])[0]
    slow = [r["when"] for r in rest if (ksptest.number(r["seconds"]) or REST_MAX_S + 1) > REST_MAX_S]
    checks.check("every craft comes to rest at each wait", len(rest) == 4 and not slow,
                 detail="not at rest: %s" % (", ".join(slow) or "none"))
    return log


def clicks(tables):
    """[(tool, moved mm, turned deg)] from the table of the clicks (None where not read)."""
    return [(r["tool"], first(r["moved"]), first(r["turned"])) for r in tables.get("The clicks", [[]])[0]]


def readings(tables):
    """{reading: (along m, aside mm, angle deg)} from the table of the TD-12 on its tank (None where not read)."""
    return {r[""]: (first(r["along the arm"]), first(r["aside the axis"]), first(r["angle between the nodes"]))
            for r in tables.get("The TD-12 on its tank", [[]])[0]}


# --- The page two-arms -------------------------------------------------------------------------------------------

TWO_ARMS_READINGS = ([("start", "at the start")]
                     + [("released after move " + label, "after the Move clicks on the %s TD-12" % label)
                        for label, _, _, _ in ARMS]
                     + [("start again", "loaded again")]
                     + [("released after rotate " + label, "after the Rotate click on the %s TD-12" % label)
                        for label, _, _, _ in ARMS])
TOOLS = ("move", "rotate")


def extract_two_arms(raw, log):
    """The Markdown of a run of the page two-arms: the clicks, how each TD-12 sits on its tank at each reading; then a
    section the page does not show, for the non-regression tests only."""
    sections = dict(ksptest.parse_log(raw))

    print("## The clicks")
    print()
    rows = []
    for tool in TOOLS:
        for label, _, _, _ in ARMS:
            n = 0
            for e in sections.get("%s %s" % (tool, label), []):
                if e["source"] != "construction_gizmo":
                    continue
                n += 1
                d = e["data"]
                if d["tool"] == "Move":
                    rows.append(["Move", label, str(n), d["coordSpace"], "on" if d["snap"] else "off",
                                 text(math.hypot(d["moved"], d["movedOffAxis"]) * 1000, "mm"), "—"])
                else:
                    rows.append(["Rotate", label, str(n), d["coordSpace"], "on" if d["snap"] else "off", "—",
                                 text(abs(d["rotated"]), "°")])
    print(ksptest.table(["tool", "TD-12", "click", "gizmo", "snapping", "moved", "turned"], rows))
    print()

    print("## The TD-12s on their tanks")
    print()
    rows = []
    for title, name in TWO_ARMS_READINGS:
        for label, part, _, _ in ARMS:
            along, aside, angle = sitting((located(sections.get(title, []), part) or {}).get("attachment"))
            rows.append([name, label, text(along, "m", 4), text(aside, "mm"), text(angle, "°")])
    print(ksptest.table(["", "TD-12", "along the arm", "aside the axis", "angle between the nodes"], rows))
    print()

    print("## Non-regression only")
    print()
    print("### KSP.log")
    print()
    print(ksptest.table(["line", "count"], [[name, len(ksptest.log_lines(log, pattern))] for name, pattern in LOG]))
    print()
    print("### Selected")
    print()
    print(ksptest.table(["tool", "TD-12", "part", "selected", "space"], [
        [tool, label, e["data"]["part"], e["data"]["selected"],
         next((x["data"].get("space") for x in sections.get("%s %s" % (tool, label), [])
               if x["source"] == "construction_tool" and x.get("args", {}).get("space")), "none")]
        for tool in TOOLS for label, _, _, _ in ARMS for e in sections.get("%s %s" % (tool, label), [])
        if e["source"] == "select"]))
    print()
    print("### Rest")
    print()
    rows = []
    for title in (["load"] + ["released after move " + label for label, _, _, _ in ARMS] + ["reload"]
                  + ["released after rotate " + label for label, _, _, _ in ARMS]):
        rest = [e["data"] for e in sections.get(title, []) if e["source"] == "rest"]
        rows.append([title] + (["none" if rest[-1].get("timeout") else rest[-1]["seconds"]] if rest else ["none"]))
    print(ksptest.table(["when", "seconds"], rows))


def check_two_arms_common(checks, tables, install):
    """The claims of the page two-arms that do not depend on what this mod promises: the protocol ran as written."""
    fixed = install in WITH_THIS_MOD
    log = {row["line"]: row["count"] for row in tables.get("KSP.log", [[]])[0]}
    wanted = "1" if fixed else "0"
    checks.check("KSP.log: Construction Snap on %s time(s)" % wanted, log.get("Construction Snap on") == wanted,
                 fix=fixed, detail=log.get("Construction Snap on", "not read"))
    checks.check("KSP.log: two loads of a save", log.get("initializing flight mode") == "2",
                 detail=log.get("initializing flight mode", "not read"))
    parts = {label: part for label, part, _, _ in ARMS}
    selected = tables.get("Selected", [[]])[0]
    checks.check("each click selects its TD-12, its gizmo in Absolute mode",
                 len(selected) == len(TOOLS) * len(ARMS)
                 and all(r["part"] == r["selected"] == str(parts[r["TD-12"]]) and r["space"] == "absolute"
                         for r in selected),
                 detail=", ".join("%s %s %s → %s %s" % (r["tool"], r["TD-12"], r["part"], r["selected"], r["space"])
                                  for r in selected) or "none")
    done = tables.get("The clicks", [[]])[0]
    wanted_clicks = ([("Move", label, n) for label, _, _, _ in ARMS for n in "12"]
                     + [("Rotate", label, "1") for label, _, _, _ in ARMS])
    checks.check("two Move clicks then one Rotate click on each TD-12, without a drag, in Absolute mode, snapping on",
                 [(r["tool"], r["TD-12"], r["click"]) for r in done] == wanted_clicks
                 and all(r["gizmo"] == "World" and r["snapping"] == "on" for r in done),
                 detail="; ".join("%s %s %s %s %s" % (r["tool"], r["TD-12"], r["click"], r["gizmo"], r["snapping"])
                                  for r in done))
    rest = tables.get("Rest", [[]])[0]
    slow = [r["when"] for r in rest if (ksptest.number(r["seconds"]) or REST_MAX_S + 1) > REST_MAX_S]
    checks.check("every craft comes to rest at each wait", len(rest) == 2 + 2 * len(ARMS) and not slow,
                 detail="not at rest: %s" % (", ".join(slow) or "none"))
    return log


def two_arms_readings(tables):
    """{(reading, TD-12): (along m, aside mm, angle deg)} from the table of the TD-12s on their tanks."""
    return {(r[""], r["TD-12"]): (first(r["along the arm"]), first(r["aside the axis"]),
                                  first(r["angle between the nodes"]))
            for r in tables.get("The TD-12s on their tanks", [[]])[0]}


def two_arms_clicks(tables):
    """{(tool, TD-12, click): (moved mm, turned deg)} from the table of the clicks."""
    return {(r["tool"], r["TD-12"], r["click"]): (first(r["moved"]), first(r["turned"]))
            for r in tables.get("The clicks", [[]])[0]}
