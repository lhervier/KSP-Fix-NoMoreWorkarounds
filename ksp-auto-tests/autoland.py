"""What the scripts that land a plane with MechJeb share, on top of ksptest.py: the autoland, the landing gears read as
they touch, the figures of a landing.

A script imports it from the root of ksp-auto-tests, as it does ksptest.py. The planes come from saves made in stock
KSP, in the air 13 km west of the runway of the space centre, 850 m up; MechJeb's autoland lands them on KSC Runway
09. The saves hold the gains of the pitch of MechJeb's aircraft autopilot. They do not hold the runway, nor, for all
they say, the speeds and "Brake as soon as landed": MechJeb takes those of its settings file over a vessel's.

The autoland has no action and no key: land() presses its button. It writes MechJeb's settings file first
(put_mechjeb), so that its window opens where it clicks, KSC Runway 09 chosen, and set for the plane.

What is read, at every physics step from 100 m of altitude down (sample_members): the plane's altitude, speeds, place
and parts; for each landing gear, whether it touches, how far it is pushed in, its travel, its spring as the game
holds it (kN/m), and the position that spring rests at, as the wheel of the physics engine holds it (1: pushed all
the way in).
"""
import json
import os
import time

import ksptest

GEAR = ("main 1", "main 2", "nose")
# The window of the autoland: where it opens, its runway in MechJeb's list for Kerbin, and its button "Autoland".
SETTINGS = "GameData/MechJeb2/Plugins/PluginData/MechJeb2/mechjeb_settings_global.cfg"
RUNWAY, RUNWAY_INDEX = "KSC Runway 09", 2
WINDOW, BUTTON = "900,90,350,218", (1075, 198)
# The save is left alone this long, SAS holding the plane, as a player finds the button.
FIND_BUTTON_S = 10
# The sampling starts below SAMPLE_FROM (m of altitude; the runway is at 69 m); the approach takes at most APPROACH_S.
SAMPLE_FROM, APPROACH_S = 100, 400
SAMPLES_FILE = "autoland-samples.json"
# The runway: its two ends (latitude, longitude), as MechJeb knows it, and the metres of a degree on Kerbin.
START, END, DEGREE = (-0.0485981, -74.726413), (-0.050185, -74.490867), 10471.98
STEP = 0.02
# How many physics steps the table of the first ones holds, from the touch.
FIRST_STEPS = 5


class Plane:
    """A plane to land: its save, its parts, the persistent ids of its landing gears (the main ones, then the
    nose's), the approach speed and the touchdown speed (m/s) and "Brake as soon as landed", as the autoland is set."""

    def __init__(self, name, save, parts, gears, approach, touchdown, brake):
        self.name, self.save, self.parts, self.gears = name, save, parts, gears
        self.approach, self.touchdown, self.brake = approach, touchdown, brake


# --- Playing -----------------------------------------------------------------------------------------------------

def editable(name, value):
    return "\t%s\n\t{\n\t\t_val = %g\n\t\t_text = %g\n\t}\n" % (name, value, value)


def put_mechjeb(ksp, plane):
    """MechJeb's settings file, written anew: the window of the autoland open at WINDOW, on RUNWAY, and what the
    autoland is set to for the plane. No flight may be on: MechJeb writes this file as it leaves one."""
    path = os.path.join(ksp, SETTINGS)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write("MechJebModuleSpaceplaneGuidance\n{\n\trunwayIndex = %d\n\twindowVector = %s\n\tshowInFlight = True\n"
                "\tenabledFlight = True\n}\n" % (RUNWAY_INDEX, WINDOW))
        f.write("MechJebModuleSpaceplaneAutopilot\n{\n\tbBreakAsSoonAsLanded = %s\n%s%s%s}\n" % (
            plane.brake, editable("glideslope", 2.5), editable("approachSpeed", plane.approach),
            editable("touchdownSpeed", plane.touchdown)))


def vessel(*members):
    values = ksptest.call("get_member", type="FlightGlobals", members=["ActiveVessel." + m for m in members])["values"]
    return [values.get("ActiveVessel." + m) for m in members]


def reads_of(plane):
    reads = [dict(type="FlightGlobals", member="ActiveVessel." + member, label=label) for label, member in (
        ("alt", "altitude"), ("vertical", "verticalSpeed"), ("speed", "horizontalSrfSpeed"), ("parts", "parts.Count"),
        ("lat", "latitude"), ("lon", "longitude"))]
    for n, gear in enumerate(plane.gears):
        reads += [dict(type="ModuleWheelBase", match="part.persistentId=%d" % gear, member="Wheel." + member,
                       label="%s%d" % (label, n)) for label, member in (
            ("touch", "currentState.grounded"), ("depth", "currentState.contactDepth"),
            ("travel", "wheelCollider.suspensionDistance"), ("spring", "wheelCollider.springRate"),
            ("rests", "wheelCollider.m_wheelCollider.suspensionSpring.targetPosition"))]
    return reads


