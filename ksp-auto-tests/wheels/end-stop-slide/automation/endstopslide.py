"""What the scripts of the pages of End-Stop Slide share, on top of ksptest.py: the installs, the game and its saves,
the scenes, the gestures of the pages, the vessel and its wheels sampled at every other physics step, the tables and
the claims.

Two installs, one game: stock (without this mod) and fix (with it, as installed). Both play the sandbox game
end-stop-slide. This mod is checked whole: no install turns one of its fixes off. End-Stop Slide writes nothing to
KSP.log once it is installed: its settings are left as they are.

Three saves, made on stock, and made again with this mod by _setup/: a rover of 2.4 t on four TR-2L wheels at rest on
flat ground near the space centre (rover), the same braked on a slope of about 20 degrees west of it (rover-slope),
both on the springs the game gives them, and a lander of 1.5 t on four LT-1 legs hanging from three launch clamps on
the runway, its springs at their softest (lander).

Five pages:

    softened        checked: the rover at rest on flat ground, its springs softened step by step until its wheels
                    rest on their end-stops
    rover           checked: the rover on its softest springs, resting on its end-stops, driven 800 m at 24 m/s on
                    flat ground; then the rover of the slope, its springs softened onto its end-stops, brakes on
    lander          checked: the lander on its softest springs let go from its clamps: it falls 4.6 m onto its legs,
                    and rests on their end-stops
    warp            non-regression: the rover of the slope on its end-stops, its time warped on rails for a minute
    straight-line   non-regression: the rover on the springs the game or this mod gives it, set off from standstill,
                    throttle held at 30 %, its steering let go

The springs are softened as a player does it. Without this mod, in each wheel's window: Spring/Damper set by hand,
then Spring Strength lowered (on one wheel of each symmetry pair, the game sets its pair). With this mod, which hides
those sliders, in the Suspensions window of this mod: a mass typed, then Auto (suspension_tuning_auto).

What the scripts read: the vessel at every other physics step (sample_members): its velocity over the ground, its
axes, its mass and gravity, its parts, and of each wheel or leg whether it touches the ground, how deep its suspension
is (1 on its end-stop) and the load its tyre reads; KSP.log, for this mod, the wheels the game damages and the parts
that explode.

A script of a page, in a folder of automation/, imports it from there:

    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
    import endstopslide
    from endstopslide import ksptest
"""
import json
import math
import os
import statistics
import sys
import threading

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
import ksptest  # noqa: E402
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "construction"))
import construction  # noqa: E402
from construction import read_markdown, first  # noqa: E402,F401
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "damper-bounce", "automation"))
import damperbounce  # noqa: E402

AUTOMATION = os.path.dirname(os.path.abspath(__file__))
GROUP_FOLDER = os.path.dirname(AUTOMATION)
INSTALLS = {"stock": "mods-stock.txt", "fix": "mods-fix.txt"}
WITH_THIS_MOD = {"fix"}
GAME = "end-stop-slide"

# The pages, and their scenes: one save each.
SOFTENED, ROVER_PAGE, LANDER_PAGE, WARP, STRAIGHT = "softened", "rover", "lander", "warp", "straight-line"
ROVER, SLOPE, LANDER = "rover", "rover-slope", "lander"
# Each scene's save made on stock (the starting point), and the save _setup/setup.py makes from it with this mod,
# which both installs load.
START = {scene: "end-stop-slide-" + scene for scene in (ROVER, SLOPE, LANDER)}
SAVE_AGAIN = {scene: START[scene] + "-save-again" for scene in START}
SCENE_OF = {save: scene for scene, save in SAVE_AGAIN.items()}
FOLDERS = {ROVER: os.path.join(GROUP_FOLDER, "checking", ROVER_PAGE),
           SLOPE: os.path.join(GROUP_FOLDER, "checking", ROVER_PAGE),
           LANDER: os.path.join(GROUP_FOLDER, "checking", LANDER_PAGE)}
STEPS = [ROVER, SLOPE, LANDER]

