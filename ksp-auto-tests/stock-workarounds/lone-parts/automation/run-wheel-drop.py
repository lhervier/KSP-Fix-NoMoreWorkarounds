"""Plays "The protocol: a wheel dropped in EVA construction": from lone-parts-mun-1, Récas takes a wheel off the crane
and sets it down on the ground of the Mun, again and again, the wheel recorded once it has come to rest.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but
Python 3: no AI, no package to install. Start KSP with KSP-Util-MCPServer and KSP Diag - Landed Vessel installed
(and this mod, or not, as the install of the run asks), copy lone-parts-mun-1.sfs into a sandbox game, wait for the
main menu, then run:

    python run-wheel-drop.py --folder <your sandbox game> --drops 5

For each drop it does what a player does, in the same order: load the save, open the construction panel and pick
the Place tool, take the wheel off the crane and set it down on the ground beside Récas, always the same wheel at the
same spot. The clicks are those of a window of 1280 x 720 pixels, the camera 16 m from Récas, heading -20 deg,
pitch 45 deg. Then it waits until the wheel lies still, records it with KSP Diag - Landed Vessel (Highest: how far
above where it was set down it went; Moved: where it came to rest, from there), and reads whether it touches the
ground on its tyre. It never saves the game.

Its output is the raw log of ksptest.py: one section per drop, one JSON entry per reading. Keep the KSP.log of the
session next to it: extract-wheel-drop.py reads in it which of this mod's fixes were installed.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
import ksptest  # noqa: E402
import loneparts  # noqa: E402

# The wheel taken off the crane of lone-parts-mun-1, by persistent id (list_parts), and where it is set down, in
# pixels of the window: the spot of the last wheel of run-set-down.py, beside Récas, away from the crane.
WHEEL = 3086203544
SPOT = (760, 380)


def main():
    parser = ksptest.arguments(__doc__.splitlines()[0])
    parser.add_argument("--save", default="lone-parts-mun-1", help="the save loaded, without .sfs")
    parser.add_argument("--drops", type=int, default=5, help="how many drops")
    options = parser.parse_args()
    ksptest.connect(options.port)

    ksptest.open_game(options.folder)
    for drop in range(1, options.drops + 1):
        ksptest.section("drop %d" % drop)
        ksptest.call("load_save", folder=options.folder, save=options.save)
        ksptest.call("set_target")
        ksptest.call("landedvessel_clear")
        ksptest.call("landedvessel_show_window", visible=False)
        ksptest.call("set_camera", **loneparts.CAMERA)
        ksptest.call("construction_tool", panel="open", tool="place")
        ksptest.wait(2)
        located = ksptest.call("locate_part", part=WHEEL)
        ksptest.call("mouse_click", x=located["point"]["x"], y=located["point"]["y"])
        ksptest.wait(0.7)
        loneparts.set_down(SPOT, located["title"])
        ksptest.call("construction_tool", panel="close")
        # The wheel alone, not the crane: on stock it keeps swaying at a few mm/s long after the wheel lies still.
        ksptest.wait_for_rest(least=15, most=150, ids=loneparts.lone_parts())
        loneparts.record_parts()

    ksptest.finish(options)


if __name__ == "__main__":
    main()
