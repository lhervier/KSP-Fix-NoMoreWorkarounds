"""Plays the protocol of "Checking the culprit: a lander dropped onto its end-stops".

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but Python 3:
no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the same
--install), then run:

    python run.py --install stock --log lander-stock.log.gz > lander-stock.txt

--install names the install KSP runs: stock (without this mod) or fix (with it, as installed). Both load
end-stop-slide-lander-save-again (a lander of 1.5 t on four LT-1 legs hanging from three launch clamps on
the runway), from the game end-stop-slide.

It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running is given.

It does what a player does: load the save; with this mod, soften the springs in its Suspensions window (0.01 t typed,
shared by the centre of mass, compression 99 %, then Auto), the save holding them at their softest without it; then
stage, as the space bar does: the clamps let the lander go, and it falls 4.6 m onto its legs. It samples the lander
and its legs at every other physics step for 14 s from just before (sample_members): its velocity, its axes, its mass
and gravity, how deep each leg is (1 on its end-stop, the LT-1's offset counted) and the load each foot reads.

Its output is the raw log of ksptest.py: one section per scene, one JSON entry per reading. extract.py reads it with the
KSP.log of the session (--log).
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import endstopslide  # noqa: E402

if __name__ == "__main__":
    endstopslide.run_main(__doc__.splitlines()[0], endstopslide.LANDER_PAGE)
