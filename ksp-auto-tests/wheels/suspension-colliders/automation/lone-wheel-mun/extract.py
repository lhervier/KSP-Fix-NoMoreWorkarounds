"""Extracts the results of "A lone wheel on the Mun" from the raw log of run.py and the KSP.log
of its session, as Markdown.

    python extract.py lone-wheel-mun-stock.txt lone-wheel-mun-stock.log.gz > out.md

First the table the page shows, a row per load, wheel and sampling: its spring and damper, its top vertical speed, how
far it goes up and down and how often, the share of the steps its tyre touches the ground, its compression, its lean,
over the last 15 s of the 60 s sampled from the load; and, from its first sample, the highest it went and where it
ends. Then a section the page does not show (validate.py reads both): what KSP.log says, the samples taken. Python 3
alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import suspensioncolliders  # noqa: E402

if __name__ == "__main__":
    suspensioncolliders.extract_main(suspensioncolliders.MUN)
