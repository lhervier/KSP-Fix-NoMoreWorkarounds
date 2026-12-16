"""Validates the results of "Walking along the crane", from the Markdown of extract.py alone.

    python extract.py walking-along-the-crane-fix.txt walking-along-the-crane-fix.log.gz > out.md
    python validate.py out.md --install fix

The same claims on both installs, a non-regression test: Harraud is read before the walk and after each step; he
stays on the crane, more than 5 m above the ground, and never falls over; he walks from the solar panel he stands on
to the one on the other side of the docking port, and ends standing on it alone, still, landed; KSP.log
tells no contact counted once by this mod during the walk. --install tells only whether this mod must be running.

One PASS or FAIL per claim, exit code 0 when every claim passes. Python 3 alone.
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import constructionairwalk  # noqa: E402
from constructionairwalk import ksptest  # noqa: E402


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("markdown", help="what extract.py wrote")
    parser.add_argument("--install", required=True, choices=sorted(constructionairwalk.INSTALLS))
    options = parser.parse_args()
    checks = ksptest.Checks()
    constructionairwalk.check_walk_along(checks, constructionairwalk.read_markdown(options.markdown), options.install)
    checks.exit()


if __name__ == "__main__":
    main()
