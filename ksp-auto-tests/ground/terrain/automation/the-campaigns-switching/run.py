"""Plays "BurstPQS: the campaigns" (switching to a craft far away): the protocol of "Checking the culprit:
switching to a craft far away" on Kerbin, BurstPQS installed.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but
Python 3: no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the
same --install), then run:

    python run.py --install burstpqs-fix --log switches-burstpqs-fix.log.gz > switches-burstpqs-fix.txt

It loads terrain-the-campaigns-switching, the save of the switching page under another name, again and again (--rounds),
flying the rover, records in KSP Diag - Landed Vessel and KSP Diag - Terrain Height, switches to the capsule and
records again (terrain.play_switches). It starts KSP from KSPDIR when none answers, and quits it at the end
unless --keep-running is given. It never saves the game.

Its output is the raw log of ksptest.py: one section per line, "round <n> line <k>", one JSON entry per reading.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import terrain  # noqa: E402


def main():
    parser = terrain.GROUP.run_arguments(__doc__.splitlines()[0], terrain.CAMPAIGNS_SWITCHING)
    parser.add_argument("--rounds", type=int, default=6, help="how many rounds")
    options = parser.parse_args()
    terrain.play_switches(options, terrain.SAVES[terrain.CAMPAIGNS_SWITCHING][options.install][0])


if __name__ == "__main__":
    main()
