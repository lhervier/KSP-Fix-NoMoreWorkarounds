"""Plays the protocol of "Checking the culprit: a landing leg swung against a fuel tank".

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but Python 3:
no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the same
--install), then run:

    python run.py --install stock --log tank-graze-stock.log.gz > tank-graze-stock.txt

--install names the install KSP runs: stock (without this mod) or fix (with it, as installed). Both play
fixed-tuning-tank-graze (an FL-T400 tank standing on the runway, docked to a probe of about 400 kg with an F-12 rotation servo and an LT-2 landing leg on it; it needs Breaking Ground), in the game fixed-tuning.

It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running is given.

It does what a player does, ten times in a row, the save loaded before each: undock the two vessels with the
Undock button of the port that offers it, switch to SuspensionBounceCulprit3 Probe, and set the target angle of its
F-12 servo to 179 in the servo's window: the servo swings the leg until its foot meets the side of the tank (its
suspension in automatic: this mod sets it at the first physics step, the game without it). It samples the probe and its
leg at every other physics step for 8 s from the servo set (sample_members): its speed over the ground, its vertical
speed, its parts, and whether the leg touches.

Its output is the raw log of ksptest.py: one section per scene, one JSON entry per reading. extract.py reads it with the
KSP.log of the session (--log).
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import fixedtuning  # noqa: E402

if __name__ == "__main__":
    fixedtuning.run_main(__doc__.splitlines()[0], fixedtuning.TANK)
