"""What the scripts of "Checking Construction Drift" share, on top of ksptest.py: the installs, the game and its saves,
the arm and its parts, and the protocols of its three pages, each played twice over, the game saved and loaded again
after each round: translate and rotate, a part at the end of a sagging arm edited with the gizmo of the Move or the
Rotate tool of EVA construction mode without moving it (dragged, then dragged back), then released; attach, the same
part detached with the Place tool and attached again to its node.

Two installs, one game: stock (without this mod) and fix (with it, as installed), both playing the sandbox game
construction-drift. This mod is checked whole: no install turns one of its fixes off. With this mod, the page sets
logLevel = Debug in its ConstructionDrift node, for KSP.log to tell each saved pose it took and each part it held.

The arm, on the launch pad of Kerbin (Flex-Arm.craft): a full Kerbodyne S3-3600 standing (its root), a HubMax on it,
four Modular Girder Segments sticking out of the hub, a full FL-T400 at their end, a TD-12 decoupler (40 kg, light
enough for an engineer alone on Kerbin) at the end of the tank, and the Mk1 pod Bill Kerman came out of. The arm sags
under the tank by about 150 mm at its end. Bill, an engineer, stands on the pad under it, the active vessel. The
TD-12 is the part the pages edit. Attached again, it is a new part, with a new persistent id: the page attach
finds it by its name.

What the scripts read: how the TD-12 sits on the tank (locate_part, attachment: the gap between their two nodes, and
the angle between them), and the tilt of the tank (locate_part), which tells the sag of the arm.

A script of a page, in a folder of automation/, imports it from there:

    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
    import constructiondrift
    from constructiondrift import ksptest
"""
import argparse
import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
import ksptest  # noqa: E402

AUTOMATION = os.path.dirname(os.path.abspath(__file__))
CHECKING = os.path.join(os.path.dirname(AUTOMATION), "checking")
INSTALLS = {"stock": "mods-stock.txt", "fix": "mods-fix.txt"}
WITH_THIS_MOD = {"fix"}
GAME = "construction-drift"

# The pages, their save made by hand on stock (the starting point: the same scene, copied), and the save steps 2 to 4
# of _setup/setup.py make from it with this mod, which both installs load.
TRANSLATE = "translate"
ROTATE = "rotate"
ATTACH = "attach"
START = {TRANSLATE: "construction-drift-translate", ROTATE: "construction-drift-rotate",
         ATTACH: "construction-drift-attach"}
SAVE_AGAIN = {page: START[page] + "-save-again" for page in START}
# The saves each run writes once the part is released, and loads again: in the game only.
EDITS = 2
EDITED = {page: [START[page] + "-edited-%d" % n for n in range(1, EDITS + 1)] for page in START}

PROVIDED = {GAME: [os.path.join(CHECKING, page, START[page] + ".sfs.zip") for page in START]}
SAVES = {page: {i: [SAVE_AGAIN[page]] for i in INSTALLS} for page in START}

GROUP = ksptest.Group(AUTOMATION, INSTALLS, PROVIDED, SAVES, name=GAME)

# The parts read, by persistent id (list_parts): kept by every save made from the one made by hand.
EDITED_PART = 391200107   # the TD-12, until the page attach attaches it again
TANK = 391200106          # the FL-T400 it sits on
ARM_VESSEL = "Flex-Arm"
TD12 = "Decoupler.1"      # the name of the TD-12, which the page attach finds it by
# The camera once a save is loaded, around Bill: the TD-12 in view, clear of the tank and of the interface.
CAMERA = dict(distance=6, heading=200, pitch=-5)
# The edit of the pages translate and rotate: the TD-12 dragged with the gizmo of a tool along one of its axes, then
# back by as much: it ends where it started. Move: 0.2 m along y, in the Absolute mode the tool opens in. Rotate:
# 15 degrees around x, across the axis of its node, in the Local mode the tool opens in. (tool, axis, amount, the key of
# construction_gizmo for the amount, the one of its answer for what was done, the unit.)
EDITS_BY_PAGE = {TRANSLATE: ("move", "y", 0.2, "distance", "moved", "m"),
                 ROTATE: ("rotate", "x", 15.0, "angle", "rotated", "°")}
GIZMO_PAGES = tuple(EDITS_BY_PAGE)
# The attach: once the TD-12 is held, the pointer moved this many pixels aside and back, for the game to draw the held
# part again where the pointer is: on the node of the tank, where it snaps.
NUDGE_PX = 2

