"""Validates the results of "Parallax: a rock that comes and goes" from the Markdown of extract.py alone.

    python extract.py flips-parallax-colliders-fix.txt flips-parallax-colliders-fix.log.gz > out.md
    python validate.py out.md --install parallax-colliders-fix

--install names the install the run was played in, both saves played in it, Parallax Continued as released:

    parallax-colliders-stock    without this mod: the rock under the kerbal of both saves grows at some loads and not
                                at others
    parallax-colliders-fix      with this mod as installed: the rock of rock-flips-mun-bob there at every load (fix);
                                the rock of rock-flips-nmw still at some loads and not at others: this mod alone is
                                not enough

Once pull request #175 of Parallax is in a release, the page moves to Checked and the claim on rock-flips-nmw with this
mod turns round: the rock there at every load.

One PASS or FAIL per claim, exit code 0 when every claim passes. Python 3 alone.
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
    parser.add_argument("--install", required=True, choices=scatter.PARALLAX_COLLIDERS_INSTALLS)
    options = parser.parse_args()
    with open(options.markdown, encoding="utf-8") as f:
        tables = ksptest.read_tables(f.read())
    checks = ksptest.Checks()
    scatter.validate_flips(tables, options.install, checks)
    checks.exit()


if __name__ == "__main__":
    main()