PROVIDED = {GAME: [os.path.join(FOLDERS[scene], START[scene] + ".sfs.zip") for scene in STEPS]}
BOTH = ("stock", "fix")
SAVES = {SOFTENED: {i: [SAVE_AGAIN[ROVER]] for i in BOTH},
         ROVER_PAGE: {i: [SAVE_AGAIN[ROVER], SAVE_AGAIN[SLOPE]] for i in BOTH},
         LANDER_PAGE: {i: [SAVE_AGAIN[LANDER]] for i in BOTH},
         WARP: {i: [SAVE_AGAIN[SLOPE]] for i in BOTH},
         STRAIGHT: {i: [SAVE_AGAIN[ROVER]] for i in BOTH}}

GROUP = ksptest.Group(AUTOMATION, INSTALLS, PROVIDED, SAVES, name=GAME)

# The craft of each save, as the game names them, and their parts; the lander hangs from its clamps, which are parts
# of it until they let it go.
ROVER_NAME, LANDER_NAME = "SuspensionBounce Rover", "SuspensionBounceLegKerbinSuspended"
LANDED = {ROVER: [(ROVER_NAME, "19")], SLOPE: [(ROVER_NAME, "19")], LANDER: [(LANDER_NAME, "15")]}
# The wheels of the rover and the legs of the lander, by persistent id (the same in the saves made again); the first
# wheel of each symmetry pair of the rover, whose window sets its pair.
WHEELS = {ROVER: [516363774, 3764963527, 4029216261, 959413993],
          LANDER: [113869900, 2181029305, 1186557063, 1705140052]}
WHEELS[SLOPE] = WHEELS[ROVER]
PAIR_LEADERS = [516363774, 4029216261]

# The springs, as a player softens them. Without this mod: Spring Strength, after Spring/Damper set by hand (the
# lander's legs are saved that way, at 0.05). With this mod: the mass typed in its Suspensions window, in t, its
# compression in %, and whether the weight is shared by the centre of mass.
SOFTEST_STOCK = {ROVER: 0.05, SLOPE: 0.3}
SOFTEST_FIX = {ROVER: dict(mass=0.01, compressionPct=99, byCentre=False),
               SLOPE: dict(mass=0.01, compressionPct=33, byCentre=True),
               LANDER: dict(mass=0.01, compressionPct=99, byCentre=True)}
# The steps of softened: None is the springs as loaded.
STEPS_STOCK = [None, 0.8, 0.6, 0.4, 0.3, 0.2, 0.1, 0.05]
STEPS_FIX = [None] + [dict(mass=m, compressionPct=33, byCentre=False) for m in (1.2, 0.8, 0.6, 0.55, 0.3, 0.01)] \
    + [dict(mass=0.01, compressionPct=99, byCentre=False)]
# How long each step of softened is held, and the end of it its row is read over.
STEP_SECONDS, STEP_READ = 6, 2

# The drive on flat ground; the share of the weight and the slip are read above this speed.
DRIVE = dict(heading=201, speed=24, distance=800)
DRIVE_SAMPLED_S = 60
MOVING_MIN = 20
# How long the vessel is sampled: the slope, the warp, the straight line from the throttle held; the lander from just
# before its clamps let it go, its fall read over the first FALL_S seconds after it touches.
SECONDS = {SLOPE: 30, WARP: 30, STRAIGHT: 30, LANDER: 14}
FALL_S = 3
WARP_S = 60
THROTTLE = 0.3
# The end of a run over which the vessel's speed is read: the last seconds sampled.
LAST_SECONDS = 10
# The top speed of a vessel left to rest is read from this many seconds on: a rover whose springs were just softened
# sinks onto its end-stops within the first second, at up to 0.34 m/s on the slope (2026-12-19).
SETTLE_S = 2
# One sample every other physics step: 25 a second.
INTERVAL = 2
# A suspension at this compression or deeper rests on its end-stop.
BOTTOMED = 0.99

SAMPLES_FILE = "end-stop-slide-samples.json"

# What KSP.log says: this mod once at startup; the game, each wheel it damages and each part that explodes, and each
# load of a save.
LOG = [("End-Stop Slide on", r"\[NMW/EndStopSlide\] enabled True"),
       ("End-Stop Slide installed", r"\[NMW/EndStopSlide\] EndStopSlide installed"),
       ("wheel damaged", r"and damaged wheel\."),
       ("exploded", r"Exploded!!"),
       ("initializing flight mode", r"initializing flight mode")]


