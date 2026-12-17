"""What the scripts of "Checking Construction Toolbar" share, on top of ksptest.py: the installs, the game and its
save, the pages and the interface scales they set, finding the interface objects by moving the pointer, and the four
protocols: the construction tools, the warp-to-morning drawer, the construction mode with the next alarm, and the
tracking station's warp-to-morning button (non-regression).

Two installs, one game: stock (without this mod) and fix (with it, as installed), both playing the sandbox game
construction-toolbar. This mod is checked whole: no install turns one of its fixes off. With this mod, the page sets
logLevel = Debug in its ConstructionToolbar node, for KSP.log to tell each drawer filtered and each move of the
construction mode.

The scene, the one of the page of the fix: a small capsule on the launch pad, at night; Bill Kerman, an engineer, on
EVA, standing next to it, the active vessel: only an engineer opens the construction mode.

The pages: tools, drawer and alarm each play one protocol in a 1280 x 720 window, interface at 100 %; the six pages of
SCALES play the three of them in one session, in another window size or interface scale, set in KSP's settings.cfg
before KSP starts (ksptest.Group, settings); tracking-station, the non-regression page, plays the fourth. Every
protocol loads the save first, and hides the next alarm when the game shows it.

What the scripts find, by moving the pointer over the screen and reading which interface objects lie under it, the
topmost first and those beneath too (mouse_move), so that the same script plays any window size and interface scale:

- the Place, Move and Rotate tools: for each, the rectangle over which it lies under the pointer, whatever lies over
  it. The top of the Place tool is the middle of its row a quarter of the way down;
- the header of the first container of the construction mode's list of parts, the kerbal's inventory: the rectangle
  over which it lies under the pointer;
- the alarm clock button, left of the time display: the rectangle over which it is the topmost object;
- the date of the time display and the sunrise button of its drawer: measured while time warps at 5x, which holds the
  drawer open; time is then set back to normal and the drawer left to close. The date is then put back on the first
  row where it shows, the drawer closed;
- in the tracking station, its warp-to-morning button, always shown at the top: the rectangle over which it is the
  topmost object; the kerbal's row of the list, as read_tracking_station gives it.

Between two steps the pointer rests in the middle of the screen, and the game settles for SETTLE_S: long enough for
the drawer to close.

What the scripts read: at each click, the object under the pointer before it, the tool selected after it
(construction_tool), the game's time and warp rate once the click has settled, and, when time warps, once the warp
has ended; at each rest of the pointer, the object under it.

A script of a page, in a folder of automation/, imports it from there:

    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
    import constructiontoolbar
    from constructiontoolbar import ksptest
"""
import os
import sys
import time

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
import ksptest  # noqa: E402
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
import construction  # noqa: E402
from construction import (WITH_THIS_MOD, THIS_MOD_SETTINGS, terrain_module, read_markdown, load)  # noqa: E402,F401

AUTOMATION = os.path.dirname(os.path.abspath(__file__))
CHECKING = os.path.join(os.path.dirname(AUTOMATION), "checking")
INSTALLS = {"stock": "mods-stock.txt", "fix": "mods-fix.txt"}
GAME = "construction-toolbar"

# The protocols, each a section of the raw log.
TOOLS = "tools"
DRAWER = "drawer"
ALARM = "alarm"
STATION = "station"

# The pages: those of the fix, a protocol each, in a 1280 x 720 window, interface at 100 %; those of the other window
# sizes and interface scales, the three protocols each, with the lines of settings.cfg they set over those of the
# tests; and the non-regression page.
TOOLS_PAGE = "tools"
DRAWER_PAGE = "drawer"
ALARM_PAGE = "alarm"
STATION_PAGE = "tracking-station"
SCALES = {
    "interface-80": {"UI_SCALE": 0.8},
    "interface-150": {"UI_SCALE": 1.5},
    "time-80": {"UI_SCALE_TIME": 0.8},
    "time-150": {"UI_SCALE_TIME": 1.5},
    "window-1080": {"SCREEN_RESOLUTION_WIDTH": 1920, "SCREEN_RESOLUTION_HEIGHT": 1080},
    "window-1080-interface-150": {"SCREEN_RESOLUTION_WIDTH": 1920, "SCREEN_RESOLUTION_HEIGHT": 1080, "UI_SCALE": 1.5},
}
PROTOCOLS = {TOOLS_PAGE: [TOOLS], DRAWER_PAGE: [DRAWER], ALARM_PAGE: [ALARM], STATION_PAGE: [STATION]}
PROTOCOLS.update({page: [TOOLS, DRAWER, ALARM] for page in SCALES})

# The save made without this mod (the starting point), and the save step 2 of _setup/setup.py makes from it with this
# mod, which every page loads, in both installs.
START = {TOOLS_PAGE: "construction-toolbar-tools"}
SAVE_AGAIN = {page: START[page] + "-save-again" for page in START}
PROVIDED = {GAME: [os.path.join(CHECKING, page, START[page] + ".sfs.zip") for page in START]}
SAVES = {page: {i: [SAVE_AGAIN[TOOLS_PAGE]] for i in INSTALLS} for page in PROTOCOLS}

