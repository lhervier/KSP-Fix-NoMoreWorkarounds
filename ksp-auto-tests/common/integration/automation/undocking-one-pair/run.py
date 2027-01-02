"""Plays the protocol of "Integration: one pair of two undocked".

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but Python 3:
no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the same
--install), then run:

    python run.py --install fix --log undocking-one-pair-fix.log.gz > undocking-one-pair-fix.txt

--install names the install KSP runs: fix, this mod as installed, the only one this page is played in. It launches
UndockBouncer, then DecoupleBouncer, from the game integration, three times each. It starts KSP from KSPDIR when none
answers, and quits it at the end unless --keep-running is given.

Each time, once the craft stands still on the launch pad, it lets one of its two attachments go, as a player does (the
action group 1 undocks a pair of ports, the next stage fires the decoupler), and samples the craft for 8 seconds.

Its output is the raw log of ksptest.py: one section per trial, one JSON entry per reading. extract.py reads it with the
KSP.log of the session (--log).
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import onepair  # noqa: E402

if __name__ == "__main__":
    onepair.run_main(__doc__.splitlines()[0])
