"""Plays the protocol of "A landing leg placed alone": Bill Kerman takes an LT-1 landing leg off the lander with the
Place tool of EVA construction and sets it down alone, foot down, on Kerbin; the leg is watched for 60 s.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but Python 3:
no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the same
--install), then run:

    python run.py --install stock --log landing-leg-stock.log.gz > landing-leg-stock.txt

--install names the install KSP runs: stock or fix, both loading damper-bounce-landing-leg-save-again from the game
damper-bounce.

It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running is given.

It does what a player does: load the save and wait until every craft lies still; turn the camera around Bill (12 m,
heading 17.19 deg, pitch 20 deg); open the construction panel on its Place tool; click the leg where locate_part says
the game shows it, move the pointer onto the ground in front of Bill, and click there. The leg is then a vessel of its
own: from that click, it samples it at every other physics step for 60 s (sample_members): its horizontal speed over the
ground, its altitude, whether it touches the ground, its parts. The mouse pointer moves: nobody may use the mouse
meanwhile.

Its output is the raw log of ksptest.py: one section per scene, one JSON entry per reading. extract.py reads it with the
KSP.log of the session (--log).
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import damperbounce  # noqa: E402

if __name__ == "__main__":
    damperbounce.run_main(__doc__.splitlines()[0], damperbounce.LEG)
