"""Plays the protocol of "Features: a broken wheel".

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but Python 3:
no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here), then run:

    python run.py --install fix --log broken-wheel-fix.log.gz > broken-wheel-fix.txt

It loads fixed-tuning-broken-wheel: a rover of a quarter of a ton on four RoveMax S2 wheels at rest on Eve, in automatic,
one of its wheels broken. It reads the Suspensions window and each wheel.

It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running is given. Its output is the
raw log of ksptest.py: one section per scene, one JSON entry per reading. extract.py reads it with the KSP.log of the
session (--log).
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import automatic  # noqa: E402

if __name__ == "__main__":
    automatic.run_main(__doc__.splitlines()[0], automatic.BROKEN)
