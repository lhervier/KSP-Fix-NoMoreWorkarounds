"""What the Features pages of automatic share: "in the hangar", "worked out again", "who carries whom", "automatic and
manual", "a leg put back in EVA construction", "a tall lander with its tanks full", "a broken wheel" and "legs off the ground"
(the folders editor, reworked, links, modes, eva-leg, tall-lander, broken-wheel and off-ground); that of a truck
whose load is moved, then levelled on the ground (moved-load); and that of a plane, on the runway with its tanks full,
then landed nearly empty (plane).

    editor        the game's Two-Stage Lander in the VAB: four radial tanks with one leg each, held by decouplers to the
                  ascent stage they share. One is said apart, one set by the player; saved, loaded again, launched.
    reworked      the Two-Stage Lander launched, put in orbit of the Mun, Jool, the Sun and Eve, saved and loaded again;
                  then the game's Rover + Skycrane launched, its skycrane let go; then the same, its rover set by
                  hand in the VAB.
    links         the probe docked to its tank of wheels-tank-graze, said to carry it, saved and loaded, undocked;
                  then the crane of integration-mun-crane, said to carry its tanker.
    modes         the rover of fixed-tuning-light-rover-eve-save-again: automatic and manual in the part's window, levelled in
                  manual, back to automatic, then its body in manual.
    eva-leg       the lander of fixed-tuning-landing-leg-save-again: a leg taken off and put back in EVA construction,
                  three times.
    tall-lander   fixed-tuning-tall-lander.craft on the ground west of the space centre, full and nearly empty, in
                  automatic, set for Full, and with the game's springs.
    broken-wheel  fixed-tuning-broken-wheel: the rover of fixed-tuning-light-rover-eve-save-again, one of its wheels broken,
                  loaded.
    off-ground    the lander of fixed-tuning-landing-leg-save-again, four of its eight legs off the ground: in
                  automatic; in manual, those four unticked, set for its mass of now; saved and loaded again.
    moved-load    fixed-tuning-moved-load.craft, a truck with two ore tanks on its deck, on the flat grass south of the
                  runway: its ore moved to the rear tank, then to the front one, levelled each time.
    plane         the game's Aeris 3A launched onto the runway, its tanks full, and saved; then the same plane on its
                  approach, its tanks at 15 %, with the springs it had on the runway, landed by MechJeb.

They are played with this mod only: stock has nothing of it. Each reading is a "pieces" entry of the raw log: what
suspension_pieces_read answers, the Suspensions window as it shows the vessel. A piece is named here by its rank among
those with suspensions, which the window lists from the root part. Python 3 alone.
"""
import math
import os
import threading

import fixedtuning as ft
from fixedtuning import ksptest, construction, shared, first

EDITOR, REWORKED, LINKS, MODES, EVA_LEG, TALL = "editor", "reworked", "links", "modes", "eva-leg", "tall-lander"
BROKEN, OFF_GROUND, MOVED_LOAD, PLANE = "broken-wheel", "off-ground", "moved-load", "plane"
# The save the page broken-wheel loads: the rover on Eve, one wheel broken.
BROKEN_SAVE = "fixed-tuning-broken-wheel"

TUNING, LINK = "ModuleSuspensionTuning", "ModuleSuspensionLink"
FIX = "com.github.lhervier.ksp.nmw.wheels.fixedtuning.FixedTuning"
# The game's own craft, in Ships/VAB of the install.
LANDER, SKYCRANE = "Two-Stage Lander.craft", "Rover + Skycrane.craft"
# The throttle that lifts the skycrane of Rover + Skycrane once let go, not the whole craft (a quarter: measured).
SKYCRANE_THROTTLE = 0.25
# The craft saved with its rover set by hand.
SKYCRANE_BY_HAND = "fixed-tuning-skycrane-by-hand"
SAVED_CRAFT = "fixed-tuning-editor-saved"
# The setting the player gives one leg, in the hangar.
HAND_SPRING, HAND_DAMPING = 77, 0.4
# The two ports of the tank and the probe, and the probe's leg.
PORTS = (3278789592, 4232552414)
# The leg taken off the lander, and the spring given to a leg set by the player.
LANDER_NAME = "SuspensionBounce Lander"
LEG, SET_SPRING = shared.LANDING_LEG, 30
# Where Bill puts it back, in the window (1280 x 720, the settings of the tests), the camera at LEG_CAMERA: on the tank,
# between two legs, high enough for its foot to clear the ground.
TANK_POINT = (324, 280)
AUTO_LEG, SET_LEGS, SET_LEG = "all in automatic", "the others set by the player", "the leg set by the player"
# Open ground west of the space centre, nearly flat; near the pad, set_position puts a vessel under the runway.
GROUND = dict(latitude=-0.202744, longitude=-75.447256)
TALL_TANK = 88003
TALL_STATES = [("full tanks, automatic", True, 1, False), ("full tanks, set for Full", True, 1, True),
               ("full tanks, the game's springs", False, 1, False), ("5 % of fuel, automatic", True, 0.05, False),
               ("5 % of fuel, the game's springs", False, 0.05, False)]