# Every page starts with the next alarm hidden: the game keeps whether it shows in its settings.cfg.
HIDDEN_ALARM = {"ALARM_ROW_DISPLAYED_FLIGHT": "False"}
SETTINGS = {page: dict(HIDDEN_ALARM, **SCALES.get(page, {})) for page in PROTOCOLS}

GROUP = ksptest.Group(AUTOMATION, INSTALLS, PROVIDED, SAVES, name=GAME, settings=SETTINGS)

# The craft of the save, and their parts.
CAPSULE = "Capsule"
KERBAL = "Bill Kerman"
CRAFT = {CAPSULE: 2, KERBAL: 1}

# The interface objects the scripts look for: what a click reaches (clickHandler), or the name of the object.
TOOL_OBJECTS = {"place": "ToolPlace", "move": "ToolMove", "rotate": "ToolRotate"}
TOOL_NAMES = {"Place": "place", "Move": "move", "Rotate": "rotate"}
DATE = "TextTime"
SUNRISE = "WarpToSunriseButton"
ALARM_BUTTON = "alarmButton"
# The tracking station's warp-to-morning button, always shown, and the row clicked: the kerbal's, the active vessel
# (the capsule may not survive the load, on stock: it broke up on the launch pad in 8 loads of 30, 2026-10-25).
STATION_SUNRISE = "WarpToMorning"
STATION_LOADS = 4
# The header of each container of the construction mode's list of parts, the kerbal's inventory first.
PART_HEADER = "Header Image"

# How long the drawer takes to slide, a click to take effect, in seconds.
SETTLE_S = 2.0
AFTER_CLICK_S = 0.5
# The time warp that holds the drawer open while the drawer is measured: 5x on rails.
HOLD_WARP = 1
# A warp to the morning moves the clock by hours; a step of a protocol, by seconds.
WARPED_S = 600

# What this mod writes in KSP.log about this fix: once at startup, its two patches installed, then at Debug, one line
# each time it finds the drawer of a time display or the construction mode's block, and one each time the block moves;
# what the game writes at each load.
LOG = [("Construction Toolbar on", r"\[NMW/ConstructionToolbar\] enabled True"),
       ("drawer fix installed", r"\[NMW/ConstructionToolbar\] Closed drawer fix installed"),
       ("alarm fix installed", r"\[NMW/ConstructionToolbar\] Construction mode below alarm fix installed"),
       ("drawer filtered", r"\[NMW/ConstructionToolbar\] \[DEBUG\] Filter put on the drawer mask"),
       ("block followed", r"\[NMW/ConstructionToolbar\] \[DEBUG\] Construction mode's block .* follows"),
       ("block moved down", r"\[NMW/ConstructionToolbar\] \[DEBUG\] Next alarm shown: construction mode's block "
                            r"moved down"),
       ("block back", r"\[NMW/ConstructionToolbar\] \[DEBUG\] Next alarm hidden: construction mode's block back"),
       ("initializing flight mode", r"initializing flight mode")]

NODE = "ConstructionToolbar"


# --- Setting up --------------------------------------------------------------------------------------------------

def setup_page(description, page):
    """The setup of a page: GROUP.setup_page, the lines of SETTINGS set in settings.cfg; then, on an install with this
    mod, logLevel = Debug in its ConstructionToolbar node."""
    construction.setup_page(GROUP, description, page, NODE)


# --- Playing: the screen -----------------------------------------------------------------------------------------

class Rect:
    """A rectangle of the screen, in pixels from the top left corner of the window, edges included."""

    def __init__(self, left, top, right, bottom):
        self.left, self.top, self.right, self.bottom = left, top, right, bottom

    def middle(self):
        return (self.left + self.right) // 2, (self.top + self.bottom) // 2

    def top_quarter(self):
        """The middle of the row a quarter of the way down."""
        return (self.left + self.right) // 2, round(self.top + (self.bottom - self.top) * 0.25)

    def as_dict(self):
        return {"left": self.left, "top": self.top, "right": self.right, "bottom": self.bottom}


