"""Plays the protocol of "Features: a change of spring spread over time".

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but Python 3:
no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here), then run:

    python run.py --install fix --log ramp-fix.log.gz > ramp-fix.txt

It loads fixed-tuning-light-rover-eve-save-again (a rover of a quarter of a ton on four RoveMax S2 wheels at rest on Eve),
from the game fixed-tuning. It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running
is given.

It does what a player does: load the save, then in its Suspensions window raise the rover's springs from
29.5 to 600 kN/m at once with the slider. From half a second before, it reads at every physics step each wheel's
spring as the wheel holds it, whether the wheel is broken, and the rover's speed and parts.

Its output is the raw log of ksptest.py: one section per scene, one JSON entry per reading. extract.py reads it with the
KSP.log of the session (--log).
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import fixedtuning  # noqa: E402

if __name__ == "__main__":
    fixedtuning.run_main(__doc__.splitlines()[0], fixedtuning.RAMP)