# How long the lander is left to settle, lowered onto the ground: with the game's springs it goes on moving for longer.
STAND_SECONDS = 22
# The truck: its ore tanks and its wheels from front to rear, the three panels of its deck. The grass south of the
# runway, level there (its slope reads 0).
FRONT_TANK, REAR_TANK = 89009, 89010
FRONT_WHEELS, REAR_WHEELS = (89011, 89012), (89013, 89014)
DECK = (89005, 89006, 89007)
GRASS = dict(latitude=-0.2, longitude=-74.62)
# The plane: the game's craft, in Ships/SPH; its landing gears, in the order of its parts; what its tanks hold as it
# lands; the two saves the page makes: on the runway, and on its approach.
AERIS, GEAR_PART, GEARS = "Aeris 3A", "SmallGearBay", ("nose", "main 1", "main 2")
FUEL_LEFT = 0.15
RUNWAY_SAVE, APPROACH_SAVE = "fixed-tuning-plane-runway", "fixed-tuning-plane-approach"
# Up to when a landing is at its touch, in s: MechJeb brakes later.
TOUCH_S = 1.0


# --- Playing -----------------------------------------------------------------------------------------------------

def pieces():
    """The pieces with suspensions, as the window lists them."""
    return [p for p in ksptest.call("suspension_pieces_read").get("pieces", []) if p["suspensions"]]


def read_pieces(label):
    """The pieces with suspensions to the raw log; returns them."""
    found = pieces()
    ksptest.entry("pieces", {"label": label, "pieces": found})
    return found


def click(piece, action, **args):
    """A click in the window on a piece (its id)."""
    answer = ksptest.call("suspension_piece_set", pieceId=piece, action=action, **args)
    ksptest.entry("set", {"action": action, "args": args, "result": answer.get("result")})
    if answer.get("result") not in ("done", "started"):
        raise SystemExit("%s refused: %s" % (action, answer.get("result")))


def tuning(part, *members, type=TUNING):
    """Members of a part's module."""
    return ksptest.call("get_member", type=type, match="part.persistentId=%d" % part, members=list(members))["values"]


def craft_of_the_game(ksp, name):
    return os.path.join(ksp, "Ships", "VAB", name)


def load_craft(path):
    ksptest.call("call_method", type="EditorLogic", method="LoadShipFromFile", arguments=[path])
    ksptest.wait(1.5)


def play_editor(ksp, folder):
    ksptest.section("in the hangar")
    ksptest.call("open_facility", facility="VAB")
    ksptest.wait(1)
    load_craft(craft_of_the_game(ksp, LANDER))
    legs = read_pieces("loaded")
    click(legs[0]["id"], "apart")
    ksptest.wait(0.5)
    read_pieces("leg 1 apart")
    click(legs[1]["id"], "manual")
    click(legs[1]["id"], "body", body="Mun")
    click(legs[1]["id"], "damping", value=HAND_DAMPING)
    click(legs[1]["id"], "spring", value=HAND_SPRING)
    ksptest.wait(0.5)
    read_pieces("leg 2 set by the player")
    # What the Save button does: the craft as it is now, then its file.
    ksptest.call("call_method", type="EditorLogic", method="SetBackup")
    ksptest.call("call_method", type="ShipConstruction", method="SaveShip", arguments=[SAVED_CRAFT])
    path = os.path.join(ksp, "saves", folder, "Ships", "VAB", SAVED_CRAFT + ".craft")
    load_craft(path)
    read_pieces("saved, loaded again")
    ksptest.section("launched")
    ksptest.read("launch_vessel", craft=path, site="LaunchPad")
    os.remove(path)
    ksptest.hide_diag_windows()
    ksptest.wait(6)
    read_pieces("launched")


def play_reworked(ksp, folder):
    ksptest.section("from one body to another")
    ksptest.read("launch_vessel", craft=craft_of_the_game(ksp, LANDER), site="LaunchPad")
    ksptest.hide_diag_windows()
    ksptest.wait(2)
    read_pieces("Kerbin")
    for body in ("Mun", "Jool", "Sun", "Eve"):
        ksptest.call("set_orbit", body=body, altitude=5e9 if body == "Sun" else 200000)
        ksptest.wait(1.5)
        read_pieces(body)
    # A spring in automatic that automatic would not give: a load that worked it out again would lose it.
    leg = int(pieces()[0]["suspensions"][0]["partId"])
    spring = tuning(leg, "springRate")["springRate"]
    ksptest.call("set_member", type=TUNING, match="part.persistentId=%d" % leg, member="springRate", value=spring * 1.2)
    read_pieces("the spring of leg 1 altered")
    ksptest.save_game(folder, "fixed-tuning-reworked-saved")
    ksptest.read("load_save", folder=folder, save="fixed-tuning-reworked-saved")
    ksptest.wait(3)
    read_pieces("saved, loaded again")
    ksptest.section("the skycrane dropped")
    ksptest.call("go_to_scene", scene="SPACECENTER")
    drop_skycrane(craft_of_the_game(ksp, SKYCRANE), "Runway", "")
    ksptest.section("the skycrane dropped, set by hand")
    # The same craft, its rover put in manual in the VAB, as automatic set it: the drop must leave it alone. On the
    # launch pad: the rover of the drop before still stands on the runway.
    ksptest.call("go_to_scene", scene="SPACECENTER")
    ksptest.call("open_facility", facility="VAB")
    ksptest.wait(1)
    load_craft(craft_of_the_game(ksp, SKYCRANE))
    click(pieces()[0]["id"], "manual")
    ksptest.wait(0.5)
    read_pieces("set by hand in the VAB")
    ksptest.call("call_method", type="EditorLogic", method="SetBackup")
    ksptest.call("call_method", type="ShipConstruction", method="SaveShip", arguments=[SKYCRANE_BY_HAND])
    path = os.path.join(ksp, "saves", folder, "Ships", "VAB", SKYCRANE_BY_HAND + ".craft")
    drop_skycrane(path, "LaunchPad", "set by hand, ")
    os.remove(path)


