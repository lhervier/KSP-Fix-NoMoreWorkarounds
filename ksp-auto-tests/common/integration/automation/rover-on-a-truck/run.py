"""Plays the protocol of "Integration: a rover on a truck".

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but Python 3:
no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the same
--install), then run:

    python run.py --install fix --log rover-on-a-truck-fix.log.gz > rover-on-a-truck-fix.txt

--install names the install KSP runs: stock (without this mod) or fix (with it, as installed). Both load
integration-rover-on-a-truck from the game integration: a truck of 6 t on flat grass, a rover of 0.26 t parked on its
deck, brakes on. It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running is given.

Four scenes, the rover sampled against the truck during each: the truck left alone for 20 s; the same after an hour on
rails; the save loaded again, the truck driven 150 m at 12 m/s, then braked; the save loaded again, the truck brought
to 10 m/s, turned left for 5 s on the same circle in both installs, throttle off, then braked.

Its output is the raw log of ksptest.py: one section per scene, one JSON entry per reading. extract.py reads it with the
KSP.log of the session (--log).
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import rovertruck  # noqa: E402

if __name__ == "__main__":
    rovertruck.run_main(__doc__.splitlines()[0])
