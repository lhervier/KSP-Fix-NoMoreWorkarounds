"""Plays the protocol of "Checking the culprit: a rover softened onto its end-stops".

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but Python 3:
no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the same
--install), then run:

    python run.py --install stock --log softened-stock.log.gz > softened-stock.txt

--install names the install KSP runs: stock (without this mod) or fix (with it, as installed). Both load
end-stop-slide-rover-save-again (a rover of 2.4 t on four TR-2L wheels at rest on flat ground near the
space centre), from the game end-stop-slide.

It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running is given.

It does what a player does: load the save, wait until the rover lies still, then soften its springs step by step,
each held 6 s: without this mod, Spring Strength of each symmetry pair of wheels, in their windows (Spring/Damper set
by hand), from the springs the game gives down to 0.05; with it, a mass typed in its Suspensions window, then Auto,
from 1.2 t down to 0.01 t, the last with a compression of 99 %. It samples the rover and its wheels at every other
physics step all along (sample_members): how deep each suspension is, the load each tyre reads, the rover's speed,
mass and gravity.

Its output is the raw log of ksptest.py: one section per scene, one JSON entry per reading. extract.py reads it with the
KSP.log of the session (--log).
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import endstopslide  # noqa: E402

if __name__ == "__main__":
    endstopslide.run_main(__doc__.splitlines()[0], endstopslide.SOFTENED)
