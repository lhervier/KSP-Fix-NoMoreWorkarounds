"""What the scripts of "Checking Construction Ground" share, on top of ksptest.py: the installs, the game and its saves,
the base and its parts, and the protocol of both pages: a truss segment of a base driven into the ground with a gizmo
of EVA construction mode, released, the game saved and loaded again.

Two installs, one game: stock (without this mod) and fix (with it, as installed), both playing the sandbox game
construction-ground. This mod is checked whole: no install turns one of its fixes off. With this mod, the page sets
logLevel = Debug in its ConstructionGround node, for KSP.log to tell where the ground stopped a part.

The base, on Minmus: a Stamp-O-Tron ground anchor, its root, and three Modular Girder Segments on it, the first
standing on the anchor, the second lying across from its top, the third hanging down from the far end of the second,
its bottom 0.42 m above the ground; Bill Kerman, an engineer, on EVA 2.9 m away, the active vessel; the Mk1 pod and the
storage unit he came with, 4.5 m away. The third segment is the one the pages drive into the ground.

What the scripts read: the tilt of each part of the base (locate_part: the angle of its up axis from the vertical,
degrees), which tells the shape of the base; how far a gizmo moved or turned the part (construction_gizmo); where the
anchor comes back at a load (KSP Diag - Landed Vessel, the anchor as target).

A script of a page, in a folder of automation/, imports it from there:

    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
    import constructionground
    from constructionground import ksptest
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
GAME = "construction-ground"

# The pages, each its own copy of the save made by hand (the starting point, made on stock), and the save step 2 or 3
# of _setup/setup.py makes from it with this mod, which both installs load.
MOVE, ROTATE = "move", "rotate"
START = {MOVE: "construction-ground-move", ROTATE: "construction-ground-rotate"}
SAVE_AGAIN = {page: START[page] + "-save-again" for page in START}
# The save each run writes once the segment is released, and loads again: in the game only.
EDITED = {page: START[page] + "-edited" for page in START}

PROVIDED = {GAME: [os.path.join(CHECKING, page, START[page] + ".sfs.zip") for page in (MOVE, ROTATE)]}
SAVES = {page: {i: [SAVE_AGAIN[page]] for i in INSTALLS} for page in (MOVE, ROTATE)}

GROUP = ksptest.Group(AUTOMATION, INSTALLS, PROVIDED, SAVES, name=GAME)

# The base, by persistent id (list_parts), and its vessel by id (list_vessels): both kept by every save made from the
# one made by hand.
ANCHOR_VESSEL = "8ff54914-e1cf-4392-a3b6-1459feef46f3"
PARTS = [("anchor", 3067418371), ("segment 1", 1773624362), ("segment 2", 250568442), ("segment 3", 2092806014)]
EDITED_PART = "segment 3"
PART_IDS = dict(PARTS)
# The camera once a save is loaded, around Bill: the base in view, its third segment clear of the interface.
CAMERA = dict(distance=8, heading=16, pitch=25)

# The gizmos each page drags, in order: (tool, axis, metres or degrees). Move: the third segment 0.7 m down along the
# vertical axis of the Move gizmo, as far as a player would drive it: half its height into the ground on stock, where
# the ground still pushes it out (1 m down, it passes under the surface, and stays there). Rotate: first 0.35 m down,
# its bottom still above the ground, then 45 degrees around the horizontal axis x of the Rotate gizmo, which drives a
# corner into the ground. The part is released between the two tools: switching tools with a part selected leaves its
# colliders triggers on stock (Construction Collider).
GIZMOS = {MOVE: [("move", "y", -0.7)], ROTATE: [("move", "y", -0.35), ("rotate", "x", 45)]}

# What this mod writes in KSP.log about this fix: once at startup, then at Debug, for each move or rotation the ground
# stopped.
LOG = [("Construction Ground on", r"\[NMW/ConstructionGround\] enabled True"),
       ("move stopped at the ground", r"\[NMW/ConstructionGround\] \[DEBUG\] Ground reached .* stopping there"),
       ("rotation stopped at the ground",
        r"\[NMW/ConstructionGround\] \[DEBUG\] Rotation walked over .* keeping the previous pose"),
       ("Moving Vessel", r"ground contact! - error\. Moving Vessel"),
       ("initializing flight mode", r"initializing flight mode")]

THIS_MOD_SETTINGS = os.path.join("GameData", "KSPFixNoMoreWorkarounds", "PluginData", "settings.cfg")


def terrain_module():
    """terrain.py, the module of the tests of the ground: what it takes out of a save (strip_this_mod), for the saves
    _setup makes again with this mod."""
    folder = os.path.join(AUTOMATION, "..", "..", "..", "ground", "terrain", "automation")
    if folder not in sys.path:
        sys.path.insert(0, folder)
    import terrain
    return terrain


# --- Setting up --------------------------------------------------------------------------------------------------

def set_log_level(ksp, level="Debug"):
    """Sets logLevel in the ConstructionGround node of this mod's settings.cfg in ksp, KSP closed, and leaves every
    other node and line as it is. Stops when the file, the node or its logLevel is not found."""
    path = os.path.join(ksp, THIS_MOD_SETTINGS)
    if not os.path.isfile(path):
        raise SystemExit("no %s: this mod is not installed" % path)
    with open(path, encoding="utf-8", newline="") as f:
        lines = f.readlines()
    node = next((i for i, line in enumerate(lines) if line.strip() == "ConstructionGround"), None)
    if node is None or node + 1 >= len(lines) or lines[node + 1].strip() != "{":
        raise SystemExit("%s: no ConstructionGround node" % path)
    for i in range(node + 2, len(lines)):
        if lines[i].strip() == "}":
            break
        match = re.match(r"^(\s*logLevel\s*=\s*)(\S+)(\s*)$", lines[i])
        if match:
            lines[i] = match.group(1) + level + match.group(3)
            with open(path, "w", encoding="utf-8", newline="") as f:
                f.writelines(lines)
            ksptest.say("%s: logLevel = %s in the ConstructionGround node (was %s)"
                        % (THIS_MOD_SETTINGS.replace(os.sep, "/"), level, match.group(2)))
            return
    raise SystemExit("%s: no logLevel in the ConstructionGround node" % path)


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
    """The setup of a page: GROUP.setup_page; then snapping off in the settings.cfg it wrote: with it, the Move gizmo in
    Absolute mode rounds the position of the part against the axes of the world, not those of the base, and the part
    goes 0.496 m of the 0.7 m dragged, 0.1 m off the axis (2026-12-14); then, on an install with this mod,
    logLevel = Debug in its ConstructionGround node. With --no-install too: the mods are those another page put, its
    settings maybe at their defaults, and the page needs both all the same."""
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
    base."""
    ksptest.read("load_save", folder=folder, save=save)
    ksptest.call("landedvessel_clear")
    ksptest.hide_diag_windows()
    ksptest.wait_for_rest(speed=0.005, least=10, most=120)
    ksptest.call("set_camera", **CAMERA)


