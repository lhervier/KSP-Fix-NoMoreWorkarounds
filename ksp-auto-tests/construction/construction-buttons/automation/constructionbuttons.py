"""What the scripts of "Checking Construction Buttons" share, on top of ksptest.py: the installs, the game and its
save, the pages, finding the two buttons by moving the pointer, and the two protocols: the snap button, and the
coordinate space button.

Two installs, one game: stock (without this mod) and fix (with it, as installed), both playing the sandbox game
construction-buttons. This mod is checked whole: no install turns one of its fixes off. With this mod, the page sets
logLevel = Debug in its ConstructionButtons node, for KSP.log to tell each time it sets a button. Every page also sets
VAB_USE_ANGLE_SNAP = True in KSP's settings.cfg, the default: parts move and turn by steps.

The scene, the one of the page of the fix, west of the space centre: Bill Kerman, an engineer, on EVA five metres
from the Construction Tripod, a Mk1 pod standing on three small nose cones, the one facing the camera (CONE) turned by
45 degrees about its own axis, for the rings of the Rotate gizmo to tilt with it in local space. The save also holds a
capsule on the launch pad, never loaded.

The pages, each in a KSP started fresh: the spaces of the gizmos are static fields, kept until KSP quits.

- snap-button: the construction mode opened with the Place tool, then the game paused and resumed; the snap button
  clicked, the game paused and resumed, twice. The icon and the setting read at each step.
- coord-space-button: the turned nose cone selected with the Move tool, then the Rotate tool picked, the coordinate
  space button clicked, the Move tool picked, the button clicked, the Rotate tool picked. The label of the button and
  the space of the gizmo read at each step.

What the scripts find, by moving the pointer over the screen and reading which interface objects lie under it
(mouse_move), the construction tools sitting lower with this mod than on stock (its Construction Toolbar fix):

- the snap button, at the bottom left of the construction panel: the rectangle over which it is the topmost object;
- the Move tool, then the coordinate space button below the tools, shown once a part is selected with the Move or
  Rotate tool: the rectangles over which they lie under the pointer, are the topmost object.

The tools are picked as their buttons do (construction_tool), the nose cone clicked where locate_part sees it, the
game paused and resumed as Escape does, without the menu (set_pause). Between two steps the pointer rests on empty
grass, off the gizmo.

A script of a page, in a folder of automation/, imports it from there:

    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
    import constructionbuttons
    from constructionbuttons import ksptest
"""
import os
import sys
import time

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
import ksptest  # noqa: E402
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
import construction  # noqa: E402
from construction import (WITH_THIS_MOD, THIS_MOD_SETTINGS, terrain_module, pick, open_tool,  # noqa: E402,F401
                          close_panel, read_markdown, load)

AUTOMATION = os.path.dirname(os.path.abspath(__file__))
CHECKING = os.path.join(os.path.dirname(AUTOMATION), "checking")
INSTALLS = {"stock": "mods-stock.txt", "fix": "mods-fix.txt"}
GAME = "construction-buttons"

# The pages; the save made without this mod (the starting point), in the folder of the first page, and the save
# step 2 of _setup/setup.py makes from it with this mod, which every page loads.
SNAP_PAGE = "snap-button"
COORD_PAGE = "coord-space-button"
PAGES = [SNAP_PAGE, COORD_PAGE]
START = {SNAP_PAGE: "construction-buttons-snap-button"}
SAVE_AGAIN = {page: START[page] + "-save-again" for page in START}
PROVIDED = {GAME: [os.path.join(CHECKING, page, START[page] + ".sfs.zip") for page in START]}
SAVES = {page: {i: [SAVE_AGAIN[SNAP_PAGE]] for i in INSTALLS} for page in PAGES}

GROUP = ksptest.Group(AUTOMATION, INSTALLS, PROVIDED, SAVES, name=GAME)

