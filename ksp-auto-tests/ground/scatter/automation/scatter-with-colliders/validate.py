"""Validates the results of "Kopernicus: scatter with colliders" from the Markdown of extract.py alone.

    python extract.py colliders-kopernicus-fix.txt colliders-kopernicus-fix.log.gz > out.md
    python validate.py out.md --install kopernicus-fix

--install names the install the run was played in, and so the claims checked:

    kopernicus-stock    without this mod: the collider of an object stands centimetres off the object drawn, and
                        every object is drawn elsewhere at each load
    kopernicus-fix      with this mod as installed: each collider is on its object, and every object is drawn at the
                        same place at every load

One PASS or FAIL per claim, exit code 0 when every claim passes. The claims marked (fix) are what this mod promises:
the results of a run without it, checked with --install kopernicus-fix, fail on those only; any other failing means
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
    parser.add_argument("--install", required=True, choices=scatter.KOPERNICUS_INSTALLS)
    options = parser.parse_args()
    with open(options.markdown, encoding="utf-8") as f:
        tables = ksptest.read_tables(f.read())
    checks = ksptest.Checks()
    scatter.validate_colliders(tables, options.install, checks)
    checks.exit()


if __name__ == "__main__":
    main()