def record_anchor():
    """Records the anchor with KSP Diag - Landed Vessel: sets it as target, records, sets no target again."""
    ksptest.call("set_target", vessel=ANCHOR_VESSEL)
    # The instrument reads its target once per frame.
    ksptest.wait(0.5)
    ksptest.read("landedvessel_record")
    ksptest.call("set_target")


def shape():
    """Reads every part of the base with locate_part: its tilt, among the rest. One entry per part, named by its
    persistent id (the args of the entry)."""
    for _, part in PARTS:
        ksptest.read("locate_part", part=part)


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


def release():
    """Releases the selected part, as a player does: picks the Place tool."""
    ksptest.read("construction_tool", tool="place")


def close_panel():
    """Closes the construction panel. After a gizmo, the game may have closed it already: the tool then answers an
    error, and the part was released all the same."""
    try:
        ksptest.read("construction_tool", panel="close")
    except RuntimeError as error:
        ksptest.entry("close", {"error": str(error)})


def play(options, page):
    """Plays the protocol of a page on the save of its install: load it; read the base; open the construction panel,
    drive the third segment with the gizmos of the page, each from its own tool, the segment selected with a click
    and released between two tools; read the base, the segment still selected; release it, wait until every craft
    lies still, read the base; save the game, load that save, read the base and the anchor."""
    save, = SAVES[page][options.install]
    folder = GROUP.folder(options)
    ksptest.begin(options)
    ksptest.open_game(folder)

    ksptest.section("load")
    load(folder, save)
    record_anchor()
    ksptest.section("start")
    shape()

    ksptest.section("gizmos")
    ksptest.read("construction_tool", panel="open", tool=GIZMOS[page][0][0])
    part = PART_IDS[EDITED_PART]
    for n, (tool, axis, amount) in enumerate(GIZMOS[page]):
        if n:
            release()
            ksptest.read("construction_tool", tool=tool)
        select(part)
        ksptest.read("construction_gizmo", axis=axis, **({"distance": amount} if tool == "move" else {"angle": amount}))
    ksptest.section("after the gizmos")
    shape()

    ksptest.section("released")
    release()
    ksptest.wait_for_rest(speed=0.005, least=5, most=120)
    shape()
    close_panel()

    ksptest.section("save")
    ksptest.save_game(folder, EDITED[page])

    ksptest.section("reload")
    load(folder, EDITED[page])
    record_anchor()
    ksptest.section("reloaded")
    shape()
    ksptest.finish(options)


# --- Extracting --------------------------------------------------------------------------------------------------