# The craft loaded, and their parts; the capsule on the launch pad is never loaded.
TRIPOD = "Construction Tripod"
KERBAL = "Bill Kerman"
CRAFT = {TRIPOD: 4, KERBAL: 1}
# The nose cone facing the camera, turned by 45 degrees about its own axis, by persistent id (list_parts): kept by
# every save made from the one made without this mod. The camera is aimed at it from that far, in metres.
CONE = 3100000001
CONE_DISTANCE = 6

# The interface objects the pointer finds: the snap button, the Move tool, the coordinate space button.
SNAP_BUTTON = "ButtonSnap"
MOVE_TOOL = "ToolMove"
COORD_BUTTON = "ToolCordSpace"
# The sprites of the snap icon (UIStateImage angleSnapSprite): the hexagon, moves by steps (state Angle, as the
# setting True); the circle, fine moves (state None, the start state of its prefab).
ICONS = {"angleSnaps_stateMap00": "steps", "angleSnaps_stateMap01": "fine"}
# The label of the coordinate space button in its prefab, never translated.
PREFAB_LABEL = "Absolute"
# The strings of the button, as ChangeCoordSpace writes them: Space.World, Space.Self.
LABELS = {"absolute": "#autoLOC_6001217", "local": "#autoLOC_6001218"}

# How long the game runs after a click, after the pause, and while paused, in seconds of real time.
AFTER_CLICK_S = 0.5
SETTLE_S = 0.5
PAUSED_S = 0.5

# The steps of each protocol: (step, gesture before the reading). The snap setting each step leaves, and the space of
# the gizmo each step of the coordinate space button leaves, as the game plays them on stock and with this mod alike.
CLICKED = "the button clicked"
PAUSED = "paused and resumed"
SNAP_STEPS = [("opened", "the construction mode opened"),
              ("paused", PAUSED),
              ("first click", CLICKED),
              ("paused after the first click", PAUSED),
              ("second click", CLICKED),
              ("paused after the second click", PAUSED)]
SNAP_SETTING = {"opened": "steps", "paused": "steps", "first click": "fine", "paused after the first click": "fine",
                "second click": "steps", "paused after the second click": "steps"}
COORD_STEPS = [("Move tool", "move", "the nose cone selected with the Move tool"),
               ("Rotate tool", "rotate", "the Rotate tool picked"),
               ("click, Rotate tool", "rotate", CLICKED),
               ("back to the Move tool", "move", "the Move tool picked"),
               ("click, Move tool", "move", CLICKED),
               ("back to the Rotate tool", "rotate", "the Rotate tool picked")]
COORD_SPACE = {"Move tool": "absolute", "Rotate tool": "local", "click, Rotate tool": "absolute",
               "back to the Move tool": "absolute", "click, Move tool": "local", "back to the Rotate tool": "absolute"}

# What this mod writes in KSP.log about this fix: once at startup, each patch installed, then at Debug, one line each
# time it sets a button; what the game writes at each load.
LOG = [("Construction Buttons on", r"\[NMW/ConstructionButtons\] enabled True"),
       ("snap fix installed", r"\[NMW/ConstructionButtons\] Snap icon fix installed"),
       ("label fix installed", r"\[NMW/ConstructionButtons\] Coordinate space label fix installed"),
       ("snap set, mode opened", r"\[NMW/ConstructionButtons\] \[DEBUG\] Snap icon set to \w+ \(construction mode "
                                 r"opened\)"),
       ("snap set, unpaused", r"\[NMW/ConstructionButtons\] \[DEBUG\] Snap icon set to \w+ \(game unpaused\)"),
       ("label set, move gizmo", r"\[NMW/ConstructionButtons\] \[DEBUG\] Coordinate space button set to \w+ \(move "
                                 r"gizmo\)"),
       ("label set, rotate gizmo", r"\[NMW/ConstructionButtons\] \[DEBUG\] Coordinate space button set to \w+ "
                                   r"\(rotate gizmo\)"),
       ("initializing flight mode", r"initializing flight mode")]