# --- Setting up --------------------------------------------------------------------------------------------------

def setup_page(description, page):
    """The setup of a page: GROUP.setup_page."""
    GROUP.setup_page(description, page)


# --- Playing -----------------------------------------------------------------------------------------------------

VESSEL = [("vx", "srf_velocity.x"), ("vy", "srf_velocity.y"), ("vz", "srf_velocity.z"),
          ("fx", "ReferenceTransform.up.x"), ("fy", "ReferenceTransform.up.y"), ("fz", "ReferenceTransform.up.z"),
          ("ux", "upAxis.x"), ("uy", "upAxis.y"), ("uz", "upAxis.z"),
          ("nx", "north.x"), ("ny", "north.y"), ("nz", "north.z"),
          ("vertical", "verticalSpeed"), ("speed", "horizontalSrfSpeed"), ("mass", "totalMass"),
          ("g", "graviticAcceleration.magnitude"), ("landed", "Landed"), ("parts", "parts.Count")]
WHEEL = [("grounded", "Wheel.currentState.grounded"), ("load", "Wheel.currentState.hit.force"),
         ("depth", "Wheel.currentState.contactDepth"), ("centre", "Wheel.wheelCollider.center.y"),
         ("travel", "Wheel.wheelCollider.lastRuntimeSuspensionTravel")]


def reads(scene):
    """The members sample_members reads: the active vessel's, then each wheel's (w0_load...)."""
    found = [dict(type="FlightGlobals", member="ActiveVessel." + member, label=name) for name, member in VESSEL]
    for n, part in enumerate(WHEELS[scene]):
        found += [dict(type="ModuleWheelBase", member=member, match="part.persistentId=%d" % part,
                       label="w%d_%s" % (n, name)) for name, member in WHEEL]
    return found


def start_sampling(ksp, scene, seconds):
    """Starts sampling the vessel and its wheels every other physics step for seconds, in a thread; returns a
    function that waits for it and returns the table."""
    path = os.path.join(ksp, SAMPLES_FILE)
    done = {}

    def work():
        try:
            ksptest.call("sample_members", reads=reads(scene), every="physics", interval=INTERVAL, seconds=seconds,
                         frames=5000, path=path)
        except Exception as e:  # noqa: BLE001 -- raised again in the main thread
            done["error"] = e

    thread = threading.Thread(target=work)
    thread.start()

    def join():
        thread.join()
        if "error" in done:
            raise done["error"]
        with open(path, encoding="utf-8") as f:
            table = json.load(f)
        os.remove(path)
        return table
    return join


def sample(ksp, label, scene, seconds):
    """Samples the vessel and its wheels for seconds; the table goes to the raw log under label."""
    table = start_sampling(ksp, scene, seconds)()
    ksptest.entry("samples", {"label": label, "columns": table["columns"], "rows": table["rows"]})
    return table


def keep(label, table):
    """Writes a table sampled to the raw log under label."""
    ksptest.entry("samples", {"label": label, "columns": table["columns"], "rows": table["rows"]})


def load(folder, save, rest=True):
    """Loads save, the windows of the Diags hidden; with rest, waits until every craft lies still."""
    ksptest.read("load_save", folder=folder, save=save)
    ksptest.hide_diag_windows()
    if rest:
        ksptest.wait_for_rest(speed=0.005, least=10, most=120)


def set_stock_spring(part, value):
    """Spring Strength of a wheel's window, after Spring/Damper set by hand: the window opened, its button pressed
    when it still reads the springs left to the game, the slider set, the window closed. The game sets the
    wheel's symmetry pair alike."""
    auto = ksptest.call("get_member", type="ModuleWheelSuspension", match="part.persistentId=%d" % part,
                        member="autoSpringDamper").get("value")
    ksptest.call("part_menu", action="open", part=part)
    if auto in (True, "True"):
        until_shown("press_part_button", part=part, button="EvtAutoSpringDamperToggle")
    until_shown("set_part_menu_value", part=part, field="springTweakable", value=value)
    ksptest.call("part_menu", action="close")