# What this mod writes in KSP.log about this fix: once at startup, then at Debug, for each end of a drag and each part
# held until its joint is made.
LOG = [("Construction Drift on", r"\[NMW/ConstructionDrift\] enabled True"),
       ("saved pose taken from the parent", r"\[NMW/ConstructionDrift\] \[DEBUG\] .* saved pose taken from its parent"),
       ("saved pose taken at an attach",
        r"\[NMW/ConstructionDrift\] \[DEBUG\] .* attached: saved pose taken from its parent"),
       ("part held until its joint", r"\[NMW/ConstructionDrift\] \[DEBUG\] .* held still until its joint is made"),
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
    """Sets logLevel in the ConstructionDrift node of this mod's settings.cfg in ksp, KSP closed, and leaves every
    other node and line as it is. Stops when the file, the node or its logLevel is not found."""
    path = os.path.join(ksp, THIS_MOD_SETTINGS)
    if not os.path.isfile(path):
        raise SystemExit("no %s: this mod is not installed" % path)
    with open(path, encoding="utf-8", newline="") as f:
        lines = f.readlines()
    node = next((i for i, line in enumerate(lines) if line.strip() == "ConstructionDrift"), None)
    if node is None or node + 1 >= len(lines) or lines[node + 1].strip() != "{":
        raise SystemExit("%s: no ConstructionDrift node" % path)
    for i in range(node + 2, len(lines)):
        if lines[i].strip() == "}":
            break
        match = re.match(r"^(\s*logLevel\s*=\s*)(\S+)(\s*)$", lines[i])
        if match:
            lines[i] = match.group(1) + level + match.group(3)
            with open(path, "w", encoding="utf-8", newline="") as f:
                f.writelines(lines)
            ksptest.say("%s: logLevel = %s in the ConstructionDrift node (was %s)"
                        % (THIS_MOD_SETTINGS.replace(os.sep, "/"), level, match.group(2)))
            return
    raise SystemExit("%s: no logLevel in the ConstructionDrift node" % path)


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
    """The setup of a page: GROUP.setup_page; then snapping off in the settings.cfg it wrote: with it, the gizmo in
    Absolute mode moves the part at the first click, against the axes of the world, and the drag back would not bring
    it where it was; then, on an install with this mod, logLevel = Debug in its ConstructionDrift node."""
    GROUP.setup_page(description, page)
    if "--list-installs" in sys.argv[1:]:
        return
    set_snap(ksptest.ksp_folder(), False)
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


def read_part(part=EDITED_PART):
    """Reads the TD-12, part (how it sits on the tank), and the tank (its tilt: the sag of the arm) with locate_part."""
    ksptest.read("locate_part", part=part)
    ksptest.read("locate_part", part=TANK)


def td12():
    """The persistent id of the TD-12 on the arm (list_parts); None when the arm holds none, stops when it holds
    more."""
    found = [p["id"] for p in ksptest.call("list_parts", vessel=ARM_VESSEL) if p["name"] == TD12]
    if len(found) > 1:
        raise SystemExit("the arm holds %d TD-12" % len(found))
    return found[0] if found else None


def select(part):
    """Clicks the part with the mouse, as a player does, where locate_part says the game sees the pointer over it;
    stops when it is not the part selected then."""
    located = ksptest.call("locate_part", part=part)
    if located["shown"] < 0.5 or not located.get("point"):
        raise SystemExit("part %d hardly shows (%.2f): the camera does not see it" % (part, located["shown"]))
    ksptest.call("mouse_click", x=located["point"]["x"], y=located["point"]["y"])
    ksptest.wait(0.5)
    selected = ksptest.call("construction_tool")["selectedPart"]
    ksptest.entry("select", {"part": part, "point": located["point"], "selected": selected})
    if selected != part:
        raise SystemExit("clicked part %d, selected %s" % (part, selected))


def close_panel():
    """Closes the construction panel. After a gizmo, the game may have closed it already: the tool then answers an
    error, and the part was released all the same."""
    try:
        ksptest.read("construction_tool", panel="close")
    except RuntimeError as error:
        ksptest.entry("close", {"error": str(error)})


def edit_once(n, page):
    """One round of the page translate or rotate: open the construction panel with its tool, click the TD-12, drag it
    with the gizmo and back by as much; release it with the Place tool, wait until every craft lies still, read it."""
    tool, axis, amount, key = EDITS_BY_PAGE[page][:4]
    ksptest.section("edit %d" % n)
    ksptest.read("construction_tool", panel="open", tool=tool)
    select(EDITED_PART)
    ksptest.read("construction_gizmo", axis=axis, **{key: amount})
    ksptest.read("construction_gizmo", axis=axis, **{key: -amount})

    ksptest.section("released %d" % n)
    ksptest.read("construction_tool", tool="place")
    ksptest.wait_for_rest(speed=0.005, least=5, most=120)
    read_part()


def attach_once(n):
    """One round of the page attach: open the construction panel with the Place tool, click the TD-12, which detaches
    it into Bill's hands where it was; move the pointer aside and back, for the held part to snap on the node of the
    tank, and click there: the TD-12 is attached again, a new part. Wait until every craft lies still, read it."""
    ksptest.section("attach %d" % n)
    ksptest.read("construction_tool", panel="open", tool="place")
    part = td12()
    located = ksptest.call("locate_part", part=part)
    if located["shown"] < 0.5 or not located.get("point"):
        raise SystemExit("the TD-12 hardly shows (%.2f): the camera does not see it" % located["shown"])
    x, y = located["point"]["x"], located["point"]["y"]
    ksptest.call("mouse_click", x=x, y=y)
    ksptest.wait(0.5)
    held = ksptest.call("construction_tool")["selectedPart"]
    left = td12()
    ksptest.entry("detach", {"part": part, "point": located["point"], "held": held, "left on the arm": left})
    if held != part or left is not None:
        raise SystemExit("clicked the TD-12 %d: held %s, TD-12 left on the arm %s" % (part, held, left))
    ksptest.call("mouse_move", x=x + NUDGE_PX, y=y + NUDGE_PX // 2)
    ksptest.call("mouse_move", x=x, y=y)
    ksptest.wait(0.3)
    ksptest.call("mouse_click", x=x, y=y)
    ksptest.wait(0.5)
    attached = td12()
    ksptest.entry("attach", {"before": part, "attached": attached,
                             "held": ksptest.call("construction_tool")["selectedPart"]})
    if attached is None:
        raise SystemExit("clicked to attach the TD-12: the arm holds none")

    ksptest.section("attached %d" % n)
    ksptest.wait_for_rest(speed=0.005, least=5, most=120)
    read_part(attached)
    return attached


def play(options, page):
    """Plays the protocol of the page on the save of its install, twice over: a round of the page (edit_once or
    attach_once), then close the panel, save the game, load that save, read it. The TD-12 is read at the start too."""
    save, = SAVES[page][options.install]
    folder = GROUP.folder(options)
    ksptest.begin(options)
    ksptest.open_game(folder)

    ksptest.section("load")
    load(folder, save)
    ksptest.section("start")
    read_part()

    part = EDITED_PART
    for n, edited in enumerate(EDITED[page], start=1):
        if page == ATTACH:
            part = attach_once(n)
        else:
            edit_once(n, page)
        close_panel()

        ksptest.section("save %d" % n)
        ksptest.save_game(folder, edited)

        ksptest.section("reload %d" % n)
        load(folder, edited)
        ksptest.section("reloaded %d" % n)
        read_part(part)
    ksptest.finish(options)


# --- Extracting --------------------------------------------------------------------------------------------------

# The sections read on each page, and their names in the tables.
READ_TITLES = {TRANSLATE: (("released %d", "edit %d, released"), ("reloaded %d", "edit %d, loaded again")),
               ROTATE: (("released %d", "edit %d, released"), ("reloaded %d", "edit %d, loaded again")),
               ATTACH: (("attached %d", "attach %d, attached"), ("reloaded %d", "attach %d, loaded again"))}
READINGS = {page: [("start", "at the start")] + [(title % n, name % n) for n in range(1, EDITS + 1)
                                                 for title, name in READ_TITLES[page]] for page in READ_TITLES}


def located(entries, part=None):
    """The answer of locate_part for part in the entries of a section, None when not read; part None: the TD-12,
    whatever its id (the part read that is not the tank)."""
    return next((e["data"] for e in entries if e["source"] == "locate_part"
                 and (e.get("args", {}).get("part") == part if part is not None
                      else e.get("args", {}).get("part") != TANK)), None)


def amount(value, unit):
    """A distance of a gizmo in metres ("0.200 m"), or an angle in degrees ("15.00°")."""
    return "%.3f m" % value if unit == "m" else "%.2f°" % value


def millimetres(value):
    return "none" if value is None else "%.2f mm" % value


def degrees(value):
    return "none" if value is None else "%.2f°" % value


def extract(raw, log, page):
    """The Markdown of a run of page: the gizmos (translate, rotate) or the clicks (attach), how the TD-12 sits on the
    tank at each reading, the sag of the arm; then a section the page does not show, for the non-regression tests only
    (validate.py reads every table)."""
    sections = dict(ksptest.parse_log(raw))

    if page == ATTACH:
        print("## The clicks")
        print()
        rows = []
        for n in range(1, EDITS + 1):
            entries = sections.get("attach %d" % n, [])
            detach = next((e["data"] for e in entries if e["source"] == "detach"), {})
            attach = next((e["data"] for e in entries if e["source"] == "attach"), {})
            rows.append([str(n), detach.get("part", "none"), detach.get("held", "none"),
                         detach.get("left on the arm") or "none", attach.get("attached") or "none"])
        print(ksptest.table(["attach", "TD-12 clicked", "held", "TD-12 left on the arm", "TD-12 attached"], rows))
        print()
    else:
        print("## The gizmos")
        print()
        key, done, unit = EDITS_BY_PAGE[page][3:]
        rows = []
        for n in range(1, EDITS + 1):
            for e in sections.get("edit %d" % n, []):
                if e["source"] == "construction_gizmo":
                    d, args = e["data"], e["args"]
                    rows.append([str(n), args["axis"], amount(args[key], unit), amount(d[done], unit),
                                 "on" if d["snap"] else "off"])
        print(ksptest.table(["edit", "axis", "asked", "done", "snapping"], rows))
        print()

    print("## The TD-12 on its tank")
    print()
    rows = []
    for title, name in READINGS[page]:
        part = located(sections.get(title, [])) or {}
        tank = located(sections.get(title, []), TANK) or {}
        attachment = part.get("attachment") or {}
        gap = attachment.get("nodeGap")
        rows.append([name, millimetres(None if gap is None else gap * 1000), degrees(attachment.get("nodeAngle")),
                     degrees(None if tank.get("tilt") is None else tank["tilt"] - 90)])
    print(ksptest.table(["", "gap between the nodes", "angle between the nodes", "sag of the tank"], rows))
    print()

    print("## Non-regression only")
    print()
    print("### KSP.log")
    print()
    print(ksptest.table(["line", "count"], [[name, len(ksptest.log_lines(log, pattern))] for name, pattern in LOG]))
    print()
    if page in GIZMO_PAGES:
        print("### Selected")
        print()
        print(ksptest.table(["part", "selected"], [[e["data"]["part"], e["data"]["selected"]]
                                                    for n in range(1, EDITS + 1)
                                                    for e in sections.get("edit %d" % n, [])
                                                    if e["source"] == "select"]))
        print()
    print("### Attached to")
    print()
    rows = []
    for title, name in READINGS[page]:
        attachment = (located(sections.get(title, [])) or {}).get("attachment") or {}
        rows.append([name, attachment.get("parent", "none"), attachment.get("node", "none"),
                     attachment.get("parentNode", "none")])
    print(ksptest.table(["", "parent", "node", "parent's node"], rows))
    print()
    print("### Rest")
    print()
    rows = []
    for title in ["load"] + [t % n for n in range(1, EDITS + 1)
                             for t in (READ_TITLES[page][0][0], "reload %d")]:
        rest = [e["data"] for e in sections.get(title, []) if e["source"] == "rest"]
        rows.append([title] + (["none" if rest[-1].get("timeout") else rest[-1]["seconds"]] if rest else ["none"]))
    print(ksptest.table(["when", "seconds"], rows))
    print()
    print("### The edited saves on the disk")
    print()
    rows = []
    for n in range(1, EDITS + 1):
        saved = next((e["data"] for e in sections.get("save %d" % n, []) if e["source"] == "file"), {}) or {}
        rows += [[str(n), v["name"], v.get("sit"), len(v["parts"])] for v in saved.get("vessels", [])
                 if v.get("sit") in SITUATIONS]
    print(ksptest.table(["save", "vessel", "situation", "parts"], rows))


# --- Validating --------------------------------------------------------------------------------------------------

REST_MAX_S = 120
# The craft of every save, on the launch pad: Bill Kerman (one part) and the arm (nine).
SITUATIONS = ("LANDED", "PRELAUNCH")
CRAFT = {"Bill Kerman": 1, ARM_VESSEL: 9}


def read_markdown(path):
    with open(path, encoding="utf-8") as f:
        return ksptest.read_tables(f.read())


def first(cell):
    """The number a cell starts with: "0.700 m" → 0.7, "12.30°" → 12.3; None when it holds none."""
    return ksptest.number((cell or "").split(" ")[0].rstrip("°"))


def check_common(checks, tables, install, page):
    """The claims that do not depend on what this mod promises: the protocol of page ran as written."""
    fixed = install in WITH_THIS_MOD
    log = {row["line"]: row["count"] for row in tables.get("KSP.log", [[]])[0]}
    wanted = "1" if fixed else "0"
    checks.check("KSP.log: Construction Drift on %s time(s)" % wanted, log.get("Construction Drift on") == wanted,
                 fix=fixed, detail=log.get("Construction Drift on", "not read"))
    checks.check("KSP.log: %d loads of a save" % (EDITS + 1), log.get("initializing flight mode") == str(EDITS + 1),
                 detail=log.get("initializing flight mode", "not read"))
    if page == ATTACH:
        clicks = tables.get("The clicks", [[]])[0]
        checks.check("each click on the TD-12 detaches it into Bill's hands, and the next attaches a new one",
                     len(clicks) == EDITS and all(
                         r["held"] == r["TD-12 clicked"] and r["TD-12 left on the arm"] == "none"
                         and r["TD-12 attached"] not in ("none", r["TD-12 clicked"]) for r in clicks),
                     detail="; ".join("%s: %s held %s, left %s, attached %s"
                                      % (r["attach"], r["TD-12 clicked"], r["held"], r["TD-12 left on the arm"],
                                         r["TD-12 attached"]) for r in clicks) or "none")
    else:
        selected = tables.get("Selected", [[]])[0]
        checks.check("every click selects the TD-12",
                     len(selected) == EDITS and all(r["part"] == r["selected"] == str(EDITED_PART) for r in selected),
                     detail=", ".join("%s → %s" % (r["part"], r["selected"]) for r in selected) or "none")
        tool, axis, size, _, _, unit = EDITS_BY_PAGE[page]
        # What a drag may miss of what it asked: a millimetre, or a hundredth of a degree.
        slack = 0.001 if unit == "m" else 0.01
        gizmos = tables.get("The gizmos", [[]])[0]
        checks.check("each edit drags the %s gizmo %g%s along %s and back, without snapping"
                     % (tool.capitalize(), size, " m" if unit == "m" else unit, axis),
                     len(gizmos) == 2 * EDITS and all(r["snapping"] == "off" for r in gizmos)
                     and all(r["axis"] == axis for r in gizmos)
                     and all(abs(abs(first(r["asked"]) or 0) - size) < 1e-6 for r in gizmos)
                     and all(abs((first(r["done"]) or 0) - (first(r["asked"]) or 1)) < slack for r in gizmos),
                     detail="; ".join("%s %s→%s %s" % (r["edit"], r["asked"], r["done"], r["snapping"])
                                      for r in gizmos))
    attached = tables.get("Attached to", [[]])[0]
    checks.check("the TD-12 hangs from the tank, node to node, at every reading",
                 len(attached) == len(READINGS[page])
                 and all(r["parent"] == str(TANK) and r["node"] == "bottom" and r["parent's node"] == "top"
                         for r in attached),
                 detail=str(attached))
    rest = tables.get("Rest", [[]])[0]
    slow = [r["when"] for r in rest if (ksptest.number(r["seconds"]) or REST_MAX_S + 1) > REST_MAX_S]
    checks.check("every craft comes to rest at each wait", len(rest) == 1 + 2 * EDITS and not slow,
                 detail="not at rest: %s" % (", ".join(slow) or "none"))
    saved = tables.get("The edited saves on the disk", [[]])[0]
    for n in range(1, EDITS + 1):
        found = {r["vessel"]: r["parts"] for r in saved if r["save"] == str(n)}
        checks.check("edited save %d holds the arm and Bill, on the pad" % n,
                     found == {k: str(v) for k, v in CRAFT.items()}, detail=str(found))
    return log


def readings(tables):
    """{reading: (gap mm, angle deg, sag deg)} from the table of the TD-12 on its tank (None where not read)."""
    return {r[""]: (first(r["gap between the nodes"]), first(r["angle between the nodes"]),
                    first(r["sag of the tank"])) for r in tables.get("The TD-12 on its tank", [[]])[0]}


# The claims of the pages translate and rotate. The arm sags under its tank: the tank leans 1.6 degrees from the
# horizontal, at every reading, on stock and with this mod alike. Below 1 degree, the arm would not be the one of the
# pages.
SAG_MIN_DEG = 1.0
# At the start, the TD-12 sits on the node of its tank to a tenth of a millimetre, its joint holding it there.
START_GAP_MAX_MM = 1
# On stock, a released TD-12 is joined a frame after it is made physical, and falls in between when a physics step
# runs in that frame: 3.9 mm below its node on Kerbin. Above 50 frames per second, many frames run none, and the
# part then does not fall (0.08 mm at the first release of a run of translate, 3.98 mm at the second): no claim on
# stock.
# On stock, loaded again, the TD-12 comes back off its node by the sag of the arm when it was edited: 150 mm at the
# end of this arm. A second edit adds as much again.
DRIFT_MIN_MM = 100
# With this mod, the TD-12 stays on its node, released and loaded again, edit after edit.
STILL_MAX_MM = 1
STILL_MAX_DEG = 0.1


def validate_edits(description, page):
    """The validation of the page translate or rotate (its validate.py, description its first line): the claims of
    check_common, then those of the page on the install named by --install."""
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument("markdown", help="what extract.py wrote")
    parser.add_argument("--install", required=True, choices=sorted(INSTALLS))
    options = parser.parse_args()
    tables = read_markdown(options.markdown)
    checks = ksptest.Checks()
    fixed = options.install in WITH_THIS_MOD

    log = check_common(checks, tables, options.install, page)
    found = readings(tables)
    names = [name for _, name in READINGS[page]]
    unread = [n for n in names if n not in found or None in found[n]]
    checks.check("the TD-12 and its tank read at every reading", not unread,
                 detail="not read: %s" % (", ".join(unread) or "none"))
    if unread:
        checks.exit()
    detail = "; ".join("%s %.2f mm %.2f° (sag %.2f°)" % (n, *found[n]) for n in names)
    checks.check("the arm sags: its tank leans more than %g° at every reading" % SAG_MIN_DEG,
                 all(found[n][2] > SAG_MIN_DEG for n in names), detail=detail)
    start = found[names[0]]
    checks.check("at the start, the TD-12 sits on its node: gap within %g mm" % START_GAP_MAX_MM,
                 start[0] <= START_GAP_MAX_MM, detail="%.2f mm" % start[0])

    released = [found[n] for n in names[1::2]]
    reloaded = [found[n] for n in names[2::2]]
    if not fixed:
        checks.check("loaded again, the TD-12 comes back off its node: gap over %g mm" % DRIFT_MIN_MM,
                     reloaded[0][0] > DRIFT_MIN_MM, detail="%.2f mm" % reloaded[0][0])
        checks.check("after a second edit, loaded again, it is off by %g mm more" % DRIFT_MIN_MM,
                     reloaded[1][0] > reloaded[0][0] + DRIFT_MIN_MM,
                     detail="%.2f mm, then %.2f mm" % (reloaded[0][0], reloaded[1][0]))
    else:
        worst_gap = max(r[0] for r in released + reloaded)
        worst_angle = max(r[1] for r in released + reloaded)
        checks.check("released and loaded again, edit after edit, the TD-12 stays on its node: gap within %g mm, "
                     "angle within %g°" % (STILL_MAX_MM, STILL_MAX_DEG),
                     worst_gap <= STILL_MAX_MM and worst_angle <= STILL_MAX_DEG, fix=True, detail=detail)
        poses = ksptest.number(log.get("saved pose taken from the parent"))
        checks.check("KSP.log: this mod took the saved pose from the parent at each end of a drag (%d)"
                     % (2 * EDITS),
                     poses == 2 * EDITS, fix=True, detail=log.get("saved pose taken from the parent", "not read"))
        held = ksptest.number(log.get("part held until its joint"))
        checks.check("KSP.log: this mod held the part still at each release (%d)" % EDITS,
                     held == EDITS, fix=True, detail=log.get("part held until its joint", "not read"))
    checks.exit()
