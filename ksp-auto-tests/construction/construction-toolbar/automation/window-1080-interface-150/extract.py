"""Extracts the results of "Checking other screen sizes and interface scales: 1920 x 1080, interface at 150 %" from
the raw log of run.py and the KSP.log of its session, as Markdown.

    python extract.py ../../checking/window-1080-interface-150/window-1080-interface-150-stock.txt
        ../../checking/window-1080-interface-150/window-1080-interface-150-stock.log.gz > out.md

First the tables the page shows: for each protocol, its steps, with what lies under the pointer, the tool selected
after a click and what the game's time did. Then a section the page does not show, for the non-regression tests only
(validate.py reads both): what KSP.log says, each load, what the script found on the screen. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import constructiontoolbar  # noqa: E402

if __name__ == "__main__":
    constructiontoolbar.extract(sys.argv[1], sys.argv[2], "window-1080-interface-150")