def until_shown(tool, tries=20, **args):
    """Calls a tool of a part's window, again once a second while the window does not take it yet: as a save loads,
    the game eases the vessel's physics in, ignores the sliders and shows the window without its buttons
    (2026-12-19)."""
    for attempt in range(tries):
        try:
            return ksptest.call(tool, **args)
        except RuntimeError as e:
            if not ("input locked" in str(e) or "shows no" in str(e)) or attempt == tries - 1:
                raise
            ksptest.wait(1)


def soften(install, setting, scene):
    """Sets the springs as a player does: without this mod, Spring Strength of each symmetry pair (setting a number);
    with it, its Suspensions window (setting the arguments of suspension_tuning_auto). The answer goes to the raw
    log."""
    if setting is None:
        return
    if install in WITH_THIS_MOD:
        ksptest.read("suspension_tuning_auto", body="Kerbin", **setting)
    else:
        for part in PAIR_LEADERS if scene in (ROVER, SLOPE) else WHEELS[scene][:1]:
            set_stock_spring(part, setting)
        ksptest.entry("stock springs", {"springTweakable": setting, "parts": PAIR_LEADERS})


def play_softened(ksp, folder, save, scene, install):
    """The rover loaded, at rest, then its springs softened step by step, each held STEP_SECONDS and sampled."""
    load(folder, save)
    steps = STEPS_FIX if install in WITH_THIS_MOD else STEPS_STOCK
    for n, setting in enumerate(steps):
        soften(install, setting, scene)
        sample(ksp, "step %d" % n, scene, STEP_SECONDS)
    ksptest.read("list_vessels", loaded=True)


def play_rover(ksp, folder, save, scene, install):
    """On flat ground: the rover at rest, its springs softened to the softest, then driven while sampled. On the
    slope: the rover loaded, its springs softened onto its end-stops, sampled from there."""
    load(folder, save, rest=scene == ROVER)
    if scene == ROVER:
        soften(install, SOFTEST_FIX[scene] if install in WITH_THIS_MOD else SOFTEST_STOCK[scene], scene)
        ksptest.wait(STEP_SECONDS)
        join = start_sampling(ksp, scene, DRIVE_SAMPLED_S)
        try:
            ksptest.read("drive", **DRIVE)
        finally:
            keep(scene, join())
    else:
        soften(install, SOFTEST_FIX[scene] if install in WITH_THIS_MOD else SOFTEST_STOCK[scene], scene)
        sample(ksp, scene, scene, SECONDS[SLOPE])
    ksptest.read("list_vessels", loaded=True)


def play_lander(ksp, folder, save, scene, install):
    """The lander loaded, hanging from its clamps; with this mod its springs softened in its window (they are saved
    soft without it); then let go, as the space bar does, sampled from just before."""
    load(folder, save, rest=False)
    ksptest.wait(3)
    if install in WITH_THIS_MOD:
        soften(install, SOFTEST_FIX[scene], scene)
    ksptest.wait(2)
    join = start_sampling(ksp, scene, SECONDS[LANDER])
    try:
        ksptest.wait(0.5)
        ksptest.read("stage")
    finally:
        keep(scene, join())
    ksptest.read("list_vessels", loaded=True)


def play_warp(ksp, folder, save, scene, install):
    """The rover of the slope, its springs softened onto its end-stops, then its time warped on rails for a minute, as
    Warp To does; sampled once back to normal time."""
    load(folder, save, rest=False)
    soften(install, SOFTEST_FIX[scene] if install in WITH_THIS_MOD else SOFTEST_STOCK[scene], scene)
    ksptest.wait(3)
    ksptest.read("warp_to", seconds=WARP_S)
    sample(ksp, "after the warp", scene, SECONDS[WARP])
    ksptest.read("list_vessels", loaded=True)


def play_straight(ksp, folder, save, scene, install):
    """The rover at rest on the springs it loads with, then brakes released and the throttle held at 30 %, its
    steering let go; sampled from there."""
    load(folder, save)
    ksptest.read("set_controls", brakes=False, wheel_throttle=THROTTLE)
    try:
        sample(ksp, scene, scene, SECONDS[STRAIGHT])
    finally:
        ksptest.call("set_controls", wheel_throttle=None, brakes=True)
    ksptest.read("list_vessels", loaded=True)


