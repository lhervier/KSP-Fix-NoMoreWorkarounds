"""What the scripts of the "Checked" pages of the construction group share, on top of ksptest.py: this mod's settings
(a fix's logLevel, the snapping of the gizmos), the setup of a page, loading a save, the construction panel and its
tools, a click on a part, and reading the Markdown of an extraction back.

The module of each fix (construction-*/automation/construction<fix>.py) imports it and keeps what is its own: its
scene, its node, its gestures, its tables. It finds it here:

    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
    import construction
"""
import argparse
import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import ksptest  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
WITH_THIS_MOD = {"fix"}
THIS_MOD_SETTINGS = os.path.join("GameData", "KSPFixNoMoreWorkarounds", "PluginData", "settings.cfg")


def terrain_module():
    """terrain.py, the module of the tests of the ground: what it takes out of a save (strip_this_mod), for the saves
    _setup makes again with this mod."""
    folder = os.path.join(HERE, "..", "ground", "terrain", "automation")
    if folder not in sys.path:
        sys.path.insert(0, folder)
    import terrain
    return terrain


# --- Setting up --------------------------------------------------------------------------------------------------

def set_log_level(ksp, node_name, level="Debug"):
    """Sets logLevel in the node node_name of this mod's settings.cfg in ksp, KSP closed, and leaves every other node
    and line as it is. Stops when the file, the node or its logLevel is not found."""
    path = os.path.join(ksp, THIS_MOD_SETTINGS)
    if not os.path.isfile(path):
        raise SystemExit("no %s: this mod is not installed" % path)
    with open(path, encoding="utf-8", newline="") as f:
        lines = f.readlines()
    node = next((i for i, line in enumerate(lines) if line.strip() == node_name), None)
    if node is None or node + 1 >= len(lines) or lines[node + 1].strip() != "{":
        raise SystemExit("%s: no %s node" % (path, node_name))
    for i in range(node + 2, len(lines)):
        if lines[i].strip() == "}":
            break
        match = re.match(r"^(\s*logLevel\s*=\s*)(\S+)(\s*)$", lines[i])
        if match:
            lines[i] = match.group(1) + level + match.group(3)
            with open(path, "w", encoding="utf-8", newline="") as f:
                f.writelines(lines)
            ksptest.say("%s: logLevel = %s in the %s node (was %s)"
                        % (THIS_MOD_SETTINGS.replace(os.sep, "/"), level, node_name, match.group(2)))
            return
    raise SystemExit("%s: no logLevel in the %s node" % (path, node_name))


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


def setup_page(group, description, page, node_name, snap=None):
    """The setup of a page: group.setup_page; then, when snap is True or False, the snapping of the gizmos set so in
    the settings.cfg it wrote; then, on an install with this mod, logLevel = Debug in its node node_name. With
    --no-install too: the mods are those another page put, its settings maybe at their defaults."""
    group.setup_page(description, page)
    if "--list-installs" in sys.argv[1:]:
        return
    if snap is not None:
        set_snap(ksptest.ksp_folder(), snap)
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument("--install")
    if parser.parse_known_args()[0].install in WITH_THIS_MOD:
        set_log_level(ksptest.ksp_folder(), node_name)


# --- Playing -----------------------------------------------------------------------------------------------------

def load(folder, save, camera=None):
    """Loads save, the windows of the Diags hidden, waits until every craft lies still, then turns the camera as
    camera says (the arguments of set_camera), when given."""
    ksptest.read("load_save", folder=folder, save=save)
    ksptest.hide_diag_windows()
    ksptest.wait_for_rest(speed=0.005, least=10, most=120)
    if camera:
        ksptest.call("set_camera", **camera)


def pick(tool):
    """Picks tool, as the button of the construction panel does, and returns the tool the game is on then."""
    return (ksptest.read("construction_tool", tool=tool).get("tool") or "").lower()


def open_tool(tool):
    """Opens the construction panel, then picks tool, and checks the game took it. The game refuses Move and Rotate,
    and puts its tools back on Place, while the gizmo tools are input-locked (seen in the runs of Construction Snap,
    right after the camera was turned, for over a second). Picks it again every half second for 5 s at most; stops
    when it still does not take. Only before a part is selected: a refused pick with a part selected would release
    it, which the validation sees in the tools the game was on."""
    ksptest.read("construction_tool", panel="open")
    for _ in range(10):
        taken = pick(tool)
        if taken == tool:
            return
        ksptest.wait(0.5)
    raise SystemExit("the construction panel stays on %s: the %s tool did not take" % (taken, tool))


def select(part, distance=None, aside=None, tries=2):
    """Clicks the part with the mouse, as a player does, where locate_part says the game sees the pointer over it.

    distance given: the camera first aimed at the part as its Aim Camera button does, that far away, and turned to
    where it shows best (find_view); otherwise the camera is left as it is, and the part must show for half of it at
    least. With tries 2, once more a second later when the game took no notice (a panel just opened again may let
    the first click through). aside given: the pointer then goes there, off the gizmo, which, under the pointer,
    keeps the game from switching tools. Each try is written to the raw log. Stops when it is not the part selected
    then."""
    if distance is not None:
        ksptest.call("aim_camera", part=part)
        ksptest.call("set_camera", distance=distance)
    for attempt in range(1, tries + 1):
        if distance is not None:
            located = ksptest.call("locate_part", part=part, find_view=True)
            if not located.get("point"):
                raise SystemExit("part %d does not show anywhere the camera was turned" % part)
        else:
            located = ksptest.call("locate_part", part=part)
            if located["shown"] < 0.5 or not located.get("point"):
                raise SystemExit("part %d hardly shows (%.2f): the camera does not see it" % (part, located["shown"]))
        ksptest.call("mouse_click", x=located["point"]["x"], y=located["point"]["y"])
        ksptest.wait(0.5)
        selected = ksptest.call("construction_tool")["selectedPart"]
        if selected == part or attempt == tries:
            break
        ksptest.entry("select missed", {"part": part, "point": located["point"], "selected": selected})
        ksptest.wait(1)
    if aside is not None:
        ksptest.call("mouse_move", x=aside[0], y=aside[1])
    data = {"part": part, "point": located["point"], "selected": selected}
    if tries > 1:
        data["tries"] = attempt
    ksptest.entry("select", data)
    if selected != part:
        raise SystemExit("clicked part %d, selected %s" % (part, selected))


def close_panel():
    """Closes the construction panel. After a gizmo, the game may have closed it already: the tool then answers an
    error, and the part was released all the same."""
    try:
        ksptest.read("construction_tool", panel="close")
    except RuntimeError as error:
        ksptest.entry("close", {"error": str(error)})


# --- Validating --------------------------------------------------------------------------------------------------

def read_markdown(path):
    """The tables of the Markdown of an extraction, as ksptest.read_tables gives them."""
    with open(path, encoding="utf-8") as f:
        return ksptest.read_tables(f.read())


def first(cell):
    """The number a cell starts with: "0.700 m" → 0.7, "9.1°" → 9.1, "1 of 1" → 1; None when it holds none."""
    return ksptest.number((cell or "").split(" ")[0].rstrip("°"))
