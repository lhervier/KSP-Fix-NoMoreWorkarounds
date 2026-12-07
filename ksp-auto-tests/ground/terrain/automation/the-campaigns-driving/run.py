"""Plays "BurstPQS: the campaigns" (driving on while the world moves): the protocol of "Checking the ground:
driving on while the world moves" on Kerbin, BurstPQS installed.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but
Python 3: no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the
same --install), then run:

    python run.py --install burstpqs-fix --log shifts-burstpqs-fix.log.gz > shifts-burstpqs-fix.txt

It loads terrain-the-campaigns-driving-kerbin, the save of the driving page under another name, once, and drives
the rover due south through shifts of the floating origin (--shifts), reading the ground on a spot just before each
shift, then on that same spot again once the origin has shifted, in KSP Diag - Terrain Height and KSP Diag -
Floating Origin (terrain.play_shifts). It starts KSP from KSPDIR when none answers, and quits it at the end unless
--keep-running is given. It never saves the game.

Its output is the raw log of ksptest.py: one section per line, "shift <n> line <k>", one JSON entry per reading,
the position of the rover included.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import terrain  # noqa: E402


def main():
    parser = terrain.GROUP.run_arguments(__doc__.splitlines()[0], terrain.CAMPAIGNS_DRIVING)
    parser.add_argument("--shifts", type=int, default=3, help="how many shifts of the origin")
    parser.add_argument("--before", type=float, default=499.0,
                        help="how far from the origin the rover stops for line 1, in metres (under %g)"
                             % terrain.SHIFT_M)
    parser.add_argument("--tolerance", type=float, default=0.05,
                        help="how close to the spot of line 1 the rover stops for line 2, in metres")
    options = parser.parse_args()
    terrain.play_shifts(options, terrain.SAVES[terrain.CAMPAIGNS_DRIVING][options.install][0])


if __name__ == "__main__":
    main()