def drop_skycrane(craft, site, label):
    """Launches Rover + Skycrane at a site, and lets its skycrane go as a player does: its engines lit at a quarter of
    their thrust, which does not lift the whole craft but lifts the skycrane alone, then the decoupler (fired with the
    engines off, the skycrane stays lying on the rover); the rover braked, else it rolls away from the blast. Reads the
    rover before and after; the skycrane, with no one to fly it, would fall somewhere and explode: taken away."""
    ksptest.read("launch_vessel", craft=craft, site=site)
    ksptest.hide_diag_windows()
    ksptest.wait(4)
    read_pieces(label + "with the skycrane")
    ksptest.call("set_flight", throttle=SKYCRANE_THROTTLE, sas=True)
    ksptest.call("stage")
    ksptest.wait(2)
    ksptest.call("stage")
    ksptest.call("set_controls", brakes=True)
    ksptest.wait(4)
    read_pieces(label + "the skycrane let go")
    ksptest.call("call_method", type="Vessel", method="Die", match="vesselType=Debris")

def read_said(label):
    """What the two ports keep of who carries whom."""
    ksptest.entry("said", {"label": label, "ports": [tuning(p, "said", type=LINK)["said"] for p in PORTS]})


def play_links(ksp, folder):
    ksptest.section("the probe docked to its tank")
    ft.load(folder, ft.TANK_SAVE, rest=False)
    ksptest.wait(2)
    probe = read_pieces("docked")[0]
    read_said("docked")
    click(probe["id"], "carriesParent")
    ksptest.wait(2)
    read_pieces("said to carry the tank")
    read_said("said to carry the tank")
    ksptest.save_game(folder, "fixed-tuning-links-saved")
    ft.load(folder, "fixed-tuning-links-saved", rest=False)
    ksptest.wait(2)
    read_pieces("saved, loaded again")
    shared.undock()
    shared.retried("switch_vessel", vessel=shared.TANK_PROBE)
    ksptest.wait(1.5)
    read_pieces("undocked")
    read_said("undocked")
    ksptest.section("the crane and its tanker")
    ft.load(folder, ft.AUTOMATIC[LINKS][1], rest=False)
    ksptest.wait(20)
    crane = read_pieces("loaded")[1]
    click(crane["id"], "carriesParent")
    ksptest.wait(20)
    read_pieces("said to carry the tanker")


def read_menu(label, part):
    """The lines of the suspension in the part's window, the only one open: whether its button shows, and its two
    sliders."""
    found = ksptest.call("read_part_menus")
    windows = found if isinstance(found, list) else found["windows"]
    items = windows[0]["items"] if windows else []
    ksptest.entry("menu", {"label": label, "button": any(i.get("event") == "ToggleAuto" for i in items),
                           "shown": [i["name"] for i in items if i.get("name") in ("springRate", "dampingRatio")]})


def play_modes(ksp, folder):
    ksptest.section("on Eve")
    # Without the focus, the game's window does not refresh a part's window: it would read one step late.
    ksptest.call("set_focus_lock", ignore=True)
    ft.load(folder, ft.ROVER_SAVE)
    rover = read_pieces("loaded")[0]
    wheel = ft.PAIRS[0][0]
    ksptest.call("part_menu", action="open", part=wheel)
    ksptest.wait(1)
    read_menu("automatic", wheel)
    for label in ("a wheel put in manual", "and back in automatic"):
        ksptest.call("press_part_button", part=wheel, button="ToggleAuto")
        ksptest.wait(1.5)
        read_menu(label, wheel)
        read_pieces(label)
    ksptest.call("part_menu", action="close")
    # In automatic, the window does not show Level on the ground.
    click(rover["id"], "manual")
    click(rover["id"], "level")
    ft.wait_level()
    ksptest.wait(2)
    read_pieces("levelled")
    click(rover["id"], "auto")
    ksptest.wait(3)
    read_pieces("automatic again")
    ksptest.section("the body of a rover in manual")
    click(rover["id"], "manual")
    read_pieces("in manual")
    ksptest.call("set_orbit", body="Mun", altitude=200000)
    ksptest.wait(1.5)
    read_pieces("at the Mun")
    click(rover["id"], "body", body="Duna")
    ksptest.call("set_orbit", body="Kerbin", altitude=200000)
    ksptest.wait(1.5)
    read_pieces("Duna chosen, at Kerbin")
    click(rover["id"], "auto")
    ksptest.wait(1.5)
    read_pieces("automatic at Kerbin")


