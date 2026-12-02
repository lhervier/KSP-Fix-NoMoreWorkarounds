"""Plays "Making the save: the parts set down", the first protocol of "Checking parts lying alone: loading the same
save": from lone-parts-mun-1, Récas sets the six parts down on the ground of the Mun, and the game is saved once they
have all come to rest, as lone-parts-mun-2.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but
Python 3: no AI, no package to install. Start KSP with KSP-Util-MCPServer and KSP Diag - Landed Vessel installed,
copy lone-parts-mun-1.sfs into a sandbox game, wait for the main menu, then run:

    python run-set-down.py --folder <your sandbox game>

It does what a player does, in the same order: load the save, open the construction panel and pick the Place tool,
take the strut out of Récas's inventory and set it down, then take the two batteries, the solar panels and the two
wheels off the crane and set each down, on the ground around Récas, the wheels last. The clicks are those of a
window of 1280 x 720 pixels, the camera 16 m from Récas, heading -20 deg, pitch 45 deg. Then it waits until every
part lies still, records each with KSP Diag - Landed Vessel (Highest: how far above where it was set down it went,
the jump of a wheel among them), reads whether each wheel touches the ground, saves the game, and reads the save
back from the disk.

Its output is the raw log of ksptest.py: one section per step, one JSON entry per reading.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
import ksptest  # noqa: E402
import loneparts  # noqa: E402

# The parts on the crane of lone-parts-mun-1, by persistent id (list_parts), in the order they are set down, after
# the strut of Récas's inventory: the two batteries, the solar panels, the two wheels.
CRANE_PARTS = [129149390, 1721380406, 475734837, 1389039191, 3086203544]
INVENTORY_PART = "strutCube"
# Where each part is set down, in pixels of the window, the strut first: around Récas, away from the crane.
SPOTS = [(760, 270), (880, 320), (900, 430), (800, 500), (680, 480), (760, 380)]
CAMERA = dict(distance=16, heading=-20, pitch=45)
# The top of an inventory slot lies under the mask of the time warp's "to sunrise" button, which takes the click:
# the slot is clicked this many pixels below its middle.
SLOT_BELOW_MIDDLE = 22


def set_down(spot, what):
    """Sets the part held by the mouse down at spot, as a player does: the part follows the pointer once it moves
    (held still, it stays where it was taken, red against the crane), then the click on the ground drops it."""
    for share in (0.5, 1.0):
        ksptest.call("mouse_move", x=640 + (spot[0] - 640) * share, y=400 + (spot[1] - 400) * share)
        ksptest.wait(0.3)
    held = ksptest.call("read_inventories")["held"]["part"]
    ksptest.call("mouse_click", x=spot[0], y=spot[1])
    ksptest.wait(0.5)
    tool = ksptest.call("construction_tool")
    ksptest.entry("set_down", {"part": what, "held": held, "spot": spot, "placed": tool["selectedPart"] is None})
    if tool["selectedPart"] is not None:
        raise SystemExit("%s: not set down at %s" % (what, spot))


def main():
    parser = ksptest.arguments(__doc__.splitlines()[0])
    parser.add_argument("--save", default="lone-parts-mun-1", help="the save it starts from, without .sfs")
    parser.add_argument("--saved", default="lone-parts-mun-2", help="the save it writes, without .sfs")
    options = parser.parse_args()
    ksptest.connect(options.port)

    ksptest.section("load")
    ksptest.open_game(options.folder)
    ksptest.call("load_save", folder=options.folder, save=options.save)
    ksptest.call("set_target")
    ksptest.call("landedvessel_clear")
    ksptest.call("landedvessel_show_window", visible=False)
    ksptest.call("set_camera", **CAMERA)
    ksptest.read("list_vessels")

    ksptest.section("set down")
    ksptest.read("construction_tool", panel="open", tool="place")
    ksptest.wait(2)
    inventory = ksptest.read("read_inventories")["inventories"][0]
    slot = [s for s in inventory["slots"] if s.get("part") == INVENTORY_PART][0]
    ksptest.call("mouse_click", x=slot["x"], y=slot["y"] + SLOT_BELOW_MIDDLE)
    ksptest.wait(1)
    set_down(SPOTS[0], INVENTORY_PART)
    for spot, part in zip(SPOTS[1:], CRANE_PARTS):
        located = ksptest.call("locate_part", part=part)
        ksptest.call("mouse_click", x=located["point"]["x"], y=located["point"]["y"])
        ksptest.wait(0.7)
        set_down(spot, located["title"])
    ksptest.call("construction_tool", panel="close")

    ksptest.section("rest")
    ksptest.wait_for_rest(least=15, most=150)

    ksptest.section("records")
    loneparts.record_parts()

    ksptest.section("save")
    ksptest.save_game(options.folder, options.saved)

    ksptest.finish(options)


if __name__ == "__main__":
    main()
