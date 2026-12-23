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

def set_node_value(ksp, node_name, key, value):
    """Sets key = value in the node node_name of this mod's settings.cfg in ksp, KSP closed, and leaves every other
    node and line as it is. Stops when the file, the node or its key is not found."""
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
        match = re.match(r"^(\s*%s\s*=\s*)(\S+)(\s*)$" % re.escape(key), lines[i])
        if match:
            lines[i] = match.group(1) + value + match.group(3)
            with open(path, "w", encoding="utf-8", newline="") as f:
                f.writelines(lines)
            ksptest.say("%s: %s = %s in the %s node (was %s)"
                        % (THIS_MOD_SETTINGS.replace(os.sep, "/"), key, value, node_name, match.group(2)))
            return
    raise SystemExit("%s: no %s in the %s node" % (path, key, node_name))


def set_log_level(ksp, node_name, level="Debug"):
    """Sets logLevel in the node node_name of this mod's settings.cfg in ksp (set_node_value)."""
    set_node_value(ksp, node_name, "logLevel", level)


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


# --- The save made again with this mod: the scripts of _setup/ -------------------------------------------------------
#
# Every group's _setup/ makes, for each page, the save both installs load: the save made on stock, loaded with this
# mod and saved again once at rest, what this mod wrote into it taken out. Its four scripts are the same everywhere
# but for the scene; each is a docstring and a call to one of the functions below, given the group's module (cc),
# which provides these hooks:
#
#   START, SAVE_AGAIN, SAVES, GROUP, PROVIDED, GAME    as for the pages; LOG, its first line "Construction <fix> on"
#   STEPS                  the pages whose save step 2, 3... make, in that order (default: the pages of START)
#   read_scene(page)       reads the scene once loaded, into the raw log (run-save-again.py)
#   extract_scene(loaded, page)   prints the tables of the scene, under "## Saved again with this mod" (extract)
#   in_save(vessel, page)  whether a vessel of the save on the disk is listed (default: its sit in SITUATIONS)
#   REST_MAX_S             how long the craft may take to come to rest (default: SAVE_AGAIN_REST_MAX_S)
#   check_log(checks, log, page)  claims on KSP.log beyond this mod on (optional)
#   check_scene(checks, tables, page)   the claims on the scene (validate)
#   saved_wanted(page)     the rows the save must hold, as tuples of SAVED_COLUMNS (default: CRAFT, vessel and parts)
#   SAVED_COLUMNS          the columns of "The save on the disk" compared (default: vessel, parts)
#   SAVED_CLAIM            the claim on the save on the disk: "the save holds ..., as the save it started from"
#   SAVE_AGAIN_INSTALLS    {scene: install} the save of a scene is made again on (default: fix)
#   read_files(start, saved)      what to read in both saves on the disk, into the raw log (optional)
#   extract_files(files, page)    prints the tables of what read_files read (optional)
#   check_files(checks, tables, page)   the claims on what read_files read (optional)

SAVE_AGAIN_REST_MAX_S = 120


def save_again_steps(cc):
    """{step: page} of the steps that play: 2, 3... in the order of cc.STEPS, or of cc.START."""
    return {2 + i: page for i, page in enumerate(getattr(cc, "STEPS", list(cc.START)))}


