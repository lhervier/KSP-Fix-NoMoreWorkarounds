"""Plays the protocol of "Checking parts lying alone: a wheel dropped in EVA construction": from
lone-parts-wheel-drop, Récas takes a wheel off the crane and sets it down on the ground of the Mun, again and again,
the wheel recorded once it has come to rest.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but
Python 3: no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the
same --install), then run:

    python run.py --install stock --log drops-stock.log.gz > drops-stock.txt
    python run.py --install fix --log drops-fix.log.gz > drops-fix.txt

--install names the install KSP runs; both load lone-parts-wheel-drop. It starts KSP from KSPDIR when none answers, and
quits it at the end unless --keep-running is given.

For each drop it does what a player does, in the same order: load the save, open the construction panel and pick
the Place tool, take the wheel off the crane and set it down on the ground beside Récas, always the same wheel at the
same spot. The clicks are those of a window of 1280 x 720 pixels, the camera 16 m from Récas, heading -20 deg,
pitch 45 deg. Then it waits until the wheel lies still, records it with KSP Diag - Landed Vessel (Highest: how far
above where it was set down it went; Moved: where it came to rest, from there), and reads whether it touches the
ground on its tyre. It never saves the game.

Its output is the raw log of ksptest.py: one section per drop, one JSON entry per reading. extract.py reads it with
the KSP.log of the session (--log), which tells which of this mod's fixes were installed.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from loneparts import ksptest  # noqa: E402
import loneparts  # noqa: E402

# The wheel taken off the crane of lone-parts-wheel-drop, by persistent id (list_parts), and where it is set down, in
# pixels of the window: the spot of the last wheel of _setup/run-set-down.py, beside Récas, away from the crane.
WHEEL = 3086203544
SPOT = (760, 380)


def main():
    parser = loneparts.run_arguments(__doc__.splitlines()[0], "wheel-drop")
    parser.add_argument("--drops", type=int, default=5, help="how many drops")
    options = parser.parse_args()
    save = options.save or loneparts.SAVES["wheel-drop"][options.install]
    ksptest.begin(options)

    ksptest.open_game(options.folder)
    for drop in range(1, options.drops + 1):
        ksptest.section("drop %d" % drop)
        ksptest.call("load_save", folder=options.folder, save=save)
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