def legs_of_the_lander():
    return [int(p["id"]) for p in ksptest.call("list_parts", vessel=LANDER_NAME, brief=True)
            if "leg" in p["name"].lower()]


def read_legs(label, taken=()):
    """Each leg of the lander: whether it is the one put back, how it is set, its spring."""
    found = []
    for part in legs_of_the_lander():
        values = tuning(part, "tunedHow", "springRate")
        found.append({"part": part, "new": part in taken, "how": values["tunedHow"], "spring": values["springRate"]})
    ksptest.entry("legs", {"label": label, "legs": found})


def play_eva(ksp, folder):
    """Bill takes the leg off with the Place tool and puts it back on the tank."""
    for case in (AUTO_LEG, SET_LEGS, SET_LEG):
        ksptest.section(case)
        ft.load(folder, ft.AUTOMATIC[EVA_LEG][0])
        before = legs_of_the_lander()
        for part in before:
            if (case == SET_LEGS and part != LEG) or (case == SET_LEG and part == LEG):
                for member, value in (("tunedHow", "full"), ("springRate", float(SET_SPRING))):
                    ksptest.call("set_member", type=TUNING, match="part.persistentId=%d" % part, member=member,
                                 value=value)
        ksptest.wait(1.5)
        read_legs("before")
        ksptest.call("set_camera", **shared.LEG_CAMERA)
        construction.open_tool("place")
        construction.select(LEG, tries=1)
        ksptest.call("mouse_move", x=TANK_POINT[0], y=TANK_POINT[1])
        ksptest.wait(1)
        ksptest.call("mouse_click", x=TANK_POINT[0], y=TANK_POINT[1])
        ksptest.wait(1.5)
        construction.close_panel()
        read_legs("put back", set(legs_of_the_lander()) - set(before))
        if case == SET_LEG:
            ksptest.save_game(folder, "fixed-tuning-eva-leg-saved")
            ft.load(folder, "fixed-tuning-eva-leg-saved", rest=False)
            ksptest.wait(1.5)
            read_legs("saved, loaded again")


def drain(part, share):
    """Leaves share of its fuel to a tank."""
    for n in (0, 1):
        read = ksptest.call("get_member", type="Part", match="persistentId=%d" % part,
                            members=["Resources.%d.maxAmount" % n, "Resources.%d.info.id" % n])["values"]
        ksptest.call("call_method", type="Part", method="TransferResource", match="persistentId=%d" % part,
                     arguments=[read["Resources.%d.info.id" % n], -read["Resources.%d.maxAmount" % n] * (1 - share)])


def play_tall(ksp, folder):
    """The craft launched, then each state from the launch again: put down upright on the ground, and left to stand."""
    ksptest.read("launch_vessel", craft="VAB/" + os.path.basename(ft.TALL_CRAFT), site="LaunchPad")
    ksptest.hide_diag_windows()
    ksptest.wait(2)
    ksptest.save_game(folder, "fixed-tuning-tall-lander-saved")
    for label, active, fuel, full in TALL_STATES:
        ksptest.section(label)
        ksptest.call("set_member", type=FIX, member="Active", value=active)
        ksptest.read("load_save", folder=folder, save="fixed-tuning-tall-lander-saved")
        ksptest.wait(1)
        if fuel < 1:
            drain(TALL_TANK, fuel)
        if full:
            click(pieces()[0]["id"], "full")
            ksptest.wait(0.5)

        def put():
            try:
                # Not straight up, where it would have no heading.
                ksptest.call("set_position", altitude=0.05, pitch=88, heading=0, timeout=STAND_SECONDS - 4, **GROUND)
            except RuntimeError as e:  # it still moves a little: read all the same
                ksptest.note(str(e)[:150])
        thread = threading.Thread(target=put)
        thread.start()
        thread.join()
        ksptest.wait(3)
        vessel = ksptest.call("get_state")["vessel"]
        mass = ksptest.call("get_member", type="FlightGlobals", members=["ActiveVessel.totalMass"])["values"]
        read = read_pieces(label)
        ksptest.entry("stands", {"label": label, "pitch": vessel["pitch"], "speed": vessel["surfaceSpeed"],
                                 "mass": mass["ActiveVessel.totalMass"], "setFor": read[0]["setForFull" if full else "setForMean"],
                                 "game": not active})
    ksptest.call("set_member", type=FIX, member="Active", value=True)


def read_wheels(label):
    """Each suspension of the rover, as the window shows it, to the raw log: its bar's state, how it was set, its spring
    and its compression."""
    rover = pieces()[0]
    ksptest.entry("wheels", {"label": label, "wheels": [
        {"bar": s["bar"], "how": s["tunedHow"], "spring": s["spring"], "pct": s["barPct"], "ticked": s["ticked"],
         "mass": s["tunedMass"]} for s in rover["suspensions"]]})


