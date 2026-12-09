"""Extracts the results of "A static turning with its body" from the raw log of run.py and the KSP.log of its
session, as Markdown.

    python extract.py ../../non-regression/stock/a-static-turning-with-its-body/stock.txt ../../non-regression/stock/a-static-turning-with-its-body/stock.log.gz > out.md

First the table the page shows: body by body, the highest altitude read where KSP still turns the world with the body,
the lowest where it turns the body, and what that says. Then a section the page does not show, for the non-regression
tests only (validate.py reads both): the protocol, what KSP.log says (the statics this mod takes out of their sphere,
as KSP begins turning a body), its errors, the versions of the mods of the system, and each reading as it was read.
Python 3 alone.
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import statics  # noqa: E402

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("raw", help="the raw log of run.py")
    parser.add_argument("log", help="the KSP.log of its session (plain or .gz)")
    options = parser.parse_args()
    statics.extract_turning(options.raw, options.log)