PLAY = {SOFTENED: play_softened, ROVER_PAGE: play_rover, LANDER_PAGE: play_lander, WARP: play_warp,
        STRAIGHT: play_straight}


def run_main(description, page):
    """The main of a page's run.py: each save of the page for the install, in turn."""
    options = GROUP.run_arguments(description, page).parse_args()
    ksp = ksptest.begin(options)
    folder = GROUP.folder(options)
    ksptest.open_game(folder)
    for save in GROUP.saves[page][options.install]:
        scene = SCENE_OF[save]
        ksptest.section(scene)
        PLAY[page](ksp, folder, save, scene, options.install)
    ksptest.finish(options)


# --- Extracting --------------------------------------------------------------------------------------------------

def speed(value):
    """A speed in m/s, or in mm/s below 0.1 m/s."""
    if value is None:
        return "none"
    return "%.2f m/s" % value if abs(value) >= 0.1 else "%.2f mm/s" % (value * 1000)


def percent(value):
    return "none" if value is None else "%.1f %%" % (value * 100)


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def unit(a):
    n = math.sqrt(dot(a, a))
    return [x / n for x in a] if n > 0 else [0.0, 0.0, 0.0]


def flat(a, up):
    """a less its part along up."""
    d = dot(a, up)
    return [x - d * u for x, u in zip(a, up)]


def cross(a, b):
    return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]


def rows_of(data, scene):
    """The samples of a table as dicts: time, the vessel's numbers, and per wheel its compression (contact depth less
    the collider's centre, over the travel: 1 on its end-stop, the LT-1's offset counted), load, grounded; then
    worked out: the heading of the vessel's nose (degrees), the speed over the ground along and across it, and the
    share of the weight the tyres read."""
    columns, found = data["columns"], []
    at = {name: n for n, name in enumerate(columns)}
    count = len(WHEELS[scene])
    for raw in data["rows"]:
        def v(name):
            value = raw[at[name]] if name in at else None
            return value if isinstance(value, (int, float, bool)) else None
        r = {"time": v("time")}
        if r["time"] is None:
            continue
        for name, _ in VESSEL:
            r[name] = v(name)
        wheels = []
        for n in range(count):
            w = {name: v("w%d_%s" % (n, name)) for name, _ in WHEEL}
            travel = w["travel"]
            w["compression"] = ((w["depth"] - (w["centre"] or 0)) / travel
                                if w["grounded"] and travel and w["depth"] is not None else 0.0)
            wheels.append(w)
        r["wheels"] = wheels
        vectors = [[r[k + c] for c in "xyz"] for k in ("v", "f", "u", "n")]
        if all(x is not None for vec in vectors for x in vec):
            velocity, nose, up, north = vectors
            up = unit(up)
            north = unit(flat(north, up))
            east = cross(up, north)
            nose = unit(flat(nose, up))
            r["heading"] = math.degrees(math.atan2(dot(nose, east), dot(nose, north))) % 360
            ground = flat(velocity, up)
            r["along"] = dot(ground, nose)
            r["across"] = abs(dot(ground, cross(up, nose)))
        weight = (r["mass"] or 0) * (r["g"] or 0)
        loads = [w["load"] or 0 for w in wheels if w["grounded"]]
        r["share"] = sum(loads) / weight if weight > 0 else None
        r["bottomed"] = sum(1 for w in wheels if w["grounded"] and w["compression"] >= BOTTOMED)
        r["grounded"] = sum(1 for w in wheels if w["grounded"])
        found.append(r)
    return found


def quantile(values, q):
    values = sorted(values)
    if not values:
        return None
    k = (len(values) - 1) * q
    lo, hi = math.floor(k), math.ceil(k)
    return values[lo] + (values[hi] - values[lo]) * (k - lo)


def turned(rows):
    """How far the heading turned over rows, in degrees, its steps unwrapped; and the fastest turn, in degrees a
    second."""
    total, fastest, last = 0.0, 0.0, None
    for r in rows:
        if r.get("heading") is None:
            continue
        if last is not None:
            step = (r["heading"] - last["heading"] + 180) % 360 - 180
            total += step
            dt = r["time"] - last["time"]
            if dt > 0:
                fastest = max(fastest, abs(step) / dt)
        last = r
    return total, fastest