def play_broken(ksp, folder):
    ksptest.section("on Eve, a wheel broken")
    ft.load(folder, BROKEN_SAVE)
    read_pieces("loaded")
    read_wheels("loaded")


def play_off_ground(ksp, folder):
    """The lander of eva-leg stands on four of its eight legs, the four others off the ground: in automatic, every leg
    is set for an eighth of it; the player puts it in manual, unticks the four off the ground and sets the others for
    its mass of now."""
    ksptest.section("on four legs of eight")
    ft.load(folder, ft.AUTOMATIC[EVA_LEG][0])
    ksptest.call("switch_vessel", vessel=LANDER_NAME)
    ksptest.wait(2)
    lander = read_pieces("in automatic")[0]
    read_wheels("in automatic")
    click(lander["id"], "manual")
    for leg in lander["suspensions"]:
        if leg["bar"] == "InTheAir":
            click(lander["id"], "tick", partId=int(leg["partId"]), value=0)
    click(lander["id"], "current")
    ksptest.wait(6)
    read_pieces("four unticked, set for its mass of now")
    read_wheels("four unticked, set for its mass of now")
    ksptest.save_game(folder, "fixed-tuning-off-ground-saved")
    ksptest.section("saved, loaded again")
    ft.load(folder, "fixed-tuning-off-ground-saved")
    ksptest.call("switch_vessel", vessel=LANDER_NAME)
    ksptest.wait(2)
    read_pieces("loaded again")
    read_wheels("loaded again")


def ore():
    """The ore each open window of the truck's tanks shows, by tank."""
    found = ksptest.call("read_part_menus")
    windows = found if isinstance(found, list) else found["windows"]
    return {int(w["part"]): i["amount"] for w in windows for i in w["items"]
            if i["kind"] == "resource" and i["resource"] == "Ore"}


def move_ore(source, target, most=90):
    """Moves all the ore from a tank to the other as a player does: both windows open, In pressed on the target."""
    ksptest.call("part_menu", action="open", part=source)
    ksptest.call("part_menu", action="pin", part=source)
    ksptest.call("part_menu", action="open", part=target)
    ksptest.wait(1)
    ksptest.call("press_part_button", part=target, resource="Ore", transfer="in")
    for _ in range(most):
        ksptest.wait(1)
        if ore()[source] < 0.01:
            break
    else:
        raise SystemExit("the ore is not all moved after %d s" % most)
    ksptest.call("part_menu", action="unpin", part=source)
    ksptest.call("part_menu", action="close")


def tilt(up, vertical):
    """The angle between two directions, in degrees."""
    dot = sum(up[k] * vertical[k] for k in "xyz")
    lengths = math.sqrt(sum(v * v for v in up.values()) * sum(v * v for v in vertical.values()))
    return math.degrees(math.acos(max(-1.0, min(1.0, dot / lengths))))


def read_truck(label):
    """The truck once at rest: its navball, how far each panel of its deck is from the horizontal, the ore in its tanks,
    and its wheels."""
    ksptest.wait_for_rest(speed=0.005, hold=2, least=3, most=60)
    rover = read_pieces(label)[0]
    vessel = ksptest.call("get_state")["vessel"]
    deck = []
    for panel in DECK:
        read = ksptest.call("get_member", type="Part", match="persistentId=%d" % panel,
                            members=["transform.up", "vessel.upAxis"])["values"]
        deck.append(tilt(read["transform.up"], read["vessel.upAxis"]))
    tanks = [ksptest.call("get_member", type="Part", match="persistentId=%d" % tank,
                          members=["Resources.0.amount"])["values"]["Resources.0.amount"]
             for tank in (FRONT_TANK, REAR_TANK)]
    by_id = {int(s["partId"]): {"pct": s["barPct"], "spring": s["spring"]} for s in rover["suspensions"]}
    ksptest.entry("truck", {"label": label, "pitch": vessel["pitch"], "roll": vessel["roll"], "deck": deck, "ore": tanks,
                            "front": [by_id[w] for w in FRONT_WHEELS], "rear": [by_id[w] for w in REAR_WHEELS]})


def level_truck(piece, label):
    click(piece, "level")
    ft.wait_level()
    read_truck(label)


def play_moved_load(ksp, folder):
    """The truck launched and put down on the flat grass, its ore moved to the rear, then to the front."""
    ksptest.section("a truck on flat ground")
    ksptest.call("set_focus_lock", ignore=True)
    ksptest.read("launch_vessel", craft="VAB/" + os.path.basename(ft.MOVED_LOAD_CRAFT), site="Runway")
    ksptest.hide_diag_windows()
    ksptest.call("set_controls", brakes=True)
    ksptest.call("set_position", heading=90, pitch=0, roll=0, **GRASS)
    ksptest.read("get_terrain", spacing=5, **GRASS)
    truck = pieces()[0]["id"]
    read_truck("half the ore in each tank, automatic")
    move_ore(FRONT_TANK, REAR_TANK)
    read_truck("all the ore at the rear, automatic")
    click(truck, "manual")
    click(truck, "current")
    read_truck("set for Current")
    level_truck(truck, "levelled")
    move_ore(REAR_TANK, FRONT_TANK)
    read_truck("all the ore at the front, the same springs")
    level_truck(truck, "levelled again")
    ksptest.call("set_focus_lock", ignore=False)


