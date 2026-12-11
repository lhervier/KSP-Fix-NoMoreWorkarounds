"""Validates the results of "Checking the scatter density: back from a beach" from the Markdown of extract.py alone.

    python extract.py beach-fix.txt beach-fix.log.gz > out.md
    python validate.py out.md --install fix

--install names the install the run was played in: stock (without this mod) or fix (with it, as installed). One PASS
or FAIL per claim, exit code 0 when every claim passes. The claims marked (fix) are what this mod promises: the
results of a run on stock, checked with --install fix, fail on those only; any other failing means the protocol is
broken. Python 3 alone.
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from scatterdensity import ksptest  # noqa: E402
import scatterdensity  # noqa: E402


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("markdown", help="what extract.py wrote")
    parser.add_argument("--install", required=True, choices=["stock", "fix"])
    options = parser.parse_args()
    with open(options.markdown, encoding="utf-8") as f:
        tables = ksptest.read_tables(f.read())
    checks = ksptest.Checks()
    scatterdensity.validate_beach(tables, options.install, checks)
    checks.exit()


if __name__ == "__main__":
    main()