def tail(rows, seconds):
    """The rows of the last seconds."""
    if not rows:
        return []
    end = rows[-1]["time"] - seconds
    return [r for r in rows if r["time"] >= end]


def top(rows, key):
    values = [abs(r[key]) for r in rows if r.get(key) is not None]
    return max(values) if values else None


def median(rows, key):
    values = [r[key] for r in rows if r.get(key) is not None]
    return statistics.median(values) if values else None


def samples(sections):
    """The tables of samples of a run, in order: [(scene, label, data)]."""
    return [(title, e["data"]["label"], e["data"]) for title, es in sections for e in es if e["source"] == "samples"]


def springs(sections):
    """The spring of each step of softened, as the run set it: [(scene, text)]; the stock steps say the slider, those
    of this mod the spring its window predicted."""
    found = []
    for title, es in sections:
        for e in es:
            if e["source"] == "suspension_tuning_auto":
                s = (e["data"].get("suspensions") or [{}])[0]
                found.append("%s t, %s %%: %.1f kN/m" % (e["args"].get("mass"), e["args"].get("compressionPct"),
                                                         s.get("spring", float("nan"))))
            elif e["source"] == "stock springs":
                found.append("Spring Strength %s" % e["data"]["springTweakable"])
    return found


def print_softened(tables):
    """One row per step: the springs set, the deepest compression, the load of the lightest-loaded wheel, the share of
    the weight the tyres read, the top speed; over the last STEP_READ seconds of the step."""
    rows = []
    for n, (scene, label, data, setting) in enumerate(tables):
        kept = tail(rows_of(data, scene), STEP_READ)
        deepest = max((w["compression"] for r in kept for w in r["wheels"]), default=None)
        loads = [statistics.median([r["wheels"][i]["load"] or 0 for r in kept]) for i in range(len(WHEELS[scene]))] \
            if kept else []
        rows.append([label, setting or "as loaded", "none" if deepest is None else "%.3f" % deepest,
                     "%.2f to %.2f kN" % (min(loads), max(loads)) if loads else "none",
                     percent(median(kept, "share")), speed(top(kept, "speed"))])
    print(ksptest.table(["step", "springs", "deepest compression", "load of a wheel", "share of the weight",
                         "top speed"], rows))


def summary_drive(rows):
    """The drive, above MOVING_MIN m/s: share of the weight (5th percentile, median, 95th), speed across the heading
    and angle between the speed and the heading (95th percentile), top speed."""
    moving = [r for r in rows if (r.get("speed") or 0) > MOVING_MIN and r.get("across") is not None]
    shares = [r["share"] for r in moving if r["share"] is not None]
    angles = [math.degrees(math.atan2(r["across"], abs(r["along"]))) for r in moving]
    return dict(steps=len(moving), share=(quantile(shares, 0.05), quantile(shares, 0.5), quantile(shares, 0.95)),
                across=quantile([r["across"] for r in moving], 0.95), angle=quantile(angles, 0.95),
                top=top(rows, "speed"), bottomed=(sum(1 for r in moving if r["bottomed"] == len(r["wheels"]))
                                                  / len(moving)) if moving else None)


def summary_still(rows):
    """A vessel left to rest: share of the weight (median), wheels on their end-stops (share of the steps with all
    of them), top speed from SETTLE_S seconds on, how far it turned, top speed over the last seconds, parts at the start and the end."""
    total, _ = turned(rows)
    parts = [r["parts"] for r in rows if r.get("parts") is not None]
    settled = [r for r in rows if r["time"] - rows[0]["time"] >= SETTLE_S] if rows else []
    return dict(share=median(rows, "share"), top=top(settled, "speed"), turned=total,
                tail=top(tail(rows, LAST_SECONDS), "speed"),
                bottomed=(sum(1 for r in rows if r["bottomed"] == len(r["wheels"])) / len(rows)) if rows else None,
                parts=(parts[0], parts[-1]) if parts else None)


