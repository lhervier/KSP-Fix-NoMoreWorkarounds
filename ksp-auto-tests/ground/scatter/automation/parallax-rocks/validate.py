"""Validates the results of "Checking the scatter: a rock of Parallax" from the Markdown of extract.py alone.

    python extract.py rocks-parallax-fix.txt rocks-parallax-fix.log.gz > out.md
    python validate.py out.md --install parallax-fix

--install names the install the run was played in, and so the claims checked:

    parallax-stock    without this mod: the craft stays on its rock, and the rock comes back at another height at
                      every load, with the ground of stock it hangs from
    parallax-fix      with this mod as installed: the craft stays on its rock, the rock and the craft come back at
                      the same place, and the ground KSP computes under them does not move

One PASS or FAIL per claim, exit code 0 when every claim passes. The claims marked (fix) are what this mod promises:
the results of a run without it, checked with --install parallax-fix, fail on those only; any other failing means
the protocol is broken. Python 3 alone.
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from scatter import ksptest  # noqa: E402
import scatter  # noqa: E402


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("markdown", help="what extract.py wrote")
    parser.add_argument("--install", required=True, choices=scatter.PARALLAX_INSTALLS)
    options = parser.parse_args()
    with open(options.markdown, encoding="utf-8") as f:
        tables = ksptest.read_tables(f.read())
    checks = ksptest.Checks()
    scatter.validate_rock(tables, options.install, checks)
    checks.exit()


if __name__ == "__main__":
    main()