def setup_main(cc, description, here):
    """The main of _setup/setup.py: step 1 puts the game and the saves made on stock into KSPDIR; each step after it
    makes the save of one page again with this mod (run-, extract-, validate-save-again.py of here), on the install
    fix (or that of cc.SAVE_AGAIN_INSTALLS), and stops when its validation fails. With --pages, a step is skipped when none of those pages loads its save."""
    import subprocess
    import zipfile
    pages = save_again_steps(cc)
    installs = getattr(cc, "SAVE_AGAIN_INSTALLS", {})
    played = {step: (installs.get(page, "fix"), page + "-save-again", cc.START[page], cc.SAVE_AGAIN[page])
              for step, page in pages.items()}

    def script(kind):
        return os.path.join(here, "%s-save-again.py" % kind)

    def needed(step, wanted):
        if wanted is None:
            return True
        made = played[step][3]
        for one in wanted:
            page, _, install = one.partition("/")
            by_install = cc.SAVES.get(page, {})
            if made in sum((by_install.get(i, []) for i in ([install] if install else by_install)), []):
                return True
        return False

    def play(ksp, options, step):
        install, name, start, made = played[step]
        page = pages[step]
        folder = cc.GROUP.games[install]
        if not os.path.isfile(os.path.join(ksp, "saves", folder, start + ".sfs")):
            raise SystemExit("step %d: the game %s holds no %s: run step 1 first" % (step, folder, start))
        ksptest.say("--- step %d: %s, on %s" % (step, made, install))
        cc.GROUP.prepare(ksp, install, options)
        raw, log, markdown = [os.path.join(options.out, name + ext) for ext in (".txt", ".log.gz", ".md")]
        command = [sys.executable, script("run"), "--folder", folder, "--save", start, "--saved", made, "--log", log,
                   "--port", str(options.port), "--page", page]
        with open(raw, "w", encoding="utf-8", newline="\n") as f:
            code = subprocess.run(command, stdout=f).returncode
        if code != 0:
            raise SystemExit("step %d: run-save-again.py failed (exit %d), its raw log: %s" % (step, code, raw))
        with open(markdown, "w", encoding="utf-8", newline="\n") as f:
            code = subprocess.run([sys.executable, script("extract"), raw, log, page], stdout=f).returncode
        if code != 0:
            raise SystemExit("step %d: extract-save-again.py failed (exit %d)" % (step, code))
        code = subprocess.run([sys.executable, script("validate"), markdown, page], stdout=sys.stderr).returncode
        if code != 0:
            raise SystemExit("step %d: %s fails its validation (above, and %s): the pages that load it would measure "
                             "nothing; play it again" % (step, made, markdown))
        archive = os.path.join(options.out, made + ".sfs.zip")
        with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED) as z:
            z.write(os.path.join(ksp, "saves", folder, made + ".sfs"), made + ".sfs")
        ksptest.say("step %d: %s made and validated, kept in %s" % (step, made, options.out))

    parser = ksptest.setup_arguments(description)
    parser.add_argument("--step", type=int, choices=[1] + sorted(played), help="this step only")
    parser.add_argument("--out", default="setup-results",
                        help="where the steps that play write what they made (default: setup-results)")
    parser.add_argument("--port", type=int, default=ksptest.PORT, help="the port of KSP-Util-MCPServer")
    options = parser.parse_args()
    ksptest.connect(options.port)
    ksp = ksptest.ksp_folder()
    steps = [options.step] if options.step else [1] + [s for s in sorted(played) if needed(s, options.pages)]

    lines = []
    if 1 in steps:
        lines.append("the game %s and its save" % ", ".join(cc.PROVIDED))
    lines += cc.GROUP.describe([played[s][0] for s in steps if s in played], options)
    ksptest.confirm(ksp, lines, options.yes)
    if ksptest.ksp_running():
        raise SystemExit("quit KSP first")
    os.makedirs(options.out, exist_ok=True)
    if 1 in steps:
        ksptest.say("--- step 1: the game and the saves no script makes")
        cc.GROUP.put_games(ksp)
    for step in steps:
        if step in played:
            play(ksp, options, step)
    ksptest.say("done: steps %s" % ", ".join(str(s) for s in steps))


def run_save_again_main(cc, description):
    """The main of _setup/run-save-again.py: loads --save with this mod, waits until every craft lies still, reads the
    scene (cc.read_scene), saves the game as --saved, takes out of it what this mod wrote, and reads both saves from
    the disk. Its output is the raw log of ksptest.py."""
    parser = ksptest.arguments(description, folder=cc.GAME)
    parser.add_argument("--save", required=True, help="the save it starts from, without .sfs")
    parser.add_argument("--saved", required=True, help="the save it writes, without .sfs")
    steps = save_again_steps(cc)
    parser.add_argument("--page", default=steps[2], choices=sorted(cc.START),
                        help="the page whose save it makes (default %s)" % steps[2])
    options = parser.parse_args()
    terrain = cc.terrain_module()
    ksp = ksptest.begin(options)

    ksptest.section("load")
    ksptest.open_game(options.folder)
    cc.load(options.folder, options.save)
    cc.read_scene(options.page)

    ksptest.section("save")
    ksptest.save_game(options.folder, options.saved)
    path = os.path.join(ksp, "saves", options.folder, options.saved + ".sfs")
    start = os.path.join(ksp, "saves", options.folder, options.save + ".sfs")
    removed = terrain.strip_this_mod(path)
    with open(path, encoding="utf-8") as f:
        text = f.read()
    ksptest.entry("strip", {"removed": removed,
                            "left": sum(1 for line in text.splitlines() if line.strip() in terrain.THIS_MOD_NODES),
                            "skipGroundPositioning True": text.count("skipGroundPositioning = True")})
    ksptest.entry("file before", {"path": start, "vessels": ksptest.saved_vessels(start)})
    if hasattr(cc, "read_files"):
        ksptest.entry("files", cc.read_files(start, path))

    ksptest.finish(options)


