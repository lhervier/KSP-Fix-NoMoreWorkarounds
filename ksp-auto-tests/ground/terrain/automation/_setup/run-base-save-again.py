"""Makes terrain-a-base-on-the-ground-save-again-kerbin, with this mod: terrain-a-base-on-the-ground-kerbin, the base
of Kerbal Planetary Base Systems made on stock, loaded with this mod, and saved again once the base has come to rest
on this mod's ground. Step 2 of setup.py, which runs it.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but
Python 3: no AI, no package to install. setup.py sets the install up (kpbs-fix: Kerbal Planetary Base Systems and
this mod as installed), then runs:

    python run-base-save-again.py --log base-save-again.log.gz > base-save-again.txt

It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running is given.

It does what a player does: load the save, wait until the base lies still, then save the game. Before saving, it
waits until the live line of KSP Diag - Landed Vessel stops moving and records it (Moved: where the base came to
rest, from where the save put it; Highest: how far above that it went), and KSP Diag - Terrain Height. Then it reads
the save back from the disk.

Its output is the raw log of ksptest.py: one section per step, one JSON entry per reading.
extract-base-save-again.py reads it with the KSP.log of the session (--log), which tells that this mod's fix was
installed and that Kerbal Planetary Base Systems ran.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import terrain  # noqa: E402
from terrain import ksptest  # noqa: E402


def main():
    parser = ksptest.arguments(__doc__.splitlines()[0], folder=terrain.GAMES["kpbs-fix"])
    parser.add_argument("--save", default=terrain.BASE_STOCK, help="the save it starts from, without .sfs")
    parser.add_argument("--saved", default=terrain.BASE_SAVED_AGAIN, help="the save it writes, without .sfs")
    options = parser.parse_args()
    ksptest.begin(options)

    ksptest.section("load")
    ksptest.open_game(options.folder)
    ksptest.read("load_save", folder=options.folder, save=options.save)
    for instrument in terrain.INSTRUMENTS:
        ksptest.call(instrument + "_clear")
        ksptest.call(instrument + "_show_window", visible=False)

    ksptest.section("rest")
    ksptest.wait_for_rest(speed=0.005, least=15, most=120)

    ksptest.section("records")
    ksptest.entry("digits", {i: terrain.wait_for_digits(i) for i in terrain.INSTRUMENTS})
    for instrument in terrain.INSTRUMENTS:
        ksptest.read(instrument + "_record")

    ksptest.section("save")
    ksptest.save_game(options.folder, options.saved)

    ksptest.finish(options)


if __name__ == "__main__":
    main()
