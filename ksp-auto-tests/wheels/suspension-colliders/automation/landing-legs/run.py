"""Plays the protocol of "Kerbal Planetary Base Systems: landing legs".

It drives KSP through KSP-Util-MCPServer, as the run.py of lone-wheel does. Set the install up first (_setup/setup.py
once, then setup.py here with the same --install), then run:

    python run.py --install kpbs-stock --log landing-legs-kpbs-stock.log.gz > landing-legs-kpbs-stock.txt

It launches each lander on the runway, twice; waits 5 s, samples it for 20 s (sample_members), reads its four legs; then
sets it down on a slope (set_position, the Set Position of the cheat menu) and does the same there.

Its output is the raw log of ksptest.py: one JSON entry per reading. extract.py reads it with the KSP.log of the session
(--log).
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import suspensioncolliders  # noqa: E402

if __name__ == "__main__":
    suspensioncolliders.run_legs_main(__doc__.splitlines()[0])
