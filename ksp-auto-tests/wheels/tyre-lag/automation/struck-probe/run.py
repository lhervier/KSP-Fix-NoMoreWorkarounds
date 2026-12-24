"""Plays the protocol of "Checking the culprit: a probe struck by a piston".

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but Python 3:
no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the same
--install), then run:

    python run.py --install fix --log struck-probe-fix.log.gz > struck-probe-fix.txt

--install names the install KSP runs: stock (without this mod) or fix (with it, as installed). Both load
tyre-lag-struck-probe-save-again (TyreLag Probe on its three LT-05 legs, TyreLag Pusher next to it), from the game
tyre-lag. It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running is given.

It does what a player does, four times over: load the save, leave the probe alone for six seconds (and load again if
it has fallen over, which it does on stock in 4 loads out of 10), open the window of the piston and set its Target
Extension to the maximum. The piston goes at the speed of the save, 4 m/s, three times; at the fourth, that speed is
set to 10 m/s first. From just before the blow, for eight seconds, it samples the probe at every physics step
(sample_members): where it is, its speed, its lean, and for each leg whether its tyre touches the ground, where, and
the force of the tyre.

Its output is the raw log of ksptest.py: one JSON entry per reading. extract.py reads it with the KSP.log of the session
(--log).
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import tyrelag  # noqa: E402

if __name__ == "__main__":
    tyrelag.run_main(__doc__.splitlines()[0], tyrelag.PROBE)
