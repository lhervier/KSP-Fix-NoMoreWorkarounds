"""Plays the protocol of "Checking the culprit: switching to a craft far away": load a save flying a rover, its target a
capsule landed 1.97 km away, then switch to the capsule, round after round.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but
Python 3: no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the
same --install), then run:

    python run.py --install stock --log switches-stock.log.gz > switches-stock.txt

It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running is given. Each round loads
terrain-switching, which opens on the rover with the capsule as its target, loaded but packed, held where the save
put it; it records in both instruments, KSP Diag - Landed Vessel and KSP Diag - Terrain Height, three seconds after
the scene opens (line 1). Then it switches to the capsule as the ] key does, waits four seconds and for the digits of
both instruments to stop moving, and records again (line 2). It never saves the game.

Its output is the raw log of ksptest.py: one section per line, "round <n> line <k>", one JSON entry per reading.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import terrain  # noqa: E402


def main():
    parser = terrain.GROUP.run_arguments(__doc__.splitlines()[0], "switching")
    parser.add_argument("--rounds", type=int, default=6, help="how many rounds")
    options = parser.parse_args()
    terrain.play_switches(options, terrain.SAVES["switching"][options.install][0])


if __name__ == "__main__":
    main()
