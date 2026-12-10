"""Plays "BurstPQS: the campaigns, the statics" (loading the same save): the protocol of "Checking the statics: loading
the same save" BurstPQS installed.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but
Python 3: no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the
same --install), then run:

    python run.py --install burstpqs-stock --log loads-burstpqs-stock.log.gz > loads-burstpqs-stock.txt

It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running is given.

It loads statics-the-campaigns-loading-kerbin on burstpqs-stock and burstpqs-fix,
statics-the-campaigns-loading-mun on burstpqs-kk-stock and burstpqs-kk-fix: copies of the saves the loading page
loads, as published. Then the protocol of the loading page, six loads (statics.play_loads): at each, both craft read
once at rest, the one on the ground, then the one on the runway, by KSP Diag - Landed Vessel and KSP Diag - Terrain
Height, and on the Mun the colliders of KSP Diag - Colliders. It never saves the game.

Its output is the raw log of ksptest.py: two sections per load, "<series> load <n> ground" and "... runway", one JSON
entry per reading.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import statics  # noqa: E402


def main():
    parser = statics.GROUP.run_arguments(__doc__.splitlines()[0], statics.CAMPAIGNS_LOADING)
    parser.add_argument("--loads", type=int, default=6, help="how many loads of the save")
    options = parser.parse_args()
    statics.play_loads(options, statics.SAVES[statics.CAMPAIGNS_LOADING][options.install])


if __name__ == "__main__":
    main()