def extract_save_again_main(cc, argv):
    """The main of _setup/extract-save-again.py: argv is <raw log> <KSP.log> [<page>]. Prints the tables of the scene
    (cc.extract_scene), then what KSP.log says, the time every craft took to come to rest, what was taken out of the
    save, and the craft of the save on the disk against those of the save it started from."""
    raw, log = argv[0], argv[1]
    page = argv[2] if len(argv) > 2 else save_again_steps(cc)[2]
    sections = dict(ksptest.parse_log(raw))
    loaded = sections.get("load", [])
    saved = {e["source"]: e["data"] for e in sections.get("save", [])}
    in_save = getattr(cc, "in_save", lambda vessel, page: vessel.get("sit") in cc.SITUATIONS)

    print("## Saved again with this mod")
    print()
    cc.extract_scene(loaded, page)
    print()
    print("## Non-regression only")
    print()
    print("### KSP.log")
    print()
    print(ksptest.table(["line", "count"], [[name, len(ksptest.log_lines(log, pattern))] for name, pattern in cc.LOG]))
    print()
    print("### Rest")
    print()
    rest = [e["data"] for e in loaded if e["source"] == "rest"]
    print(ksptest.table(["seconds", "craft read"], [["none" if r.get("timeout") else r["seconds"],
                                                     len(r.get("vessels", []))] for r in rest]))
    print()
    print("### This mod taken out")
    print()
    strip = saved.get("strip", {})
    print(ksptest.table(["nodes taken out", "nodes left", "skipGroundPositioning True"], [[
        strip.get("removed", "none"), strip.get("left", "none"), strip.get("skipGroundPositioning True", "none")]]))
    print()
    print("### The save on the disk")
    print()
    rows = []
    for which, key in (("saved again", "file"), ("started from", "file before")):
        for vessel in (saved.get(key) or {}).get("vessels", []):
            if in_save(vessel, page):
                rows.append([which, vessel["name"], vessel["sit"], len(vessel["parts"])])
    print(ksptest.table(["save", "vessel", "situation", "parts"], rows))
    if hasattr(cc, "extract_files"):
        print()
        cc.extract_files(saved.get("files"), page)


def validate_save_again_main(cc, argv):
    """The main of _setup/validate-save-again.py: argv is <Markdown of extract-save-again.py> [<page>]. One PASS or
    FAIL per claim, exit code 0 when every claim passes: this mod running, every craft at rest, the claims on the
    scene (cc.check_scene), nothing of this mod left in the save, the save holding the craft of the one it started
    from."""
    page = argv[1] if len(argv) > 1 else save_again_steps(cc)[2]
    tables = read_markdown(argv[0])
    checks = ksptest.Checks()
    on = cc.LOG[0][0]  # "Construction <fix> on", the line this mod writes at startup
    log = {row["line"]: row["count"] for row in tables.get("KSP.log", [[]])[0]}
    checks.check("KSP.log: %s once" % on, log.get(on) == "1", detail=log.get(on, "not read"))
    if hasattr(cc, "check_log"):
        cc.check_log(checks, log, page)
    rest = tables.get("Rest", [[]])[0]
    seconds = ksptest.number(rest[0]["seconds"]) if rest else None
    checks.check("every craft comes to rest", seconds is not None and
                 seconds <= getattr(cc, "REST_MAX_S", SAVE_AGAIN_REST_MAX_S),
                 detail="%s s" % seconds)
    cc.check_scene(checks, tables, page)
    strip = (tables.get("This mod taken out", [[]])[0] or [{}])[0]
    checks.check("nothing of this mod left in the save", strip.get("nodes left") == "0"
                 and strip.get("skipGroundPositioning True") == "0",
                 detail="%s node(s) taken out, %s left, %s skipGroundPositioning True" % (
                     strip.get("nodes taken out"), strip.get("nodes left"), strip.get("skipGroundPositioning True")))
    vessels = tables.get("The save on the disk", [[]])[0]
    columns = getattr(cc, "SAVED_COLUMNS", ("vessel", "parts"))
    after = sorted(tuple(v[c] for c in columns) for v in vessels if v["save"] == "saved again")
    before = sorted(tuple(v[c] for c in columns) for v in vessels if v["save"] == "started from")
    if hasattr(cc, "saved_wanted"):
        wanted = sorted(cc.saved_wanted(page))
    else:
        wanted = sorted((craft, str(parts)) for craft, parts in cc.CRAFT.items())
    checks.check(cc.SAVED_CLAIM, after == before == wanted,
                 detail="saved again: %s; started from: %s" % (after, before))
    if hasattr(cc, "check_files"):
        cc.check_files(checks, tables, page)
    checks.exit()
