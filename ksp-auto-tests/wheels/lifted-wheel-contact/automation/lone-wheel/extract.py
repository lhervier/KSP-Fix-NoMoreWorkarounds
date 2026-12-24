"""Extracts the results of "Checking the culprit: a lone wheel on the Mun" from the raw log of run.py and the KSP.log of
its session, as Markdown.

    python extract.py lone-wheel-stock.txt lone-wheel-stock.log.gz > out.md

First the tables the page sums up: a row per load and wheel (how high it went, how many times its tyre left the ground,
the physics steps it lay on its bracket alone, how many of them read SUB_ORBITAL, what the save says of it), then what
the save says of the other parts. Then a section the page does not show (validate.py reads both): what KSP.log says, the
samples taken. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import liftedwheelcontact  # noqa: E402

if __name__ == "__main__":
    liftedwheelcontact.extract_main(liftedwheelcontact.LONE)