def block(lines, start):
    """The end (past its closing brace) of the node whose name is at start."""
    indent = lines[start][:len(lines[start]) - len(lines[start].lstrip())]
    return next(n for n in range(start, len(lines)) if lines[n] == indent + "}") + 1


def nodes(lines, name, start, end, depth):
    """Where the nodes of a name lie between two lines, at that depth: [(start, end)]."""
    return [(n, block(lines, n)) for n in range(start, end) if lines[n] == "\t" * depth + name]


def plane_of(lines):
    """Where the plane lies in a save, and each of its landing gears."""
    # By its gears, not its name: a craft launched keeps the key of its translated name.
    for vessel in nodes(lines, "VESSEL", 0, len(lines), 2):
        gears = [(a, b) for a, b in nodes(lines, "PART", *vessel, 3) if "\t\t\t\tname = " + GEAR_PART in lines[a:b]]
        if len(gears) == len(GEARS):
            return vessel, gears
    raise SystemExit("no vessel on %d %s in the save" % (len(GEARS), GEAR_PART))


def tuning_node(lines, part):
    return next(((a, b) for a, b in nodes(lines, "MODULE", *part, 4) if "\t\t\t\t\tname = " + TUNING in lines[a:b]), None)


def read_lines(path):
    with open(path, encoding="utf-8") as f:
        return f.read().split("\n")


