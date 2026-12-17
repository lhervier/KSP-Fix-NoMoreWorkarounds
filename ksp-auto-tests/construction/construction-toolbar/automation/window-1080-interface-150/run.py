"""Plays the protocol of "Checking other screen sizes and interface scales: 1920 x 1080, interface at 150 %": the
three protocols of the fix in one session (tools, drawer, alarm), in a window of 1920 x 1080, interface at 150 %
(UI_SCALE = 1.5), set in KSP's settings.cfg by setup.py.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but Python
3: no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the same
--install), then run:

    python run.py --install stock --log window-1080-interface-150-stock.log.gz > window-1080-interface-150-stock.txt

--install names the install KSP runs: stock or fix, both loading construction-toolbar-tools-save-again from the game
construction-toolbar. It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running is
given.

It does what a player does: load the save and wait until every craft lies still; read the craft and Bill's state; hide
the next alarm when the game shows it; then play the protocol, finding each object it clicks by moving the pointer
over the screen first (constructiontoolbar.py says how), and reading, at each click, what lies under the pointer, the
tool selected after it and the game's time; at each rest of the pointer, what lies under it. Each protocol loads the
save again. The mouse pointer moves: nobody may use the mouse meanwhile.

Its output is the raw log of ksptest.py: one section per protocol, one JSON entry per reading. extract.py reads it
with the KSP.log of the session (--log).
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import constructiontoolbar  # noqa: E402


def main():
    parser = constructiontoolbar.GROUP.run_arguments(__doc__.splitlines()[0], "window-1080-interface-150")
    options = parser.parse_args()
    constructiontoolbar.play(options, "window-1080-interface-150")


if __name__ == "__main__":
    main()
