"""Plays the protocol of "Checking the culprit: a rover on its end-stops".

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but Python 3:
no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the same
--install), then run:

    python run.py --install stock --log rover-stock.log.gz > rover-stock.txt

--install names the install KSP runs: stock (without this mod) or fix (with it, as installed). Both load
end-stop-slide-rover-save-again (a rover of 2.4 t on four TR-2L wheels at rest on flat ground near the
space centre), then end-stop-slide-rover-slope-save-again (the same, braked on a slope of about 20 degrees), from the game end-stop-slide.

It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running is given.

It does what a player does. On flat ground: load the save, wait until the rover lies still, soften its springs to
the softest (without this mod, Spring Strength 0.05 by hand in the wheels' windows; with it, 0.01 t typed in its
Suspensions window, shared equally, compression 99 %, then Auto), and drive the rover 800 m at 24 m/s (drive). On the
slope: load the save and soften its springs the same way (Spring Strength 0.3; 0.01 t shared by the centre of mass,
compression 33 %), brakes on. It samples the rover and its wheels at every other physics step (sample_members), for
the whole drive, for 30 s on the slope: its velocity over the ground and its axes, its mass and gravity, how deep each
suspension is and the load each tyre reads.

Its output is the raw log of ksptest.py: one section per scene, one JSON entry per reading. extract.py reads it with the
KSP.log of the session (--log).
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import endstopslide  # noqa: E402

if __name__ == "__main__":
    endstopslide.run_main(__doc__.splitlines()[0], endstopslide.ROVER_PAGE)