def summary_lander(rows):
    """The lander let go: the speed it touched at (its vertical speed at the first step a leg touches), the fastest it
    went back up, the share of the steps with a leg on its end-stop and with no leg on the ground over the first FALL_S
    seconds from the touch; then at rest, over the steps after: share of the weight, how far it turned, top speed over
    the last seconds, parts."""
    touch = next((n for n, r in enumerate(rows) if r["grounded"] > 0), None)
    if touch is None:
        return None
    t0 = rows[touch]["time"]
    fall = [r for r in rows[touch:] if r["time"] - t0 <= FALL_S]
    rest = [r for r in rows[touch:] if r["time"] - t0 > FALL_S]
    total, _ = turned(rest)
    parts = [r["parts"] for r in rows if r.get("parts") is not None]
    return dict(touch=rows[touch]["vertical"], up=max((r["vertical"] or 0) for r in fall),
                bottomed=sum(1 for r in fall if r["bottomed"] > 0) / len(fall),
                off=sum(1 for r in fall if r["grounded"] == 0) / len(fall),
                share=median(rest, "share"), turned=total, tail=top(tail(rest, LAST_SECONDS), "speed"),
                parts=(parts[0], parts[-1]) if parts else None)


def summary_straight(rows):
    """Set off from standstill: how far it turned, its fastest turn, the share of the steps with a wheel off the
    ground, its speed at the end."""
    total, fastest = turned(rows)
    return dict(turned=total, fastest=fastest,
                off=sum(1 for r in rows if r["grounded"] < len(r["wheels"])) / len(rows) if rows else None,
                end=rows[-1]["speed"] if rows else None)


def parts_text(parts):
    return "none" if parts is None else "%d of %d" % (parts[1], parts[0])


def extract(raw, log, page):
    """The Markdown of a run of page: the tables the page shows, then a section the page does not show, for the
    validation (validate.py reads every table)."""
    sections = ksptest.parse_log(raw)
    found = samples(sections)
    if page == SOFTENED:
        set_to = springs(sections)
        print("## Softened step by step")
        print()
        print_softened([(scene, label, data, set_to[n - 1] if 0 < n <= len(set_to) else None)
                        for n, (scene, label, data) in enumerate(found)])
        print()
    elif page == ROVER_PAGE:
        for scene, label, data in found:
            rows = rows_of(data, scene)
            if scene == ROVER:
                s = summary_drive(rows)
                print("## Driven on flat ground")
                print()
                print(ksptest.table(
                    ["share of the weight (5th, median, 95th)", "speed across the heading (95th)",
                     "angle to the heading (95th)", "all wheels on their end-stops", "top speed", "steps above %d m/s"
                     % MOVING_MIN],
                    [[", ".join(percent(x) for x in s["share"]), speed(s["across"]),
                      "none" if s["angle"] is None else "%.2f°" % s["angle"], percent(s["bottomed"]),
                      speed(s["top"]), s["steps"]]]))
            else:
                print_still("## Braked on the slope", summary_still(rows))
            print()
    elif page == WARP:
        for scene, label, data in found:
            print_still("## After the warp", summary_still(rows_of(data, scene)))
            print()
    elif page == LANDER_PAGE:
        for scene, label, data in found:
            s = summary_lander(rows_of(data, scene))
            print("## Let go from its clamps")
            print()
            if s is None:
                print(ksptest.table(["speed at the touch"], [["none"]]))
            else:
                print(ksptest.table(
                    ["speed at the touch", "fastest back up", "a leg on its end-stop, first %d s" % FALL_S,
                     "no leg on the ground, first %d s" % FALL_S, "share of the weight, at rest", "turned, at rest",
                     "top speed, last %d s" % LAST_SECONDS, "parts"],
                    [[speed(s["touch"]), speed(s["up"]), percent(s["bottomed"]), percent(s["off"]),
                      percent(s["share"]), "%.2f°" % s["turned"], speed(s["tail"]), parts_text(s["parts"])]]))
            print()
    elif page == STRAIGHT:
        for scene, label, data in found:
            s = summary_straight(rows_of(data, scene))
            print("## Set off in a straight line")
            print()
            print(ksptest.table(["turned in %d s" % SECONDS[STRAIGHT], "fastest turn", "a wheel off the ground",
                                 "speed at the end"],
                                [["%.2f°" % s["turned"], "%.3f°/s" % s["fastest"], percent(s["off"]),
                                  speed(s["end"])]]))
            print()
    print("## Non-regression only")
    print()
    print("### KSP.log")
    print()
    print(ksptest.table(["line", "count"], [[name, len(ksptest.log_lines(log, pattern))] for name, pattern in LOG]))
    print()
    print("### Samples")
    print()
    print(ksptest.table(["scene", "label", "samples", "seconds"], [
        [scene, label, len(data["rows"]), "%.1f" % (rows[-1]["time"] - rows[0]["time"] if rows else 0)]
        for scene, label, data, rows in ((s, lb, d, rows_of(d, s)) for s, lb, d in found)]))