class Screen:
    """The game's window: its size, where the pointer rests between steps, and what lies under a point."""

    def __init__(self):
        answer = self.move(0, 100)
        self.width, self.height = answer["window"]["width"], answer["window"]["height"]
        # Empty space in flight: the middle of the screen, below the kerbal.
        self.rest = (self.width // 2, round(self.height * 0.55))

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

    def topmost_name(self, x, y):
        """The name of the topmost interface object under x, y, or None."""
        objects = self.under(x, y)
        return objects[0]["name"] if objects else None

    def park(self, seconds=SETTLE_S):
        """Rests the pointer on empty space, and lets the interface settle."""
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


class Run:
    """One protocol played: what it found on the screen, and its steps, each one entry of the raw log."""

    def __init__(self, screen, construction_mode=False):
        self.screen = screen
        self.found = {}
        self.construction_mode = construction_mode

    def state(self):
        """The game's time and warp rate."""
        state = ksptest.call("get_state")
        return {"scene": state["scene"], "ut": state["ut"], "warpRate": state["warpRate"]}

    def click(self, step, point):
        """Clicks at point, then lets it settle; one entry "click": the object under the pointer before the click,
        the tool selected after it in construction mode, the game's time before the click, once it has settled and,
        when time warps then, once the warp has ended."""
        x, y = point
        # The pointer goes there first: what lies under it before the click, the click itself changing it.
        under = self.screen.topmost(x, y)
        before = ksptest.call("get_state")["ut"]
        ksptest.call("mouse_click", x=x, y=y)
        time.sleep(AFTER_CLICK_S)
        data = {"step": step, "x": x, "y": y, "under": under, "utBefore": before}
        if self.construction_mode:
            data["tool"] = ksptest.call("construction_tool")["tool"]
        self.screen.park()
        settled = self.state()
        data.update({"warpRate": settled["warpRate"], "ut": settled["ut"]})
        if settled["warpRate"] > 1:
            self.wait_warp_end()
            data["utAfterWarp"] = self.state()["ut"]
        ksptest.entry("click", data)
        return data

    def rest_on(self, step, point, came_from=None, steps=1):
        """Moves the pointer onto point, from came_from in that many steps when given, lets it rest, and reads what
        lies under it; one entry "pointer"."""
        if came_from is not None:
            for i in range(1, steps + 1):
                self.screen.move(came_from[0] + (point[0] - came_from[0]) * i // steps,
                                 came_from[1] + (point[1] - came_from[1]) * i // steps)
        else:
            self.screen.move(*point)
        time.sleep(SETTLE_S)
        objects = self.screen.under(*point)
        data = {"step": step, "x": point[0], "y": point[1],
                "under": (objects[0].get("clickHandler") or objects[0]["name"]) if objects else None,
                "topmost": objects[0]["name"] if objects else None}
        ksptest.entry("pointer", data)
        return data

    def wait_warp_end(self):
        """Waits until time runs at its normal rate again, a warp to the morning lasting a few seconds."""
        for _ in range(120):
            if ksptest.call("get_state")["warpRate"] == 1:
                break
            time.sleep(0.5)
        time.sleep(1)

    def find_tools(self):
        """Finds the Place, Move and Rotate tools of the construction mode. Fails when one is not found."""
        screen = self.screen
        place = TOOL_OBJECTS["place"]
        # Rows a few pixels apart, over the left half of the screen, down from below the time display, until one
        # crosses the Place tool.
        hit = None
        for y in range(round(screen.height / 24), screen.height // 3, 4):
            run = screen.run_along_row(y, lambda x, row: screen.lies_under(x, row, place), 0, screen.width // 2, 4)
            if run is not None:
                hit = (run[0] + run[1]) // 2, y
                break
        if hit is None:
            raise RuntimeError("the Place tool is not in the top third of the screen")
        self.found["place"] = screen.measure(hit, lambda x, y: screen.lies_under(x, y, place))
        # The Move and Rotate tools follow it on its right, on the same row.
        x, y = self.found["place"].right + 1, self.found["place"].middle()[1]
        for tool in ("move", "rotate"):
            name = TOOL_OBJECTS[tool]
            while x < screen.width and not screen.lies_under(x, y, name):
                x += 1
            if x >= screen.width:
                raise RuntimeError("no %s tool right of the Place tool" % tool)
            self.found[tool] = screen.measure((x, y), lambda px, py, n=name: screen.lies_under(px, py, n))
            x = self.found[tool].right + 1
        self.log_found()

    def find_drawer(self):
        """Finds the date of the time display, then the sunrise button of its drawer, held open by a time warp. Fails
        when one is not found."""
        screen = self.screen
        # The first row that crosses the date, the drawer closed. The pointer on the date opens the drawer, which
        # slides the date down: the date is measured once the drawer is held open, then put back on that row.
        top = None
        for y in range(2, round(screen.height / 12), 3):
            run = screen.run_along_row(y, lambda x, row: screen.topmost_name(x, row) == DATE, 0, screen.width // 2, 4)
            if run is not None:
                top = run[0], y
                break
        if top is None:
            raise RuntimeError("no date at the top of the screen")
        screen.park()
        # While time warps, the time display keeps its drawer open, whatever the pointer does.
        ksptest.call("set_warp", rate_index=HOLD_WARP)
        try:
            time.sleep(SETTLE_S)
            hit = None
            for y in range(top[1], round(screen.height / 6)):
                if screen.topmost_name(top[0] + 2, y) == DATE:
                    hit = top[0] + 2, y
                    break
            if hit is None:
                raise RuntimeError("no date in the time display, the drawer open")
            date = screen.measure(hit, lambda x, y: screen.topmost_name(x, y) == DATE)
            self.found["date"] = Rect(date.left, top[1], date.right, top[1] + date.bottom - date.top)
            hit = None
            for y in range(date.bottom, round(screen.height / 6), 3):
                run = screen.run_along_row(y, lambda x, row: screen.topmost(x, row) == SUNRISE, 0, screen.width // 2,
                                           4)
                if run is not None:
                    hit = (run[0] + run[1]) // 2, y
                    break
            if hit is None:
                raise RuntimeError("no sunrise button below the time display, the drawer open")
            self.found["sunrise"] = screen.measure(hit, lambda x, y: screen.topmost(x, y) == SUNRISE)
        finally:
            ksptest.call("set_warp", rate_index=0)
        screen.park()
        self.log_found()

    def find_alarm(self):
        """Finds the alarm clock button, left of the time display. Fails when it is not found."""
        screen = self.screen
        for y in range(2, round(screen.height / 6), 3):
            run = screen.run_along_row(y, lambda x, row: screen.topmost(x, row) == ALARM_BUTTON, 0,
                                       screen.width // 4, 3)
            if run is not None:
                self.found["alarm"] = screen.measure(((run[0] + run[1]) // 2, y),
                                                     lambda x, row: screen.topmost(x, row) == ALARM_BUTTON)
                self.log_found()
                return
        raise RuntimeError("no alarm clock button at the top left of the screen")

    def find_part_header(self):
        """Finds the header of the first container of the construction mode's list of parts: the rectangle over which
        it lies under the pointer, down a column through the left of the list. Fails when it is not found."""
        screen = self.screen
        x = self.found["place"].left // 3
        for y in range(round(screen.height / 48), screen.height // 3, 2):
            if screen.lies_under(x, y, PART_HEADER):
                self.found["header"] = screen.measure((x, y), lambda px, py: screen.lies_under(px, py, PART_HEADER))
                self.log_found()
                return
        raise RuntimeError("no header of a container in the construction mode's list of parts")

    def log_found(self):
        ksptest.entry("found", {name: rect.as_dict() for name, rect in self.found.items()})


# --- Playing: the protocols --------------------------------------------------------------------------------------

def read_parts():
    """Reads how many parts each craft holds, and the kerbal's state; one entry per craft, one for the kerbal."""
    for craft in CRAFT:
        try:
            parts = len(ksptest.call("list_parts", vessel=craft, brief=True))
        except RuntimeError:
            parts = None  # the capsule broke up as the save loaded
        ksptest.entry("craft", {"vessel": craft, "parts": parts})
    eva = (ksptest.call("get_state").get("vessel") or {}).get("eva") or {}
    ksptest.entry("kerbal", {"state": eva.get("state"), "held": eva.get("held")})


def start(folder, save):
    """Loads the save, every craft at rest, reads the scene, hides the next alarm when it shows, and rests the pointer.
    Returns the game's window."""
    load(folder, save)
    read_parts()
    screen = Screen()
    ksptest.entry("window", {"width": screen.width, "height": screen.height})
    screen.park(3)
    showing = ksptest.call("get_state").get("nextAlarmShowing")
    ksptest.entry("next alarm", {"showing": showing})
    if showing:
        run = Run(screen)
        run.find_alarm()
        ksptest.call("mouse_click", x=run.found["alarm"].middle()[0], y=run.found["alarm"].middle()[1])
        screen.park()
    return screen


def open_construction_mode(screen):
    """Opens the EVA construction mode, as its button in the toolbar does."""
    ksptest.read("construction_tool", panel="open")
    screen.park()


def tools(folder, save):
    """In construction mode: the middle of the Move tool clicked; the pointer rested on the top of the Place tool,
    from the middle of the screen, then clicked there; the warp let end, and the construction mode opened again if it
    closed, as a time warp may do; the middle of the Rotate tool clicked, then the middle of the Place tool."""
    run = Run(start(folder, save), construction_mode=True)
    open_construction_mode(run.screen)
    run.find_tools()
    run.screen.park()
    place, move, rotate = run.found["place"], run.found["move"], run.found["rotate"]
    run.click("middle of the Move tool", move.middle())
    run.rest_on("pointer on the top of the Place tool", place.top_quarter(), came_from=run.screen.rest, steps=8)
    run.click("top of the Place tool", place.top_quarter())
    still_open = ksptest.call("construction_tool")["panelOpen"]
    ksptest.entry("construction mode", {"open": still_open})
    if not still_open:
        open_construction_mode(run.screen)
    run.click("middle of the Rotate tool", rotate.middle())
    run.click("middle of the Place tool", place.middle())
    ksptest.call("construction_tool", panel="close")


def drawer(folder, save):
    """Out of construction mode: the pointer rested below the time display, where the sunrise button shows once the
    drawer is open; then on the date, which opens the drawer; moved from the date to the sunrise button in eight
    steps, as a hand does, and clicked there; the warp let end."""
    run = Run(start(folder, save))
    run.find_drawer()
    date, sunrise = run.found["date"], run.found["sunrise"]
    run.rest_on("pointer below the time display", sunrise.middle())
    run.screen.park()
    run.rest_on("pointer on the date", date.middle())
    run.rest_on("pointer on the sunrise button, from the date", sunrise.middle(), came_from=date.middle(), steps=8)
    run.click("middle of the sunrise button", sunrise.middle())


def alarm(folder, save):
    """In construction mode: the alarm clock button clicked, which shows the next alarm and slides the time display
    down; the tools and the list found again; the middle of the Move tool clicked, then the top of the Place tool; the
    pointer rested on the middle of the first header of the list; the alarm clock button clicked again, which hides
    the next alarm; the middle of the Move tool clicked, then the top of the Place tool."""
    run = Run(start(folder, save), construction_mode=True)
    open_construction_mode(run.screen)
    run.find_alarm()
    run.find_tools()
    run.find_part_header()
    run.screen.park()
    run.click("alarm clock button", run.found["alarm"].middle())
    # The alarm clock button goes down with the time display: found again, with the tools and the list.
    run.find_alarm()
    run.find_tools()
    run.find_part_header()
    run.click("middle of the Move tool, the next alarm showing", run.found["move"].middle())
    run.click("top of the Place tool, the next alarm showing", run.found["place"].top_quarter())
    run.rest_on("pointer on the first header of the list, the next alarm showing", run.found["header"].middle())
    run.click("alarm clock button, again", run.found["alarm"].middle())
    run.find_tools()
    run.click("middle of the Move tool, the next alarm hidden again", run.found["move"].middle())
    run.click("top of the Place tool, the next alarm hidden again", run.found["place"].top_quarter())
    ksptest.call("construction_tool", panel="close")


def station(folder, save):
    """The save loaded, the tracking station entered: its warp-to-morning button clicked, nothing selected; the
    kerbal's row clicked, which selects it; the button clicked again; the warp let end. When the capsule broke up as
    the save loaded, the station shows the kerbal's row lit with nothing selected, and a click on it does nothing (the
    stock defect TrackingSelectionFix mends): the save is then loaded again, STATION_LOADS times at most."""
    row = None
    for attempt in range(STATION_LOADS):
        screen = start(folder, save)
        ksptest.call("go_to_scene", scene="TRACKSTATION")
        screen.park()
        listed = ksptest.read("read_tracking_station")
        rows = [r for r in listed["rows"] if r["vessel"] == KERBAL]
        if not rows:
            raise RuntimeError("no row of %s in the tracking station" % KERBAL)
        if not rows[0]["lit"] or listed["selected"] == KERBAL:
            row = rows[0]
            break
        ksptest.note("the kerbal's row lit with nothing selected, the capsule lost: loading the save again")
        ksptest.call("go_to_scene", scene="SPACECENTER")
    if row is None:
        raise RuntimeError("the kerbal's row stayed lit with nothing selected")
    run = Run(screen)
    hit = None
    for y in range(2, round(screen.height / 12), 3):
        found = screen.run_along_row(y, lambda x, r: screen.topmost(x, r) == STATION_SUNRISE, 0, screen.width // 2, 3)
        if found is not None:
            hit = (found[0] + found[1]) // 2, y
            break
    if hit is None:
        raise RuntimeError("no warp-to-morning button at the top of the tracking station")
    run.found["sunrise"] = screen.measure(hit, lambda x, y: screen.topmost(x, y) == STATION_SUNRISE)
    run.log_found()
    screen.park()
    sunrise = run.found["sunrise"].middle()
    run.click("warp-to-morning button, nothing selected", sunrise)
    run.click("row of the kerbal", (row["x"], row["y"]))
    ksptest.read("read_tracking_station")
    run.click("warp-to-morning button, the kerbal selected", sunrise)


PLAY = {TOOLS: tools, DRAWER: drawer, ALARM: alarm, STATION: station}


def play(options, page):
    """Plays the protocols of the page on the save of its install, one section each, the save loaded again before
    each."""
    save, = SAVES[page][options.install]
    folder = GROUP.folder(options)
    ksptest.begin(options)
    ksptest.open_game(folder)
    for protocol in PROTOCOLS[page]:
        ksptest.section(protocol)
        PLAY[protocol](folder, save)
    ksptest.finish(options)


# --- Extracting --------------------------------------------------------------------------------------------------

# The steps of each protocol, as the pages show them, in order: (step, what the page calls it).
PROTOCOL_STEPS = {
    TOOLS: ["middle of the Move tool", "pointer on the top of the Place tool", "top of the Place tool",
            "middle of the Rotate tool", "middle of the Place tool"],
    DRAWER: ["pointer below the time display", "pointer on the date", "pointer on the sunrise button, from the date",
             "middle of the sunrise button"],
    ALARM: ["alarm clock button", "middle of the Move tool, the next alarm showing",
            "top of the Place tool, the next alarm showing",
            "pointer on the first header of the list, the next alarm showing", "alarm clock button, again",
            "middle of the Move tool, the next alarm hidden again",
            "top of the Place tool, the next alarm hidden again"],
    STATION: ["warp-to-morning button, nothing selected", "row of the kerbal",
              "warp-to-morning button, the kerbal selected"],
}
TITLES = {TOOLS: "The construction tools", DRAWER: "The warp-to-morning drawer",
          ALARM: "The construction mode with the next alarm", STATION: "The tracking station"}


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


def time_cell(click):
    """What the game's time did after a click: warping, and by how many hours once the warp ended; or normal."""
    if click.get("warpRate", 1) > 1 or click.get("ut", 0) - click["utBefore"] > WARPED_S:
        end = click.get("utAfterWarp", click.get("ut"))
        return "warps, +%.1f h" % ((end - click["utBefore"]) / 3600)
    return "normal"


def step_row(entries, step):
    """The row of one step: what a click there reaches, the topmost object for a pointer at rest, the tool selected
    after a click, what time did."""
    click = last(entries, "click", step)
    pointer = last(entries, "pointer", step)
    if click is not None:
        return [step, "%d, %d" % (click["x"], click["y"]), click["under"] or "nothing", "",
                TOOL_NAMES.get(click.get("tool"), click.get("tool") or ""), time_cell(click)]
    if pointer is not None:
        return [step, "%d, %d" % (pointer["x"], pointer["y"]), pointer["under"] or "nothing",
                pointer["topmost"] or "nothing", "", ""]
    return [step, "not played", "", "", "", ""]


def extract(raw, log, page):
    """The Markdown of a run: for each protocol of the page, its steps; then a section the page does not show, for
    the non-regression tests only (validate.py reads every table)."""
    sections = dict(ksptest.parse_log(raw))
    counts = log_counts(log)
    for protocol in PROTOCOLS[page]:
        entries = sections.get(protocol, [])
        print("## %s" % TITLES[protocol])
        print()
        print(ksptest.table(["step", "point", "under the pointer", "topmost", "tool after", "time"],
                            [step_row(entries, step) for step in PROTOCOL_STEPS[protocol]]))
        print()
        if protocol == STATION:
            rows = []
            for e in entries:
                if e["source"] == "read_tracking_station":
                    rows.append([e["data"].get("selected") or "nothing",
                                 ", ".join("%s%s" % (r["vessel"], " (lit)" if r.get("lit") else "")
                                           for r in e["data"]["rows"])])
            print("### The list")
            print()
            print(ksptest.table(["selected", "rows"], rows))
            print()

    print("## Non-regression only")
    print()
    print("### KSP.log")
    print()
    print(ksptest.table(["line", "count"], [[name, counts[name]] for name, _ in LOG]))
    print()
    print("### Each load")
    print()
    rows = []
    for protocol in PROTOCOLS[page]:
        entries = sections.get(protocol, [])
        loads = [i for i, e in enumerate(entries) if e["source"] == "window"]
        window = last(entries, "window") or {}
        kerbal = last(entries, "kerbal") or {}
        alarm_shown = last(entries, "next alarm") or {}
        mode = last(entries, "construction mode")
        rows.append([protocol, len(loads), "%s x %s" % (window.get("width"), window.get("height")),
                     ", ".join("%s %s" % (c, (last(entries, "craft", vessel=c) or {}).get("parts")) for c in CRAFT),
                     kerbal.get("state", "none"), alarm_shown.get("showing"),
                     "" if mode is None else ("open" if mode["open"] else "closed, opened again")])
    print(ksptest.table(["protocol", "loads", "window", "parts", "Bill", "next alarm at the start",
                         "construction mode after the top of Place"], rows))
    print()
    print("### Found")
    print()
    rows = []
    for protocol in PROTOCOLS[page]:
        for e in sections.get(protocol, []):
            if e["source"] == "found":
                for name, r in e["data"].items():
                    rows.append([protocol, name, "%d, %d to %d, %d" % (r["left"], r["top"], r["right"], r["bottom"])])
    print(ksptest.table(["protocol", "object", "rectangle"], rows))


# --- Validating --------------------------------------------------------------------------------------------------

# The claims, by protocol: (id, the claim, what stock shows when it lacks this fix there). A claim the stock of a page
# fails (DEFECTS) is checked as that defect on stock, and marked (fix) with this mod.
CLAIMS = {
    TOOLS: [("move", "the click on the middle of the Move tool selects it",
             "the click on the middle of the Move tool does not select it"),
            ("place top under", "the top of the Place tool takes the click",
             "the top of the Place tool does not take the click: the time display or its drawer lies over it"),
            ("place top selects", "the click on the top of the Place tool selects it",
             "the click on the top of the Place tool does not select it"),
            ("place top no warp", "the click on the top of the Place tool does not warp time",
             "the click on the top of the Place tool warps time"),
            ("rotate", "the click on the middle of the Rotate tool selects it",
             "the click on the middle of the Rotate tool does not select it"),
            ("place middle", "the click on the middle of the Place tool selects it",
             "the click on the middle of the Place tool does not select it")],
    DRAWER: [("below", "the pointer below the time display does not bring the sunrise button under it",
              "the pointer below the time display brings the sunrise button under it"),
             ("reach", "from the date, the pointer reaches the sunrise button", None),
             ("warps", "the click on the sunrise button warps to the morning", None)],
    ALARM: [("alarm place top under", "the next alarm showing, the top of the Place tool takes the click",
             "the next alarm showing, the top of the Place tool does not take the click"),
            ("alarm place top selects", "the next alarm showing, the click on the top of the Place tool selects it",
             "the next alarm showing, the click on the top of the Place tool does not select it"),
            ("header", "the next alarm showing, the header of the first container of the list shows under the "
                       "pointer", "the next alarm showing, the header of the first container of the list does not "
                                  "show under the pointer"),
            ("hidden move", "the next alarm hidden again, the click on the middle of the Move tool selects it",
             "the next alarm hidden again, the click on the middle of the Move tool does not select it"),
            ("hidden place top", "the next alarm hidden again, the click on the top of the Place tool selects it",
             "the next alarm hidden again, the click on the top of the Place tool does not select it")],
    STATION: [("greyed", "nothing selected, the click on the warp-to-morning button does not warp time", None),
              ("selected", "the click on the kerbal's row selects the kerbal", None),
              ("station warps", "the kerbal selected, the click on the warp-to-morning button warps to the morning",
               None)],
}
# What stock shows wrong, by page: in a 1280 x 720 window at 100 %, the drawer under the top of the Place tool, and
# the time display over the construction mode once the next alarm shows. The time display alone at 150 % covers the
# middle of the Move and Rotate tools too, and the top of the Place tool itself, so that this click neither selects
# nor warps; the next alarm hidden again, its MET button still covers the middle of the Move tool. Alone at 80 %, its
# drawer no longer reaches the tools, but still opens below it, and still covers the first row of the list with the
# next alarm shown (2026-12-17 run).
USUAL = {"place top under", "place top selects", "place top no warp", "place middle", "below",
         "alarm place top under", "alarm place top selects", "header", "hidden place top"}
DEFECTS = {page: USUAL for page in PROTOCOLS}
DEFECTS["time-150"] = (USUAL - {"place top no warp"}) | {"move", "rotate", "hidden move"}
DEFECTS["time-80"] = {"below", "header"}
DEFECTS[STATION_PAGE] = set()


def selects(rows, before, step, tool):
    """Whether the click of step selects tool: the tool selected after it, and, when before names the click before
    it, another tool selected after that one, so that the click is the one that changed it."""
    if before is not None and rows.get(before, {}).get("tool after") == tool:
        return False
    return rows.get(step, {}).get("tool after") == tool


def outcomes(protocol, rows):
    """{claim id: (whether it holds, the cells it reads)} of a protocol, from the rows of its table by step."""
    def cells(*steps):
        return "; ".join("%s: under %s, tool %s, time %s" % (s, rows.get(s, {}).get("under the pointer"),
                                                             rows.get(s, {}).get("tool after") or "-",
                                                             rows.get(s, {}).get("time") or "-") for s in steps)

    def warps(step):
        return (rows.get(step, {}).get("time") or "").startswith("warps")

    s = PROTOCOL_STEPS[protocol]
    if protocol == TOOLS:
        move, pointer, top, rotate, middle = s
        return {"move": (selects(rows, None, move, "move"), cells(move)),
                "place top under": (rows.get(pointer, {}).get("under the pointer") == TOOL_OBJECTS["place"]
                                    and rows.get(top, {}).get("under the pointer") == TOOL_OBJECTS["place"],
                                    cells(pointer, top)),
                "place top selects": (selects(rows, move, top, "place"), cells(move, top)),
                "place top no warp": (not warps(top), cells(top)),
                "rotate": (selects(rows, top, rotate, "rotate"), cells(top, rotate)),
                "place middle": (selects(rows, rotate, middle, "place"), cells(rotate, middle))}
    if protocol == DRAWER:
        below, _, reach, click = s
        return {"below": (rows.get(below, {}).get("under the pointer") != SUNRISE, cells(below)),
                "reach": (rows.get(reach, {}).get("under the pointer") == SUNRISE, cells(reach)),
                "warps": (warps(click), cells(click))}
    if protocol == ALARM:
        _, move, top, header, _, hidden_move, hidden_top = s
        return {"alarm place top under": (rows.get(top, {}).get("under the pointer") == TOOL_OBJECTS["place"],
                                          cells(top)),
                "alarm place top selects": (selects(rows, move, top, "place"), cells(move, top)),
                "header": (rows.get(header, {}).get("topmost") == PART_HEADER,
                           "%s: topmost %s" % (header, rows.get(header, {}).get("topmost"))),
                "hidden move": (selects(rows, None, hidden_move, "move"), cells(hidden_move)),
                "hidden place top": (selects(rows, hidden_move, hidden_top, "place"), cells(hidden_move, hidden_top))}
    greyed, row, selected = s
    return {"greyed": (not warps(greyed), cells(greyed)),
            "selected": (rows.get(row, {}).get("under the pointer") not in (None, "nothing"), cells(row)),
            "station warps": (warps(selected), cells(selected))}


def check_protocols(checks, tables, page, install):
    """The claims of each protocol of the page: on stock, the defects of DEFECTS as stock shows them, the other claims
    as written; with this mod, every claim as written, those of DEFECTS marked (fix)."""
    fixed = install in WITH_THIS_MOD
    for protocol in PROTOCOLS[page]:
        rows = {r["step"]: r for r in tables.get(TITLES[protocol], [[]])[0]}
        found = outcomes(protocol, rows)
        if protocol == STATION:
            lists = tables.get("The list", [[]])[0]
            ok = len(lists) >= 2 and lists[-1].get("selected") == KERBAL
            found["selected"] = (ok, "selected after the click: %s" % (lists[-1].get("selected") if lists else None))
        for claim_id, claim, defect in CLAIMS[protocol]:
            ok, detail = found[claim_id]
            label = "%s: %s" % (protocol, claim)
            if claim_id in DEFECTS[page] and not fixed:
                checks.check("%s: %s" % (protocol, defect), not ok, detail=detail)
            else:
                checks.check(label, ok, fix=claim_id in DEFECTS[page], detail=detail)


def check_common(checks, tables, page, install):
    """The claims that do not depend on what this mod promises: the protocol ran as written; and what this mod writes
    in KSP.log."""
    fixed = install in WITH_THIS_MOD
    log = {r["line"]: r["count"] for r in tables.get("KSP.log", [[]])[0]}
    wanted = "1" if fixed else "0"
    checks.check("KSP.log: Construction Toolbar on %s time(s)" % wanted, log.get("Construction Toolbar on") == wanted,
                 fix=fixed, detail=log.get("Construction Toolbar on", "not read"))
    if fixed:
        checks.check("KSP.log: its two patches installed", log.get("drawer fix installed") == "1"
                     and log.get("alarm fix installed") == "1", fix=True,
                     detail="%s, %s" % (log.get("drawer fix installed"), log.get("alarm fix installed")))
        if STATION not in PROTOCOLS[page]:
            checks.check("KSP.log: the drawer of the time display filtered at each load",
                         ksptest.number(log.get("drawer filtered")) == ksptest.number(log.get("initializing flight "
                                                                                              "mode")),
                         fix=True, detail="%s, %s loads" % (log.get("drawer filtered"),
                                                            log.get("initializing flight mode")))
        if ALARM in PROTOCOLS[page]:
            checks.check("KSP.log: the construction mode moved down once and back once",
                         log.get("block moved down") == "1" and log.get("block back") == "1", fix=True,
                         detail="%s, %s" % (log.get("block moved down"), log.get("block back")))
    loads = {r["protocol"]: r for r in tables.get("Each load", [[]])[0]}
    width = SCALES.get(page, {}).get("SCREEN_RESOLUTION_WIDTH", 1280)
    height = SCALES.get(page, {}).get("SCREEN_RESOLUTION_HEIGHT", 720)
    for protocol in PROTOCOLS[page]:
        r = loads.get(protocol, {})
        checks.check("%s: the window is %d x %d" % (protocol, width, height), r.get("window") == "%d x %d"
                     % (width, height), detail=r.get("window"))
        checks.check("%s: Bill stands idle once the save is loaded, the next alarm hidden" % protocol,
                     (r.get("Bill") or "").startswith("Idle") and r.get("next alarm at the start") == "False",
                     detail="%s; next alarm %s" % (r.get("Bill"), r.get("next alarm at the start")))
    return log


# --- The save made again with this mod (_setup/, construction.py) -------------------------------------------------

SAVED_CLAIM = "the save holds the capsule and Bill, as the save it started from"


def read_scene(page):
    """Reads the craft, and Bill standing beside the capsule."""
    read_parts()


def extract_scene(loaded, page):
    """How many parts each craft holds, and Bill's state."""
    rows = []
    for craft in CRAFT:
        found = last(loaded, "craft", vessel=craft)
        rows.append([craft, "none" if found is None or found["parts"] is None else found["parts"]])
    print(ksptest.table(["craft", "parts"], rows))
    print()
    print("## Bill")
    print()
    kerbal = last(loaded, "kerbal") or {}
    print(ksptest.table(["state", "held"], [[kerbal.get("state", "none"), kerbal.get("held")]]))


def in_save(vessel, page):
    """The craft loaded: the save holds asteroids too, never loaded."""
    return vessel.get("name") in CRAFT


def check_scene(checks, tables, page):
    """The capsule with its parts, Bill standing idle, nothing in hand."""
    craft = {r["craft"]: r for r in tables.get("Saved again with this mod", [[]])[0]}
    for name, parts in CRAFT.items():
        found = craft.get(name, {})
        checks.check("%s holds its %d part(s)" % (name, parts), found.get("parts") == str(parts),
                     detail="%s parts" % found.get("parts"))
    kerbal = (tables.get("Bill", [[]])[0] or [{}])[0]
    checks.check("Bill stands idle, nothing in hand", (kerbal.get("state") or "").startswith("Idle")
                 and kerbal.get("held") == "None", detail="%s, holding %s" % (kerbal.get("state"), kerbal.get("held")))