# The lines of this mod each page writes with it at Debug, past its startup lines.
LOG_WANTED = {SNAP_PAGE: {"snap set, mode opened": 1, "snap set, unpaused": 3, "label set, move gizmo": 0,
                          "label set, rotate gizmo": 0},
              COORD_PAGE: {"snap set, mode opened": 1, "snap set, unpaused": 0, "label set, move gizmo": 2,
                           "label set, rotate gizmo": 2}}

NODE = "ConstructionButtons"


# --- Setting up --------------------------------------------------------------------------------------------------

def setup_page(description, page):
    """The setup of a page: GROUP.setup_page, VAB_USE_ANGLE_SNAP = True in settings.cfg; then, on an install with this
    mod, logLevel = Debug in its ConstructionButtons node."""
    construction.setup_page(GROUP, description, page, NODE, snap=True)


# --- Playing: the screen -----------------------------------------------------------------------------------------

class Rect:
    """A rectangle of the screen, in pixels from the top left corner of the window, edges included."""

    def __init__(self, left, top, right, bottom):
        self.left, self.top, self.right, self.bottom = left, top, right, bottom

    def middle(self):
        return (self.left + self.right) // 2, (self.top + self.bottom) // 2

    def as_dict(self):
        return {"left": self.left, "top": self.top, "right": self.right, "bottom": self.bottom}


