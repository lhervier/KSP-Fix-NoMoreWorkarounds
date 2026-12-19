"""Plays the protocol of "A rover on its end-stops after a time warp".

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but Python 3:
no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the same
--install), then run:

    python run.py --install stock --log warp-stock.log.gz > warp-stock.txt

--install names the install KSP runs: stock (without this mod) or fix (with it, as installed). Both load
end-stop-slide-rover-slope-save-again (a rover of 2.4 t on four TR-2L wheels braked on a slope of about 20
degrees west of the space centre), from the game end-stop-slide.

It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running is given.

It does what a player does: load the save, soften the rover's springs onto its end-stops (without this mod,
Spring Strength 0.3 by hand in the wheels' windows; with it, 0.01 t typed in its Suspensions window, shared by the
centre of mass, compression 33 %, then Auto), wait 3 s, and warp the time on rails for 60 s, as Warp To does. It
samples the rover and its wheels at every other physics step for 30 s once back to normal time (sample_members).

Its output is the raw log of ksptest.py: one section per scene, one JSON entry per reading. extract.py reads it with the
KSP.log of the session (--log).
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import endstopslide  # noqa: E402

if __name__ == "__main__":
    endstopslide.run_main(__doc__.splitlines()[0], endstopslide.WARP)