def land(ksp, folder, plane, seconds):
    """Lands a plane: its save loaded, the autoland's button pressed, SAS off; the plane sampled for seconds, from
    SAMPLE_FROM, the table to the raw log under its name."""
    if ksptest.call("get_state")["scene"] != "SPACECENTER":
        ksptest.call("go_to_scene", scene="SPACECENTER")
        ksptest.wait(2)
    put_mechjeb(ksp, plane)
    ksptest.read("load_save", folder=folder, save=plane.save)
    ksptest.hide_diag_windows()
    ksptest.wait(FIND_BUTTON_S)
    ksptest.read("get_state")
    x, y = BUTTON
    ksptest.call("mouse_click", x=x, y=y)
    ksptest.wait(0.5)
    ksptest.read("set_flight", sas=False)
    ksptest.read("get_member", type="MuMech.MechJebModuleSpaceplaneAutopilot",
                 members=["runways.%d.name" % RUNWAY_INDEX])
    began = time.time()
    while time.time() - began < APPROACH_S:
        altitude, parts = vessel("altitude", "parts.Count")
        if altitude is None or altitude < SAMPLE_FROM or parts < plane.parts:
            break
        time.sleep(0.2)
    path = os.path.join(ksp, SAMPLES_FILE)
    ksptest.call("sample_members", reads=reads_of(plane), every="physics", interval=1, seconds=seconds, frames=5000,
                 path=path)
    with open(path, encoding="utf-8") as f:
        table = json.load(f)
    os.remove(path)
    ksptest.entry("samples", {"label": plane.name, "columns": table["columns"], "rows": table["rows"]})


# --- Extracting --------------------------------------------------------------------------------------------------

def number(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def along(row):
    """Where a sample stands on the runway: metres past its start, metres off its centre line (north positive)."""
    ahead = row["lon"] - START[1]
    centre = START[0] + ahead * (END[0] - START[0]) / (END[1] - START[1])
    return ahead * DEGREE, (row["lat"] - centre) * DEGREE


def seconds(data):
    """How long a table of samples lasts."""
    at, rows = data["columns"].index("time"), data["rows"]
    return rows[-1][at] - rows[0][at] if rows else 0


def summary(plane, data):
    """One landing: the speeds, the place and the gears at the touch (the first sample where a gear touches), how far
    each gear is pushed in at most and at rest (% of its travel), the time without a gear on the ground after the touch,
    the roll and the place of the stop, the parts at the end. None when the plane never touches."""
    at = {name: n for n, name in enumerate(data["columns"])}
    rows = [{name: raw[n] for name, n in at.items()} for raw in data["rows"]]
    gears = range(len(plane.gears))
    touching = [any(r["touch%d" % g] is True for g in gears) for r in rows]
    if not any(touching):
        return None
    first = touching.index(True)
    before, touch, last = rows[max(first - 1, 0)], rows[first], rows[-1]
    stop = next((n for n in range(first, len(rows)) if number(rows[n]["speed"]) and rows[n]["speed"] < 0.3), None)

    def pushed(row, g):
        depth, travel = row["depth%d" % g], row["travel%d" % g]
        return 100 * depth / travel if number(depth) and number(travel) and travel > 0 else 0
    return dict(sink=-before["vertical"], speed=before["speed"], place=along(touch),
                most=[max(pushed(r, g) for r in rows[first:]) for g in gears], rest=[pushed(last, g) for g in gears],
                spring=[before["spring%d" % g] for g in gears], rests=[before["rests%d" % g] for g in gears],
                slowed=[-r["vertical"] for r in rows[first:first + FIRST_STEPS]],
                air=STEP * sum(not t for t in touching[first:]),
                seconds=None if stop is None else rows[stop]["time"] - touch["time"],
                roll=None if stop is None else along(rows[stop])[0] - along(touch)[0],
                stop=None if stop is None else along(rows[stop]), parts=last["parts"])


def springs_table(found):
    """The table of the springs one step before the touch; found: [(plane, its summary)]."""
    return ksptest.table(["plane", "gear", "spring", "rests at"],
                         [[plane.name, GEAR[g], "%.0f kN/m" % s["spring"][g], "%.2f" % s["rests"][g]]
                          for plane, s in found for g in range(len(plane.gears))])


def sinking_table(found):
    """The table of the vertical speed at the first physics steps from the touch; found: [(plane, its summary)]."""
    return ksptest.table(["plane", "before"] + ["step %d" % (n + 1) for n in range(FIRST_STEPS)],
                         [[plane.name, "%.2f" % s["sink"]] + ["%.2f" % v for v in s["slowed"]] for plane, s in found])
