"""Plays "BurstPQS: the campaigns, the statics" (scene changes): the protocol of "Scene changes" BurstPQS installed.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but
Python 3: no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the
same --install), then run:

    python run.py --install burstpqs-career-stock --log scenes-burstpqs-career-stock.log.gz > scenes-burstpqs-career-stock.txt

It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running is given.

It opens the career game statics-career at the space centre, and plays the protocol of the scene changes page
(statics.play_scene_changes): Diag3-Rocket launched onto the launchpad, then every way of leaving the flight and
coming back to it (reverts, quickloads, the buildings of the space centre and the tracking station, the VAB, a
recovery, the main menu), Diag3-Rover launched onto the runway and put around the Mun, and Switch To the rocket; the
launchpad or the runway under the craft recorded at each arrival.

Its output is the raw log of ksptest.py: one section per step, one JSON entry per reading of the game.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import statics  # noqa: E402


def main():
    parser = statics.GROUP.run_arguments(__doc__.splitlines()[0], statics.CAMPAIGNS_SCENES)
    options = parser.parse_args()
    statics.play_scene_changes(options)


if __name__ == "__main__":
    main()