READINGS = [("start", "at the start"), ("after the gizmos", "after the gizmos"), ("released", "released"),
            ("reloaded", "reloaded")]


def tilts(entries):
    """{label: tilt} of the parts read in the entries of a section."""
    labels = {part: label for label, part in PARTS}
    return {labels[e["args"]["part"]]: e["data"]["tilt"] for e in entries
            if e["source"] == "locate_part" and e.get("args", {}).get("part") in labels}


def degrees(value):
    return "none" if value is None else "%.2f°" % value


def mm(value):
    return "none" if value is None else "%+.3f mm" % value


def extract(raw, log):
    """The Markdown of a run: the gizmos, the tilt of each part of the base at each reading and how much it changed,
    the anchor at both loads; then a section the page does not show, for the non-regression tests only (validate.py
    reads every table)."""
    sections = dict(ksptest.parse_log(raw))
    read = {title: tilts(sections.get(title, [])) for title, _ in READINGS}

    print("## The gizmos")
    print()
    rows = []
    for e in sections.get("gizmos", []):
        if e["source"] != "construction_gizmo":
            continue
        d, args = e["data"], e["args"]
        if d["tool"] == "Move":
            rows.append(["Move", args["axis"], "%.3f m" % args["distance"], "%.3f m" % d["moved"],
                         "on" if d["snap"] else "off"])
        else:
            rows.append(["Rotate", args["axis"], "%.2f°" % args["angle"], "%.2f°" % d["rotated"],
                         "on" if d["snap"] else "off"])
    print(ksptest.table(["tool", "axis", "asked", "done", "snapping"], rows))
    print()

    print("## The base: tilt of each part")
    print()
    print(ksptest.table(["part"] + [name for _, name in READINGS],
                        [[label] + [degrees(read[title].get(label)) for title, _ in READINGS] for label, _ in PARTS]))
    print()
    # The shape of the base: how much each part turned since it was last placed. The segment driven by the gizmos was
    # placed by them; every other part at the start.
    print("## The base: change of tilt")
    print()
    rows = []
    for label, _ in PARTS:
        reference = read["after the gizmos" if label == EDITED_PART else "start"].get(label)
        rows.append([label, "after the gizmos" if label == EDITED_PART else "the start"] + [
            degrees(None if reference is None or read[t].get(label) is None else abs(read[t][label] - reference))
            for t in ("released", "reloaded")])
    print(ksptest.table(["part", "from", "released", "reloaded"], rows))
    print()

    print("## The anchor")
    print()
    rows = []
    for title, name in (("load", "the save loaded"), ("reload", "the edited base loaded")):
        record = next((e["data"] for e in sections.get(title, []) if e["source"] == "landedvessel_record"), None) or {}
        rows.append([name, mm(record.get("OnRailsMm")), mm(record.get("SettledMm")), mm(record.get("MovedMm")),
                     mm(record.get("HighestMm"))])
    print(ksptest.table(["", "*On rails*", "*Settled*", "*Moved*", "*Highest*"], rows))
    print()

    print("## Non-regression only")
    print()
    print("### KSP.log")
    print()
    print(ksptest.table(["line", "count"], [[name, len(ksptest.log_lines(log, pattern))] for name, pattern in LOG]))
    print()
    print("### Selected")
    print()
    print(ksptest.table(["part", "selected"], [[e["data"]["part"], e["data"]["selected"]]
                                                for e in sections.get("gizmos", []) if e["source"] == "select"]))
    print()
    print("### Rest")
    print()
    rows = []
    for title in ("load", "released", "reload"):
        rest = [e["data"] for e in sections.get(title, []) if e["source"] == "rest"]
        rows.append([title] + (["none" if rest[-1].get("timeout") else rest[-1]["seconds"]] if rest else ["none"]))
    print(ksptest.table(["when", "seconds"], rows))
    print()
    print("### The edited save on the disk")
    print()
    saved = next((e["data"] for e in sections.get("save", []) if e["source"] == "file"), {}) or {}
    print(ksptest.table(["vessel", "situation", "parts"], [[v["name"], v.get("sit"), len(v["parts"])]
                                                           for v in saved.get("vessels", [])
                                                           if v.get("sit") == "LANDED"]))


# --- Validating --------------------------------------------------------------------------------------------------

REST_MAX_S = 120
# The landed craft of every save: Bill Kerman (one part), the pod and its storage unit (two), the base (four).
LANDED = {"Bill Kerman": 1, "Vaisseau sans nom": 2, "Point d'ancrage Coll-O-Tron": 4}


def read_markdown(path):
    with open(path, encoding="utf-8") as f:
        return ksptest.read_tables(f.read())


def first(cell):
    """The number a cell starts with: "0.700 m" → 0.7, "12.30°" → 12.3; None when it holds none."""
    return ksptest.number((cell or "").split(" ")[0].rstrip("°"))


