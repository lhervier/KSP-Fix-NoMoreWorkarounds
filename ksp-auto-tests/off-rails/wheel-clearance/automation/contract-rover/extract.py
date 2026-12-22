"""Extracts the results of "Checking a contract's rover with ReStock" from the raw log of run.py and the KSP.log of
its session, as Markdown.

    python extract.py contract-rover-restock-stock.txt contract-rover-restock-stock.log.gz > out.md

First the table of each save, a row per trial, which the page sums up: how far the game moved the rover up to set it
down, what this mod did, the top speed, how high the rover went, how far it leaned, its wheels and parts at the end.
Then a section the page does not show (validate.py reads both): what KSP.log says, the samples taken. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import wheelclearance  # noqa: E402

if __name__ == "__main__":
    wheelclearance.extract_main(wheelclearance.ROVER)
