"""Plays the protocols of Brakes Button Fix: the three buttons right of the altimeter, the altimeter's drawer, and
the IVA and map views.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but
Python 3: no AI, no package to install. Start KSP with KSP-Util-MCPServer installed, copy brakes-button.sfs into
a sandbox game, then run:

    python run-buttons.py --folder <your sandbox game> --out out

brakes-button.sfs holds a small crewed capsule on the launch pad, the active vessel, its brakes, lights and gear
off. Each protocol loads it first, from the space centre: the game is opened there first when KSP is at its main
menu. The kerbal on EVA protocol loads brakes-button-eva.sfs instead, copied into the same game: the same
capsule, at night, its pilot on EVA standing next to it and facing it, the active vessel, its brakes, lights and
gear off.

The script plays the game as it stands: the mods installed, the size of the window, the interface scales and the
place of KSP Community Fixes' altimeter are set before KSP starts. "all" plays the four protocols; the other
places of the altimeter and the other interface scales are the buttons protocol played again in each. The script
clicks with the server's mouse tools, mouse_move and mouse_click, which move the game's pointer and press its
buttons as a mouse does, and switches views with its map_view and iva_view tools, as the M and C keys do. It
finds what it clicks by moving the pointer over the screen first and reading which interface objects lie under
it, the topmost first and the ones beneath too, so the same script plays any window size, interface scale and
place of the altimeter:

- each of the three buttons right of the altimeter: for the brakes button, the rectangle over which it lies
  under the pointer, whatever lies over it; for the lights and gear buttons, above it, each partly beneath the
  one above it, the rectangle over which each is the topmost object. The script clicks the middle of a button,
  or its lower left, a quarter of the way across from its left edge and three quarters of the way down, a point
  where the brakes button shows;
- the altimeter: the point of the top row of pixels two buttons' widths left of the buttons, over the altimeter,
  where the pointer opens its drawer;
- the drawer's Space Center button: the middle of the rows of its column where it is the topmost object, while
  the drawer is open.

Between two steps, the pointer rests in the middle of the screen, away from the top, where it would open the
altimeter's drawer.

The buttons (--protocol buttons): rest the pointer on the lower left of the brakes button, then on its middle;
click the lower left of the brakes button, then its middle, then its lower left again; click the lower left of
the lights button, then of the gear button.

The drawer (--protocol drawer): move the pointer to the top of the screen over the altimeter, which opens its
drawer; move it straight onto the lower left of the brakes button, which the open drawer covers, and click; click
the middle of the brakes button; move the pointer to the top over the altimeter again, then click the drawer's
Space Center button.

The IVA and map views (--protocol views): enter the IVA view, leave it, then click the lower left of the brakes
button; enter the map view, leave it, then click the lower left of the brakes button again.

The kerbal on EVA (--protocol eva): the camera moved close to the kerbal, 5 m away from its side, looking west,
15 degrees from above, the buttons protocol played again. Its lights button toggles the kerbal's lamp, which
lights the capsule it faces.

A screenshot is taken at the start and after every step, as a PNG the size of the window; while the pointer
rests on a button, the pointer is drawn on it where it was, screenshots leaving it out. With Pillow installed,
each is also cropped as the pages show them, 640 pixels wide, as a JPEG: the buttons and the gauge left of them
for the buttons and the views, the whole altimeter and its drawer for the drawer, the whole window for the IVA
view, the map view and the space centre. On EVA, the kerbal and the capsule are also shot at the start and after
the click on the lights button, for the kerbal's lamp. The script prints each point it clicks with the object under it, and
writes them to runs.json, with the state of the action groups after each step as the server reads it. KSP is
left running at the end.
"""
import argparse
import json
import os
import time
import urllib.request

URL = None

# The interface objects of the three buttons right of the altimeter, by the action group they toggle.
BUTTONS = {"brakes": "ButtonActionGroupBrakes", "lights": "ButtonActionGroupLights", "gear": "ButtonActionGroupGears"}

# The altimeter's frame, and the button of its drawer the script clicks.
FRAME = "SlideFrameParent"
SPACE_CENTER = "ButtonSpaceCenter"

# The flight camera of the kerbal on EVA protocol: 5 m from the kerbal, looking west, a little from above.
KERBAL_CAMERA = {"distance": 5, "heading": 270, "pitch": 15}