def check_common(checks, tables, install):
    """The claims of both pages that do not depend on what this mod promises: the protocol ran as written."""
    fixed = install in WITH_THIS_MOD
    log = {row["line"]: row["count"] for row in tables.get("KSP.log", [[]])[0]}
    wanted = "1" if fixed else "0"
    checks.check("KSP.log: Construction Ground on %s time(s)" % wanted, log.get("Construction Ground on") == wanted,
                 fix=fixed, detail=log.get("Construction Ground on", "not read"))
    checks.check("KSP.log: two loads of a save", log.get("initializing flight mode") == "2",
                 detail=log.get("initializing flight mode", "not read"))
    selected = tables.get("Selected", [[]])[0]
    checks.check("every click selects the third segment",
                 bool(selected) and all(r["part"] == r["selected"] == str(PART_IDS[EDITED_PART]) for r in selected),
                 detail=", ".join("%s → %s" % (r["part"], r["selected"]) for r in selected) or "none")
    snapping = [r.get("snapping") for r in tables.get("The gizmos", [[]])[0]]
    checks.check("every gizmo dragged without snapping", bool(snapping) and all(s == "off" for s in snapping),
                 detail=", ".join(str(s) for s in snapping) or "none")
    rest = tables.get("Rest", [[]])[0]
    slow = [r["when"] for r in rest if (ksptest.number(r["seconds"]) or REST_MAX_S + 1) > REST_MAX_S]
    checks.check("every craft comes to rest at each wait", len(rest) == 3 and not slow,
                 detail="not at rest: %s" % (", ".join(slow) or "none"))
    saved = {r["vessel"]: r["parts"] for r in tables.get("The edited save on the disk", [[]])[0]}
    checks.check("the edited save holds the base, Bill and the pod, landed",
                 saved == {k: str(v) for k, v in LANDED.items()}, detail=str(saved))
    return log


def changes(tables):
    """{part: (released, reloaded)} from the table of the changes of tilt, in degrees (None where not read)."""
    return {r["part"]: (first(r["released"]), first(r["reloaded"]))
            for r in tables.get("The base: change of tilt", [[]])[0]}


def check_shape(checks, tables, install, bent_min, still_max):
    """On stock, the base no longer has its shape once loaded again: a part turned by more than bent_min degrees (no
    claim when bent_min is None). With this mod, it keeps it: no part turned by more than still_max, released or loaded
    again."""
    found = changes(tables)
    unread = [p for p, (a, b) in found.items() if a is None or b is None]
    checks.check("the tilt of every part read at each reading", len(found) == len(PARTS) and not unread,
                 detail="not read: %s" % (", ".join(unread) or "none"))
    reloaded = max((b for _, b in found.values() if b is not None), default=None)
    released = max((a for a, _ in found.values() if a is not None), default=None)
    detail = "; ".join("%s %s, %s" % (p, degrees(a), degrees(b)) for p, (a, b) in found.items())
    if install not in WITH_THIS_MOD:
        if bent_min is None:
            return
        checks.check("loaded again, the base is bent: a part turned by more than %g°" % bent_min,
                     reloaded is not None and reloaded > bent_min, detail=detail)
    else:
        checks.check("released, the base keeps its shape: no part turned by more than %g°" % still_max,
                     released is not None and released <= still_max, fix=True, detail=detail)
        checks.check("loaded again, the base keeps its shape: no part turned by more than %g°" % still_max,
                     reloaded is not None and reloaded <= still_max, fix=True, detail=detail)


def gizmos(tables):
    """The rows of the table of the gizmos: (tool, asked, done), numbers."""
    return [(r["tool"], first(r["asked"]), first(r["done"])) for r in tables.get("The gizmos", [[]])[0]]


def anchor_moved(tables):
    """Moved of the anchor, in millimetres, when the edited base is loaded again (None when not read)."""
    rows = tables.get("The anchor", [[]])[0]
    row = next((r for r in rows if r.get("") == "the edited base loaded"), {})
    return first(row.get("*Moved*"))


def check_anchor(checks, tables, install, lifted_min, still_max):
    """On stock, the anchor comes back lifted by more than lifted_min millimetres once the edited base is loaded again
    (no claim when lifted_min is None). With this mod, it comes back within still_max of where the save put it."""
    moved = anchor_moved(tables)
    if install not in WITH_THIS_MOD:
        if lifted_min is not None:
            checks.check("loaded again, the anchor comes back lifted by more than %g mm" % lifted_min,
                         moved is not None and moved > lifted_min, detail="%s mm" % moved)
    else:
        checks.check("loaded again, the anchor comes back where the save put it: Moved within %g mm" % still_max,
                     moved is not None and abs(moved) <= still_max, fix=True, detail="%s mm" % moved)