class Screen:
    """The game's window: its size, where the pointer rests between steps, and what lies under a point."""

    def __init__(self):
        answer = self.move(0, 100)
        self.width, self.height = answer["window"]["width"], answer["window"]["height"]
        # Empty grass, low and right of the middle, where the camera aimed at the nose cone puts its gizmo.
        self.rest = (round(self.width * 0.75), round(self.height * 0.8))

    @staticmethod
    def move(x, y):
        # The game may miss a move now and then while it loads something: tried again.
        for attempt in range(5):
            try:
                return ksptest.call("mouse_move", x=x, y=y)
            except RuntimeError as e:
                if attempt == 4:
                    raise
                ksptest.note("mouse_move failed, trying again:", e)
                time.sleep(0.5)

    def under(self, x, y):
        """The interface objects under x, y, the topmost first, each with the object a click on it reaches."""
        return self.move(x, y)["ui"]

    def lies_under(self, x, y, name):
        """Whether the object named lies under x, y, on top or beneath something else."""
        return any(name in (item["name"], item.get("clickHandler")) for item in self.under(x, y))

    def topmost(self, x, y):
        """The interface object a click at x, y reaches, or the topmost one when none takes clicks there, or None."""
        objects = self.under(x, y)
        return (objects[0].get("clickHandler") or objects[0]["name"]) if objects else None

    def park(self, seconds=SETTLE_S):
        """Rests the pointer on empty grass, and lets the interface settle."""
        self.move(*self.rest)
        time.sleep(seconds)

    def run_along_row(self, y, test, x_from, x_to, step=1):
        """The first and last x of the first run of pixels of row y, between x_from and x_to, for which test holds at
        x, y, or None."""
        first = last = None
        for x in range(x_from, x_to, step):
            if test(x, y):
                if first is None:
                    first = x
                last = x
            elif first is not None:
                break
        return (first, last) if first is not None else None

    def extend(self, test, x, y, horizontal):
        """The first and last pixel of the run through x, y, along its row or down its column, for which test
        holds."""
        limit = self.width if horizontal else self.height
        start = x if horizontal else y
        at = (lambda v: test(v, y)) if horizontal else (lambda v: test(x, v))
        low = start
        while low - 1 >= 0 and at(low - 1):
            low -= 1
        high = start
        while high + 1 < limit and at(high + 1):
            high += 1
        return low, high

    def measure(self, point, test):
        """The rectangle around point over which test holds: along the row of that point, then down the column through
        the middle of that run, then along the middle row."""
        x, y = point
        row = self.extend(test, x, y, horizontal=True)
        x = (row[0] + row[1]) // 2
        column = self.extend(test, x, y, horizontal=False)
        y = (column[0] + column[1]) // 2
        row = self.extend(test, x, y, horizontal=True)
        return Rect(row[0], column[0], row[1], column[1])

    def find_rows(self, name, rows, x_from, x_to, step, test):
        """The rectangle of the object named, from the first of rows that crosses it between x_from and x_to; test is
        how it is told under a point. Writes it to the raw log; fails when no row crosses it."""
        for y in rows:
            run = self.run_along_row(y, test, x_from, x_to, step)
            if run is not None:
                rect = self.measure(((run[0] + run[1]) // 2, y), test)
                ksptest.entry("found", {"object": name, "rect": rect.as_dict()})
                return rect
        raise RuntimeError("%s not found on the screen" % name)

    def find_snap_button(self):
        """The snap button, at the bottom left of the construction panel: rows a few pixels apart, up from the bottom
        of the screen over its left third."""
        return self.find_rows(SNAP_BUTTON, range(self.height - 3, round(self.height * 0.8), -4), 0, self.width // 3,
                              4, lambda x, y: self.topmost(x, y) == SNAP_BUTTON)

    def find_coord_button(self):
        """The coordinate space button, below the construction tools: the Move tool first, down from below the time
        display over the left half of the screen, then the button, down from the bottom of the Move tool."""
        move = self.find_rows(MOVE_TOOL, range(round(self.height / 24), self.height // 3, 4), 0, self.width // 2, 4,
                              lambda x, y: self.lies_under(x, y, MOVE_TOOL))
        return self.find_rows(COORD_BUTTON, range(move.bottom + 1, move.bottom + round(self.height / 6), 2), 0,
                              self.width // 2, 3, lambda x, y: self.topmost(x, y) == COORD_BUTTON)


def click(screen, step, rect):
    """Clicks the middle of rect, lets the game run AFTER_CLICK_S, and rests the pointer; one entry "click": the
    object a click there reaches, read just before."""
    x, y = rect.middle()
    under = screen.topmost(x, y)
    ksptest.call("mouse_click", x=x, y=y)
    ksptest.wait(AFTER_CLICK_S)
    ksptest.entry("click", {"step": step, "x": x, "y": y, "under": under})
    screen.park()


def pause_and_resume(step):
    """Pauses the game and resumes it, as Escape does, without the menu; one entry "pause"."""
    paused = ksptest.call("set_pause", paused=True).get("paused")
    time.sleep(PAUSED_S)
    resumed = not ksptest.call("set_pause", paused=False).get("paused")
    ksptest.wait(SETTLE_S)
    ksptest.entry("pause", {"step": step, "paused": paused, "resumed": resumed})


# --- Playing: the protocols --------------------------------------------------------------------------------------

def read_parts():
    """Reads how many parts each craft holds; one entry per craft in the raw log."""
    for craft in CRAFT:
        ksptest.entry("craft", {"vessel": craft, "parts": len(ksptest.call("list_parts", vessel=craft, brief=True))})


def read_kerbal():
    """Reads Bill's state; one entry in the raw log."""
    eva = (ksptest.call("get_state").get("vessel") or {}).get("eva") or {}
    ksptest.entry("kerbal", {"state": eva.get("state"), "held": eva.get("held")})


def start(folder, save):
    """Loads the save, every craft at rest, reads the craft and Bill. Returns the game's window."""
    load(folder, save)
    read_parts()
    read_kerbal()
    screen = Screen()
    ksptest.entry("window", {"width": screen.width, "height": screen.height})
    screen.park()
    return screen


def read_snap(step):
    """Reads the sprite of the snap icon, and the snap setting; one entry "snap"."""
    sprite = ksptest.call("get_member", type="EVAConstructionModeEditor",
                          members=["angleSnapSprite.image.sprite.name"]).get("values", {})
    setting = ksptest.call("get_member", type="GameSettings", member="VAB_USE_ANGLE_SNAP").get("value")
    ksptest.entry("snap", {"step": step, "sprite": sprite.get("angleSnapSprite.image.sprite.name"),
                           "setting": setting})


def snap(folder, save):
    """The snap button: the construction mode opened with the Place tool, the icon read; then the game paused and
    resumed; the button clicked, the game paused and resumed, twice; the icon and the setting read after each."""
    screen = start(folder, save)
    ksptest.read("construction_tool", panel="open")
    screen.park()
    button = screen.find_snap_button()
    screen.park()
    for step, gesture in SNAP_STEPS:
        if gesture == CLICKED:
            click(screen, step, button)
        elif gesture == PAUSED:
            pause_and_resume(step)
        read_snap(step)
    close_panel()


def read_strings():
    """Reads the language of the game, and the strings of the coordinate space button in it; one entry
    "strings"."""
    data = {"language": ksptest.call("get_member", type="KSP.Localization.Localizer",
                                     member="CurrentLanguage").get("value")}
    for space, tag in LABELS.items():
        # An answer that holds "returned" alone comes unwrapped from ksptest.call.
        data[space] = ksptest.call("call_method", type="KSP.Localization.Localizer", method="Format",
                                   arguments=[tag])
    ksptest.entry("strings", data)


COORD_MEMBERS = ["coordSpaceText.text", "coordSpaceBtn.gameObject.activeInHierarchy",
                 "gizmoOffset.transform.rotation", "gizmoOffset.host.rotation",
                 "gizmoRotate.transform.rotation", "gizmoRotate.host.rotation"]


def read_coord(step):
    """Reads the tool, the part selected and the space of its gizmo (construction_tool), then, in the same frame, the
    label of the button, whether it shows, and the rotations of the gizmos and of the part they hold; one entry
    "coord"."""
    tool = ksptest.call("construction_tool")
    values = ksptest.call("get_member", type="EVAConstructionModeEditor", members=COORD_MEMBERS).get("values", {})
    ksptest.entry("coord", {"step": step, "tool": (tool.get("tool") or "").lower(), "part": tool.get("selectedPart"),
                            "space": tool.get("space"), "label": values.get("coordSpaceText.text"),
                            "shown": values.get("coordSpaceBtn.gameObject.activeInHierarchy"),
                            "moveGizmo": values.get("gizmoOffset.transform.rotation"),
                            "moveHost": values.get("gizmoOffset.host.rotation"),
                            "rotateGizmo": values.get("gizmoRotate.transform.rotation"),
                            "rotateHost": values.get("gizmoRotate.host.rotation")})


def coord(folder, save):
    """The coordinate space button: the strings of the button read; the turned nose cone selected with the Move tool,
    then the Rotate tool picked, the button clicked, the Move tool picked, the button clicked, the Rotate tool picked;
    the label and the gizmo read after each."""
    screen = start(folder, save)
    read_strings()
    open_tool("move")
    construction.select(CONE, distance=CONE_DISTANCE, aside=screen.rest)
    screen.park()
    button = screen.find_coord_button()
    screen.park()
    for step, tool, gesture in COORD_STEPS:
        if gesture == CLICKED:
            click(screen, step, button)
        elif step != "Move tool":
            ksptest.entry("pick", {"step": step, "tool": pick(tool)})
            screen.park()
        read_coord(step)
    close_panel()


PLAY = {SNAP_PAGE: snap, COORD_PAGE: coord}


def play(options, page):
    """Plays the protocol of the page on the save of its install, in a KSP started fresh."""
    save, = SAVES[page][options.install]
    folder = GROUP.folder(options)
    ksptest.begin(options)
    ksptest.open_game(folder)
    ksptest.section(page)
    PLAY[page](folder, save)
    ksptest.finish(options)


# --- Extracting --------------------------------------------------------------------------------------------------

def last(entries, source, step=None, vessel=None):
    """The data of the last entry of source in the entries of a section, of step or vessel when given; None when
    none."""
    found = [e["data"] for e in entries if e["source"] == source
             and (step is None or e["data"].get("step") == step)
             and (vessel is None or e["data"].get("vessel") == vessel)]
    return found[-1] if found else None


def log_counts(log):
    """{line: count} of LOG in the KSP.log of a session."""
    return {name: len(ksptest.log_lines(log, pattern)) for name, pattern in LOG}


def setting_cell(value):
    """The snap setting as a cell: steps (True), fine (False), or not read."""
    return "not read" if value is None else ("steps" if value else "fine")


def same_axes(a, b):
    """Whether two rotations ({x, y, z, w}) turn the same way, to a hundredth of a degree; None when one is unread."""
    if not isinstance(a, dict) or not isinstance(b, dict):
        return None
    dot = abs(sum(a[k] * b[k] for k in "xyzw"))
    return dot > 0.99999999


def rings_cell(data):
    """Whether the gizmo of the tool in use lies along the axes of the part it holds, as a cell."""
    gizmo, host = (("moveGizmo", "moveHost") if data.get("tool") == "move" else ("rotateGizmo", "rotateHost"))
    same = same_axes(data.get(gizmo), data.get(host))
    return "not read" if same is None else ("the part's" if same else "not the part's")


def extract(raw, log, page):
    """The Markdown of a run of page: the table of its protocol; then a section the page does not show, for the
    non-regression tests only (validate.py reads every table)."""
    sections = dict(ksptest.parse_log(raw))
    entries = sections.get(page, [])
    counts = log_counts(log)
    if page == SNAP_PAGE:
        print("## The snap button at each step")
        print()
        rows = []
        for step, gesture in SNAP_STEPS:
            data = last(entries, "snap", step) or {}
            rows.append([step, gesture, setting_cell(data.get("setting")),
                         ICONS.get(data.get("sprite"), data.get("sprite") or "not read")])
        print(ksptest.table(["step", "gesture", "setting", "icon"], rows))
    else:
        print("## The coordinate space button at each step")
        print()
        rows = []
        for step, _, gesture in COORD_STEPS:
            data = last(entries, "coord", step) or {}
            rows.append([step, gesture, data.get("tool") or "not read", data.get("space") or "none",
                         rings_cell(data), data.get("label") or "none"])
        print(ksptest.table(["step", "gesture", "tool", "gizmo space", "gizmo axes", "label"], rows))
        print()
        print("## The strings of the button")
        print()
        strings = last(entries, "strings") or {}
        print(ksptest.table(["language", "absolute", "local", "prefab"],
                            [[strings.get("language", "not read"), strings.get("absolute", "not read"),
                              strings.get("local", "not read"), PREFAB_LABEL]]))
    print()

    print("## Non-regression only")
    print()
    print("### KSP.log")
    print()
    print(ksptest.table(["line", "count"], [[name, counts[name]] for name, _ in LOG]))
    print()
    print("### Craft")
    print()
    rows = []
    for craft in CRAFT:
        found = last(entries, "craft", vessel=craft)
        rows.append([craft, "none" if found is None else found["parts"]])
    print(ksptest.table(["craft", "parts"], rows))
    print()
    print("### The clicks")
    print()
    rows = [[e["data"]["step"], e["data"]["x"], e["data"]["y"], e["data"]["under"]]
            for e in entries if e["source"] == "click"]
    print(ksptest.table(["step", "x", "y", "under"], rows or [["none", "", "", ""]]))
    print()
    print("### The run")
    print()
    kerbal = last(entries, "kerbal") or {}
    rest = last(entries, "rest")
    window = last(entries, "window") or {}
    found = ", ".join(e["data"]["object"] for e in entries if e["source"] == "found") or "none"
    pauses = [e["data"] for e in entries if e["source"] == "pause"]
    paused = "%d of %d" % (sum(1 for p in pauses if p.get("paused") and p.get("resumed")), len(pauses))
    selected = last(entries, "select") or {}
    print(ksptest.table(["Bill", "rest seconds", "window", "found", "paused and resumed", "selected"],
                        [[kerbal.get("state", "none"), "none" if rest is None or rest.get("timeout")
                          else rest["seconds"], "%s x %s" % (window.get("width"), window.get("height")), found,
                          paused, selected.get("selected", "none")]]))


# --- Validating --------------------------------------------------------------------------------------------------

REST_MAX_S = 120


def row(tables, title):
    """The only row of the table title; {} when there is none."""
    return (tables.get(title, [[]])[0] or [{}])[0]


def by_step(tables, title):
    """{step: row} of the table title."""
    return {r["step"]: r for r in tables.get(title, [[]])[0]}


def check_common(checks, tables, page, install):
    """The claims that do not depend on what this mod promises: the protocol ran as written; and what this mod writes
    in KSP.log at startup and, at Debug, at each step."""
    fixed = install in WITH_THIS_MOD
    log = {r["line"]: r["count"] for r in tables.get("KSP.log", [[]])[0]}
    wanted = "1" if fixed else "0"
    checks.check("KSP.log: Construction Buttons on %s time(s)" % wanted,
                 log.get("Construction Buttons on") == wanted, fix=fixed,
                 detail=log.get("Construction Buttons on", "not read"))
    if fixed:
        checks.check("KSP.log: both its patches installed",
                     log.get("snap fix installed") == "1" and log.get("label fix installed") == "1", fix=True,
                     detail="%s, %s" % (log.get("snap fix installed"), log.get("label fix installed")))
    lines = LOG_WANTED[page] if fixed else {line: 0 for line in LOG_WANTED[page]}
    checks.check("KSP.log: " + ", ".join("%s %d" % (line, n) for line, n in lines.items()),
                 all(log.get(line) == str(n) for line, n in lines.items()), fix=fixed,
                 detail=", ".join("%s %s" % (line, log.get(line)) for line in lines))
    checks.check("KSP.log: one load of a save", log.get("initializing flight mode") == "1",
                 detail=log.get("initializing flight mode", "not read"))
    parts = {r["craft"]: r["parts"] for r in tables.get("Craft", [[]])[0]}
    for craft, count in CRAFT.items():
        checks.check("%s holds its %d part(s)" % (craft, count), parts.get(craft) == str(count),
                     detail=parts.get(craft, "not read"))
    run = row(tables, "The run")
    seconds = ksptest.number(run.get("rest seconds"))
    checks.check("every craft comes to rest once loaded", seconds is not None and seconds <= REST_MAX_S,
                 detail="%s s" % run.get("rest seconds"))
    checks.check("Bill stands idle", (run.get("Bill") or "").startswith("Idle"), detail=run.get("Bill"))
    button = SNAP_BUTTON if page == SNAP_PAGE else COORD_BUTTON
    clicks = tables.get("The clicks", [[]])[0]
    checks.check("both clicks reach %s" % button, len(clicks) == 2 and all(c["under"] == button for c in clicks),
                 detail=", ".join("%s at %s, %s" % (c["under"], c["x"], c["y"]) for c in clicks))
    return log


# --- The save made again with this mod (_setup/, construction.py) -------------------------------------------------

SAVED_CLAIM = "the save holds the Construction Tripod and Bill, as the save it started from"


def read_scene(page):
    """Reads the craft, and Bill standing beside the tripod."""
    read_parts()
    read_kerbal()


def extract_scene(loaded, page):
    """How many parts each craft holds, and Bill's state."""
    rows = []
    for craft in CRAFT:
        found = last(loaded, "craft", vessel=craft)
        rows.append([craft, "none" if found is None else found["parts"]])
    print(ksptest.table(["craft", "parts"], rows))
    print()
    print("## Bill")
    print()
    kerbal = last(loaded, "kerbal") or {}
    print(ksptest.table(["state", "held"], [[kerbal.get("state", "none"), kerbal.get("held")]]))


def in_save(vessel, page):
    """The craft loaded: the save holds a capsule on the launch pad, asteroids and a comet too, never loaded."""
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