# How long an action group takes to take a new click, and the drawer to slide, a tooltip to show, in seconds.
SETTLE = 1.8


def call(tool, **args):
    """Calls one tool of KSP-Util-MCPServer and returns its answer, decoded from JSON when it is JSON."""
    body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": "tools/call",
                       "params": {"name": tool, "arguments": args}}).encode()
    request = urllib.request.Request(URL, body, {"Content-Type": "application/json"})
    with urllib.request.urlopen(request, timeout=900) as response:
        result = json.loads(response.read())["result"]
    text = result["content"][0].get("text", "") if result["content"] else ""
    if result.get("isError"):
        raise RuntimeError(tool + ": " + text)
    try:
        return json.loads(text)
    except ValueError:
        return text


def log(*parts):
    print(time.strftime("%H:%M:%S"), *parts, flush=True)


class Screen:
    """The game's window: its size, where the pointer rests between steps, and what lies under a point."""

    def __init__(self):
        answer = self.move(0, 100)
        self.width, self.height = answer["window"]["width"], answer["window"]["height"]
        # Empty space in flight: the middle of the screen, far from the top.
        self.rest = (self.width // 2, round(self.height * 0.55))

    @staticmethod
    def move(x, y):
        # The game may miss a move now and then while it loads something: tried again.
        for attempt in range(5):
            try:
                return call("mouse_move", x=x, y=y)
            except RuntimeError as e:
                if attempt == 4:
                    raise
                log("mouse_move failed, trying again:", e)
                time.sleep(0.5)

    def under(self, x, y):
        """The interface objects under x, y, the topmost first, each with the object a click on it reaches."""
        return self.move(x, y)["ui"]

    def lies_under(self, x, y, name):
        """Whether the object named lies under x, y, on top or beneath something else."""
        return any(name in (item["name"], item.get("clickHandler")) for item in self.under(x, y))

    def topmost(self, x, y):
        """The interface object a click at x, y reaches, or None."""
        objects = self.under(x, y)
        return objects[0]["clickHandler"] if objects else None

    def park(self, seconds=SETTLE):
        """Rests the pointer on empty space, and lets the interface settle."""
        self.move(*self.rest)
        time.sleep(seconds)

    def run_along_row(self, y, test, x_from, x_to, step=1):
        """The first and last x of the first run of pixels of row y, between x_from and x_to, for which test
        holds at x, y, or None."""
        first = last = None
        for x in range(x_from, x_to, step):
            if test(x, y):
                if first is None:
                    first = x
                last = x
            elif first is not None:
                break
        return (first, last) if first is not None else None

    def run_down_column(self, x, test, y_from, y_to):
        """The first and last y of the first run of pixels of column x, from y_from down to y_to, for which
        test holds at x, y, or None."""
        first = last = None
        for y in range(y_from, y_to):
            if test(x, y):
                if first is None:
                    first = y
                last = y
            elif first is not None:
                break
        return (first, last) if first is not None else None


class Button:
    """One of the three buttons right of the altimeter: the rectangle over which it lies under the pointer."""

    def __init__(self, name, left, top, right, bottom):
        self.name, self.left, self.top, self.right, self.bottom = name, left, top, right, bottom

    def middle(self):
        return (self.left + self.right) // 2, (self.top + self.bottom) // 2

    def lower_left(self):
        """A quarter of the way across from the left edge, three quarters of the way down."""
        return (round(self.left + (self.right - self.left) * 0.25), round(self.top + (self.bottom - self.top) * 0.75))

    def as_dict(self):
        return {"left": self.left, "top": self.top, "right": self.right, "bottom": self.bottom,
                "middle": self.middle(), "lowerLeft": self.lower_left()}


class Run:
    """One protocol played: its screenshots, the points it clicked and the state of the action groups."""

    def __init__(self, screen, out):
        self.screen = screen
        self.out = out
        self.steps = []
        self.buttons = {}

    def shot(self, name, crop, pointer=None):
        """Takes a screenshot named after the step and crops it as the pages show it. With pointer, the pointer
        stays where it is and is drawn there; otherwise it rests first."""
        if pointer is None:
            self.screen.park()
        path = os.path.abspath(os.path.join(self.out, name + ".png"))
        call("screenshot", path=path, return_image=False)
        state = call("get_state")
        vessel = state.get("vessel") or {}
        groups = {group: vessel.get(group) for group in BUTTONS}
        self.steps.append({"step": name, "screenshot": name + ".png", "scene": state["scene"], "groups": groups})
        log(name, state["scene"], groups)
        crop_image(path, os.path.join(self.out, "cropped", name + ".jpg"), crop, pointer)

    def click(self, x, y, what=""):
        """Clicks at x, y, and records the point and the object that takes the click there."""
        # The pointer goes there first: what lies under it before the click, the click itself changing it.
        under = self.screen.topmost(x, y)
        call("mouse_click", x=x, y=y)
        self.steps.append({"click": what, "x": x, "y": y, "under": under})
        log("click at %d, %d (%s), over %s" % (x, y, what, under))

    def find_buttons(self):
        """Finds the three buttons right of the altimeter. Fails when one is not found."""
        screen = self.screen
        brakes = BUTTONS["brakes"]
        # Rows a few pixels apart, right of the left quarter of the screen, down from below the top of the
        # screen, where the pointer would open the altimeter's drawer, until one crosses the brakes button.
        hit = None
        for y in range(round(screen.height / 24), screen.height // 3, 4):
            run = screen.run_along_row(y, lambda x, row: screen.lies_under(x, row, brakes),
                                       screen.width // 4, screen.width, 3)
            if run is not None:
                hit = (run[0] + run[1]) // 2, y
                break
        if hit is None:
            raise RuntimeError("the brakes button is not in the top third of the screen")
        self.buttons["brakes"] = self.measure("brakes", hit, on_top=False)
        # The lights and gear buttons lie above it, in the same column, each partly beneath the one above it:
        # measured where each is the topmost object.
        x = self.buttons["brakes"].middle()[0]
        for group, below in (("gear", "brakes"), ("lights", "gear")):
            found = None
            for y in range(self.buttons[below].top - 1, -1, -1):
                if screen.topmost(x, y) == BUTTONS[group]:
                    found = (x, y)
                    break
            if found is None:
                raise RuntimeError("no %s button above the %s button" % (group, below))
            self.buttons[group] = self.measure(group, found, on_top=True)
        self.steps.append({"buttons": {name: button.as_dict() for name, button in self.buttons.items()}})
        for name, button in self.buttons.items():
            log("%s button from %d, %d to %d, %d" % (name, button.left, button.top, button.right, button.bottom))
        screen.park()

    def measure(self, group, point, on_top):
        """The rectangle of the button of that group, from a point where it lies under the pointer (on_top:
        where it is the topmost object): along the row of that point, then down the column through the middle
        of that run, then along the middle row."""
        screen = self.screen
        name = BUTTONS[group]
        if on_top:
            test = lambda x, y: screen.topmost(x, y) == name
        else:
            test = lambda x, y: screen.lies_under(x, y, name)
        x, y = point
        row = self.extend(test, x, y, horizontal=True)
        x = (row[0] + row[1]) // 2
        column = self.extend(test, x, y, horizontal=False)
        y = (column[0] + column[1]) // 2
        row = self.extend(test, x, y, horizontal=True)
        return Button(group, row[0], column[0], row[1], column[1])

    def extend(self, test, x, y, horizontal):
        """The first and last pixel of the run through x, y, along its row or down its column, for which test
        holds."""
        limit = self.screen.width if horizontal else self.screen.height
        start = x if horizontal else y
        at = (lambda v: test(v, y)) if horizontal else (lambda v: test(x, v))
        low = start
        while low - 1 >= 0 and at(low - 1):
            low -= 1
        high = start
        while high + 1 < limit and at(high + 1):
            high += 1
        return low, high

    def buttons_crop(self):
        """The crop of the buttons, the gauge left of them and the tooltip right of them: five buttons' widths,
        from the top of the screen to a button's height below the brakes button."""
        brakes = self.buttons["brakes"]
        width = brakes.right - brakes.left
        return (round(brakes.right - 3.5 * width), 0, round(brakes.right + 1.5 * width),
                round(brakes.bottom + (brakes.bottom - brakes.top)))

    def kerbal_crop(self):
        """The crop of the kerbal on EVA and the capsule it faces, the camera set to KERBAL_CAMERA: the kerbal in
        the middle of the screen, the capsule right of it."""
        width, height = self.screen.width, self.screen.height
        return round(width * 0.40), round(height * 0.18), round(width * 0.75), round(height * 0.62)

    def drawer_crop(self):
        """The crop of the whole altimeter and its drawer, open: nine buttons' widths left of the buttons, down
        to twice as far below the brakes button as the buttons crop."""
        brakes = self.buttons["brakes"]
        width = brakes.right - brakes.left
        height = brakes.bottom - brakes.top
        return (round(brakes.right - 9.5 * width), 0, round(brakes.right + 0.5 * width),
                round(brakes.bottom + 2.2 * height))

    def altimeter_top(self):
        """The point of the top row of pixels over the altimeter where the pointer opens its drawer: two
        buttons' widths left of the buttons."""
        brakes = self.buttons["brakes"]
        x = round(brakes.left - 2 * (brakes.right - brakes.left))
        if not self.screen.lies_under(x, 0, FRAME):
            raise RuntimeError("the altimeter is not at the top of the screen at x %d" % x)
        return x, 0

    def open_drawer(self):
        """Moves the pointer to the top of the screen over the altimeter, which opens its drawer."""
        x, y = self.altimeter_top()
        self.screen.move(x, y)
        time.sleep(SETTLE)
        return x, y


def crop_image(source, target, box, pointer):
    """Crops a screenshot to box (left, top, right, bottom; None for the whole image), draws the pointer at
    pointer if given, and saves it 640 pixels wide as a JPEG. Does nothing without Pillow."""
    try:
        from PIL import Image, ImageDraw
    except ImportError:
        return
    image = Image.open(source).convert("RGB")
    if pointer is not None:
        # An arrow pointer, its tip on the point, the size of the system's at 100 %.
        x, y = pointer
        shape = [(0, 0), (0, 17), (4, 13), (7, 20), (10, 19), (7, 12), (12, 12)]
        ImageDraw.Draw(image).polygon([(x + dx, y + dy) for dx, dy in shape], fill=(255, 255, 255),
                                      outline=(0, 0, 0))
    if box is not None:
        image = image.crop(box)
    image = image.resize((640, round(image.height * 640 / image.width)), Image.LANCZOS)
    os.makedirs(os.path.dirname(target), exist_ok=True)
    image.save(target, quality=88)


def start(options, save=None):
    """Loads the save into flight, from the space centre, and rests the pointer: save, or the one of --save.
    Returns the game's window."""
    scene = call("get_state")["scene"]
    if scene == "MAINMENU":
        call("open_game", folder=options.folder)
    elif scene not in ("SPACECENTER", "FLIGHT"):
        call("go_to_scene", scene="SPACECENTER")
    # Right after the game opens, the server may not take the load yet: try again a few seconds later.
    for attempt in range(3):
        try:
            call("load_save", folder=options.folder, save=save or options.save)
            break
        except Exception as e:
            if attempt == 2:
                raise
            log("load_save failed, trying again:", e)
            time.sleep(5)
    screen = Screen()
    # The pointer off the top of the screen: there, it opens the altimeter's drawer.
    screen.park(3)
    return screen


def buttons(options, out):
    run = Run(start(options), out)
    run.find_buttons()
    crop = run.buttons_crop()
    run.shot("0-flight", crop)
    play_buttons(run, crop)
    return run.steps


def eva(options, out):
    run = Run(start(options, options.eva_save), out)
    run.find_buttons()
    crop = run.buttons_crop()
    # The camera close to the kerbal, from its side, the capsule it faces in sight: its lamp lights the capsule.
    call("set_camera", **KERBAL_CAMERA)
    run.shot("0-flight", crop)
    run.shot("0-kerbal", run.kerbal_crop())
    play_buttons(run, crop, kerbal=True)
    return run.steps


def play_buttons(run, crop, kerbal=False):
    """The steps of the buttons protocol, the first screenshot taken. With kerbal, the kerbal and its capsule are
    shot too after the click on the lights button."""
    brakes, lights, gear = run.buttons["brakes"], run.buttons["lights"], run.buttons["gear"]
    for name, point in (("1-pointer-lower-left", brakes.lower_left()), ("2-pointer-middle", brakes.middle())):
        run.screen.move(*point)
        time.sleep(SETTLE)
        run.steps.append({"pointer": name, "x": point[0], "y": point[1], "under": run.screen.topmost(*point)})
        run.shot(name, crop, pointer=point)
    run.click(*brakes.lower_left(), what="lower left of the brakes button")
    run.shot("3-click-brakes-lower-left", crop)
    run.click(*brakes.middle(), what="middle of the brakes button")
    run.shot("4-click-brakes-middle", crop)
    run.click(*brakes.lower_left(), what="lower left of the brakes button")
    run.shot("5-click-brakes-lower-left-again", crop)
    run.click(*lights.lower_left(), what="lower left of the lights button")
    run.shot("6-click-lights-lower-left", crop)
    if kerbal:
        run.shot("6-kerbal", run.kerbal_crop())
    run.click(*gear.lower_left(), what="lower left of the gear button")
    run.shot("7-click-gear-lower-left", crop)


def drawer(options, out):
    run = Run(start(options), out)
    run.find_buttons()
    crop = run.drawer_crop()
    run.shot("0-flight", crop)
    brakes = run.buttons["brakes"]
    top = run.open_drawer()
    run.shot("1-drawer-open", crop, pointer=top)
    # Straight onto the brakes button: the open drawer covers its left, and stays open under the pointer.
    point = brakes.lower_left()
    run.click(*point, what="lower left of the brakes button, the drawer open")
    time.sleep(SETTLE)
    run.shot("2-click-covered-lower-left", crop, pointer=point)
    run.click(*brakes.middle(), what="middle of the brakes button")
    run.shot("3-click-brakes-middle", crop)
    top = run.open_drawer()
    # The Space Center button: down the column over the altimeter's top, where it is the topmost object. Each
    # point lies on the drawer, which stays open.
    rows = run.screen.run_down_column(top[0], lambda x, y: run.screen.topmost(x, y) == SPACE_CENTER, 0,
                                      run.screen.height // 3)
    if rows is None:
        raise RuntimeError("no Space Center button in the open drawer")
    run.click(top[0], (rows[0] + rows[1]) // 2, what="Space Center button of the drawer")
    # The space centre takes a few seconds to load.
    for _ in range(60):
        if call("get_state")["scene"] == "SPACECENTER":
            break
        time.sleep(1)
    time.sleep(3)
    run.shot("4-space-center", None)
    return run.steps


def views(options, out):
    run = Run(start(options), out)
    run.find_buttons()
    crop = run.buttons_crop()
    run.shot("0-flight", crop)
    brakes = run.buttons["brakes"]
    run.screen.park(0)
    call("iva_view", enabled=True)
    run.shot("1-iva-view", None)
    call("iva_view", enabled=False)
    run.screen.park()
    run.click(*brakes.lower_left(), what="lower left of the brakes button")
    run.shot("2-click-after-iva", crop)
    call("map_view", enabled=True)
    run.shot("3-map-view", None)
    call("map_view", enabled=False)
    run.screen.park()
    run.click(*brakes.lower_left(), what="lower left of the brakes button")
    run.shot("4-click-after-map-view", crop)
    return run.steps


PROTOCOLS = {"buttons": buttons, "drawer": drawer, "views": views, "eva": eva}


def main():
    global URL
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--folder", required=True, help="the sandbox game under saves/ the save was copied into")
    parser.add_argument("--save", default="brakes-button", help="the save, without .sfs")
    parser.add_argument("--eva-save", default="brakes-button-eva",
                        help="the save of the kerbal on EVA protocol, without .sfs")
    parser.add_argument("--protocol", choices=list(PROTOCOLS) + ["all"], default="all")
    parser.add_argument("--out", required=True, help="the folder for runs.json and the screenshots")
    parser.add_argument("--port", type=int, default=8770, help="the port of KSP-Util-MCPServer")
    options = parser.parse_args()
    URL = "http://127.0.0.1:%d/mcp/" % options.port

    names = list(PROTOCOLS) if options.protocol == "all" else [options.protocol]
    runs = {}
    for name in names:
        out = os.path.join(options.out, name)
        os.makedirs(out, exist_ok=True)
        log("protocol", name)
        runs[name] = PROTOCOLS[name](options, out)
    with open(os.path.join(options.out, "runs.json"), "w", newline="\n") as f:
        json.dump(runs, f, indent=1)
    log("done")


if __name__ == "__main__":
    main()