def put_on_approach(ksp, folder):
    """Makes APPROACH_SAVE: the plane in the air of the page loaded-in-flight, a save made without this mod, given what
    each landing gear of the plane on the runway holds (its ModuleSuspensionTuning node, as RUNWAY_SAVE has it), its
    tanks at FUEL_LEFT. The same craft: its parts are in the same order."""
    saves = os.path.join(ksp, "saves", folder)
    runway = read_lines(os.path.join(saves, RUNWAY_SAVE + ".sfs"))
    air = read_lines(os.path.join(saves, ft.START[ft.PLANE] + ".sfs"))
    held = [runway[slice(*tuning_node(runway, gear))] for gear in plane_of(runway)[1]]
    vessel, gears = plane_of(air)
    for a, b in nodes(air, "RESOURCE", *vessel, 4):
        if "\t\t\t\t\tname = LiquidFuel" in air[a:b]:
            values = {line.split(" = ")[0].strip(): n for n, line in enumerate(air[a:b], a) if " = " in line}
            most = float(air[values["maxAmount"]].split(" = ")[1])
            air[values["amount"]] = "\t\t\t\t\tamount = %r" % (most * FUEL_LEFT)
    for gear, node in reversed(list(zip(gears, held))):
        if tuning_node(air, gear):
            raise SystemExit("the save in the air already holds a setting of this mod")
        after = nodes(air, "MODULE", *gear, 4)[-1][1]
        air[after:after] = node
    with open(os.path.join(saves, APPROACH_SAVE + ".sfs"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(air))


def read_plane(label):
    """The plane at rest: its mass, and each landing gear as the window shows it."""
    plane = read_pieces(label)[0]
    ksptest.entry("plane", {"label": label, "mass": plane["currentMass"], "pitch": ksptest.call("get_state")["vessel"]["pitch"],
                            "gears": [{"name": name, "how": s["tunedHow"], "mass": s["tunedMass"], "spring": s["spring"],
                                       "pct": s["barPct"]} for name, s in zip(GEARS, plane["suspensions"])]})


def play_plane(ksp, folder):
    """The plane launched, its brakes on, left to settle; then landed by the autoland, from the save made of it."""
    ksptest.section("on the runway")
    ksptest.read("launch_vessel", craft=os.path.join(ksp, "Ships", "SPH", AERIS + ".craft"), site="Runway")
    ksptest.hide_diag_windows()
    ksptest.call("set_controls", brakes=True)
    ksptest.wait_for_rest(speed=0.005, least=10, most=60)
    read_plane("tanks full, before take-off")
    ksptest.save_game(folder, RUNWAY_SAVE)
    put_on_approach(ksp, folder)
    ksptest.section("landed")
    aeris = ft.AERIS
    ft.autoland.land(ksp, folder, ft.autoland.Plane(AERIS, APPROACH_SAVE, aeris.parts, aeris.gears, aeris.approach,
                                                    aeris.touchdown, aeris.brake), ft.SECONDS[ft.PLANE])
    read_plane("nearly empty, landed")


PLAY = {EDITOR: play_editor, REWORKED: play_reworked, LINKS: play_links, MODES: play_modes, EVA_LEG: play_eva,
        TALL: play_tall, BROKEN: play_broken,
        OFF_GROUND: play_off_ground, MOVED_LOAD: play_moved_load, PLANE: play_plane}


def run_main(description, page):
    """The main of a page's run.py."""
    options = ft.GROUP.run_arguments(description, page).parse_args()
    ksp = ksptest.begin(options)
    folder = ft.GROUP.folder(options)
    ksptest.open_game(folder)
    PLAY[page](ksp, folder)
    ksptest.finish(options)


# --- Extracting --------------------------------------------------------------------------------------------------

LINK_TEXT = {"Apart": "apart", "CarriesParent": "carries its parent", "OnParent": "on its parent"}


def auto_line(piece):
    """What the line of automatic shows of a piece, its body by its internal name: "-" in manual, or in a log made
    before the line existed."""
    line = piece.get("autoLine")
    return "%s, %s now, %s" % (line["mean"], line["now"], line["body"]) if line else "-"


def between(values, form):
    """The lowest and the highest of values, or the one they all are."""
    low, high = form % min(values), form % max(values)
    return low if low == high else "%s to %s" % (low, high)


def pushed(data):
    """How far each landing gear is pushed in at most, in the order of GEARS: within TOUCH_S of the touch, then until the
    plane has stopped: [(name, at the touch, later, speed then)]."""
    at = {name: n for n, name in enumerate(data["columns"])}
    rows = [{name: raw[n] for name, n in at.items()} for raw in data["rows"]]
    gears = range(len(ft.AERIS.gears))
    start = next(r["time"] for r in rows if any(r["touch%d" % g] is True for g in gears))

    def deep(row, g):
        return 100 * row["depth%d" % g] / row["travel%d" % g] if row["touch%d" % g] is True else 0
    found = []
    for g in (2, 0, 1):  # autoland names the main gears first
        touch = max(deep(r, g) for r in rows if start <= r["time"] < start + TOUCH_S)
        later = max((r for r in rows if r["time"] >= start + TOUCH_S), key=lambda r: deep(r, g))
        found.append((touch, deep(later, g), later["speed"]))
    return [(name,) + f for name, f in zip(GEARS, found)]


def extract_main(page):
    """The main of a page's extract.py: argv is <raw log> <KSP.log>."""
    import sys
    raw, log = sys.argv[1], sys.argv[2]
    sections = [(title, es) for title, es in ksptest.parse_log(raw) if title]

    def rows(source):
        return [(title, e["data"]) for title, es in sections for e in es if e["source"] == source]

    if rows("pieces"):
        print("## The suspensions\n")
        print(ksptest.table(
            ["scene", "step", "piece", "mode", "how", "body", "damping ratio", "link", "set for", "springs",
             "compression", "line of automatic"],
            [[title, d["label"], n, "automatic" if p["auto"] else "manual",
              ", ".join(sorted({s["tunedHow"] or "none" for s in p["suspensions"]})), p["body"],
              "%.2f" % p["dampingRatio"] if p["dampingRatio"] is not None else "they differ",
              LINK_TEXT.get(p["link"], p["link"]), "%.3f t" % sum(s["tunedMass"] for s in p["suspensions"]),
              between([s["spring"] for s in p["suspensions"]], "%.1f") + " kN/m",
              between([s["barPct"] for s in p["suspensions"]], "%.0f") + " %", auto_line(p)]
             for title, d in rows("pieces") for n, p in enumerate(d["pieces"], 1)]))
        print()
    if rows("wheels"):
        print("## The wheels\n")
        print(ksptest.table(["scene", "step", "wheel", "ticked", "bar", "how", "set for", "spring", "compression"],
                            [[title, d["label"], n, "-" if w.get("ticked") is None else "yes" if w["ticked"] else "no",
                              w["bar"], w["how"] or "none", "-" if w.get("mass") is None else "%.3f t" % w["mass"],
                              "%.1f kN/m" % w["spring"], "%.0f %%" % w["pct"]] for title, d in rows("wheels")
                             for n, w in enumerate(d["wheels"], 1)]))
        print()
    if rows("said"):
        print("## The ports\n")
        print(ksptest.table(["step", "said"], [[d["label"], ", ".join(s or "nothing" for s in d["ports"])]
                                               for _, d in rows("said")]))
        print()
    if rows("menu"):
        print("## The part's window\n")
        print(ksptest.table(["step", "button", "sliders"],
                            [[d["label"], "yes" if d["button"] else "no", ", ".join(d["shown"]) or "none"]
                             for _, d in rows("menu")]))
        print()
    if rows("levelling"):
        print("## The levelling\n")
        print(ksptest.table(["status"], [[d["status"]] for _, d in rows("levelling")]))
        print()
    if rows("truck"):
        print("## The ground\n")
        print(ksptest.table(["slope"], [["%.2f°" % d["slope"]] for _, d in rows("get_terrain")]))
        print()
        print("## The truck\n")
        print(ksptest.table(
            ["step", "ore, front and rear", "pitch", "roll", "deck off the horizontal", "front wheels", "rear wheels",
             "front springs", "rear springs"],
            [[d["label"], "%.0f and %.0f" % tuple(abs(o) for o in d["ore"]), "%.1f°" % d["pitch"], "%.1f°" % d["roll"],
              between(d["deck"], "%.1f") + "°"]
             + [between([w["pct"] for w in d[axle]], "%.0f") + " %" for axle in ("front", "rear")]
             + [between([w["spring"] for w in d[axle]], "%.0f") + " kN/m" for axle in ("front", "rear")]
             for _, d in rows("truck")]))
        print()
    if rows("legs"):
        print("## The legs\n")
        print(ksptest.table(["scene", "step", "leg", "legs", "how", "springs"],
                            [[title, d["label"], name, len(legs), ", ".join(sorted({g["how"] for g in legs})),
                              between([g["spring"] for g in legs], "%.1f") + " kN/m"]
                             for title, d in rows("legs")
                             for name, legs in (("the one put back", [g for g in d["legs"] if g["new"]]),
                                                ("the others", [g for g in d["legs"] if not g["new"]])) if legs]))
        print()
    if rows("stands"):
        print("## How it stands\n")
        print(ksptest.table(["state", "mass", "set for", "lean", "speed"],
                            [[d["label"], "%.2f t" % d["mass"], "the game's" if d["game"] else "%.2f t" % d["setFor"],
                              "%.1f°" % (90 - d["pitch"]), ft.speed(d["speed"])] for _, d in rows("stands")]))
        print()
    if rows("plane"):
        print("## The plane\n")
        print(ksptest.table(["step", "mass", "pitch", "gear", "how", "set for", "spring", "compression"],
                            [[d["label"], "%.2f t" % d["mass"], "%.1f°" % d["pitch"], g["name"], g["how"],
                              "%.2f t" % g["mass"], "%.0f kN/m" % g["spring"], "%.0f %%" % g["pct"]]
                             for _, d in rows("plane") for g in d["gears"]]))
        print()
        for _, data in rows("samples"):
            s = ft.autoland.summary(ft.AERIS, data)
            if s is None:
                continue
            print("## The landing\n")
            print(ksptest.table(["speed at the touch", "sinking at", "back in the air", "parts"],
                                [["%.1f m/s" % s["speed"], "%.2f m/s" % s["sink"], "%.2f s" % s["air"], s["parts"]]]))
            print("\n## The landing gears, pushed in at most\n")
            print(ksptest.table(["gear", "at the touch", "later", "at the speed of"],
                                [[name, "%.0f %%" % a, "%.0f %%" % b, "%.1f m/s" % v]
                                 for name, a, b, v in pushed(data)]))
            print()
    print("## Non-regression only\n\n### KSP.log\n")
    print(ksptest.table(["line", "count"], [[name, len(ksptest.log_lines(log, pattern))] for name, pattern in ft.LOG]))


# --- Validating --------------------------------------------------------------------------------------------------

class Read:
    """The table "The suspensions" of an extraction, and claims on its rows."""

    def __init__(self, checks, tables):
        self.checks = checks
        self.rows = tables.get("The suspensions", [[]])[0]
        ft.check_on(checks, tables)
        log = {row["line"]: row["count"] for row in tables.get("KSP.log", [[]])[0]}
        checks.check("no part exploded", log.get("exploded") == "0", detail=log.get("exploded", "not read"))

    def row(self, scene, step, piece=1):
        for r in self.rows:
            if (r["scene"], r["step"], r["piece"]) == (scene, step, str(piece)):
                return r
        return None

    def line(self, claim, scene, step, piece, mean=None, now=None, body=None, within=0.03):
        """The line of automatic of a piece at a step: the mass it counts and the mass now in t, within a share of them
        and the rounding to a tenth, and its body; "-" (in manual) when none is given."""
        r = self.row(scene, step, piece)
        got = r["line of automatic"] if r else None
        if mean is None:
            ok = got == "-"
        else:
            parts = got.split(", ") if got and got != "-" else []
            ok = len(parts) == 3 and parts[2] == body and all(
                v is not None and abs(v - wanted) <= within * wanted + 0.05
                for v, wanted in ((first(parts[0]), mean), (first(parts[1]), now)))
        self.checks.check(claim, ok, detail=got or "not read")

    def check(self, claim, scene, step, piece=1, mass=None, spring=None, within=0.02, **cells):
        """A piece at a step: the mass it is set for in t and its springs in kN/m, within a share of them; its other
        cells as given."""
        r = self.row(scene, step, piece)
        ok = r is not None and all(r[k.replace("_", " ")] == v for k, v in cells.items())
        for cell, wanted in (("set for", mass), ("springs", spring)):
            if ok and wanted is not None:
                ends = [first(part) for part in r[cell].split(" to ")]
                ok = all(v is not None and abs(v - wanted) <= within * wanted + 0.05 * (cell == "springs") for v in ends)
        self.checks.check(claim, ok, detail="not read" if r is None else "%s, %s, %s, %s, %s, %s" % (
            r["mode"], r["how"], r["body"], r["link"], r["set for"], r["springs"]))
        return r

    def sinks(self, claim, scene, step, low, high, piece=1):
        """The compression of every suspension of a piece between two shares of its travel."""
        r = self.row(scene, step, piece)
        ends = [first(part) for part in r["compression"].split(" to ")] if r else []
        self.checks.check("%s: between %d and %d %% of the travel" % (claim, low, high),
                          bool(ends) and all(low <= v <= high for v in ends), detail=r["compression"] if r else "not read")


def spring_of(row):
    return first(row["springs"]) if row else None