def print_still(title, s):
    print(title)
    print()
    print(ksptest.table(["share of the weight", "all wheels on their end-stops", "top speed from %d s" % SETTLE_S,
                         "turned",
                         "top speed, last %d s" % LAST_SECONDS, "parts"],
                        [[percent(s["share"]), percent(s["bottomed"]), speed(s["top"]), "%.2f°" % s["turned"],
                          speed(s["tail"]), parts_text(s["parts"])]]))


def extract_main(page):
    """The main of a page's extract.py: argv is <raw log> <KSP.log>."""
    extract(sys.argv[1], sys.argv[2], page)


# --- Validating --------------------------------------------------------------------------------------------------

def metres(cell):
    """A speed of a cell, in m/s."""
    number = first(cell or "")
    return None if number is None else number / 1000 if "mm/s" in cell else number


def share(cell):
    """A share of a cell, from 0 to 1."""
    number = first(cell or "")
    return None if number is None else number / 100


def check_common(checks, tables, install, loads, samples_wanted):
    """The claims of every page that do not depend on what this mod promises: this mod on with it, off without it;
    every save loaded; each table sampled for as long as asked (samples_wanted: [seconds])."""
    fixed = install in WITH_THIS_MOD
    log = {row["line"]: row["count"] for row in tables.get("KSP.log", [[]])[0]}
    wanted = "1" if fixed else "0"
    checks.check("KSP.log: End-Stop Slide on %s time(s)" % wanted, log.get("End-Stop Slide on") == wanted,
                 fix=fixed, detail=log.get("End-Stop Slide on", "not read"))
    checks.check("KSP.log: %d load(s) of a save" % loads, log.get("initializing flight mode") == str(loads),
                 detail=log.get("initializing flight mode", "not read"))
    sampled = tables.get("Samples", [[]])[0]
    short = [r["label"] for r, seconds in zip(sampled, samples_wanted)
             if (ksptest.number(r["seconds"]) or 0) < seconds * 0.8]
    checks.check("%d table(s) sampled for as long as asked" % len(samples_wanted),
                 len(sampled) == len(samples_wanted) and not short,
                 detail="; ".join("%s: %s samples over %s s" % (r["label"], r["samples"], r["seconds"])
                                  for r in sampled))
    checks.check("KSP.log: nothing exploded", log.get("exploded") == "0", detail=log.get("exploded", "not read"))
    return log


def row(tables, title):
    """The first row of a table, or None."""
    rows = tables.get(title, [[]])[0]
    return rows[0] if rows else None


# --- The save made again with this mod (_setup/, construction.py) -------------------------------------------------

SAVED_CLAIM = "the save holds the craft of the save it started from"
TUNING = damperbounce.TUNING
strip_tuning = damperbounce.strip_tuning
terrain_module = damperbounce.terrain_module
read_scene = damperbounce.read_scene
extract_scene = damperbounce.extract_scene
in_save = damperbounce.in_save
read_files = damperbounce.read_files
extract_files = damperbounce.extract_files
check_files = damperbounce.check_files


def check_scene(checks, tables, page):
    """Every craft of the save loaded."""
    loaded = sorted(r["vessel"] for r in tables.get("Saved again with this mod", [[]])[0])
    checks.check("every craft of the save loaded", loaded == sorted(name for name, _ in LANDED[page]),
                 detail=", ".join(loaded))


def saved_wanted(page):
    """The landed craft of the save."""
    return LANDED[page]
