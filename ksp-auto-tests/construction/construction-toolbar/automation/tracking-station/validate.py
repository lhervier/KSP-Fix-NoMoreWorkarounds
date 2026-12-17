"""Validates the results of "Checking the tracking station", from the Markdown of extract.py alone.

    python validate.py out.md --install fix

--install names the install the run was played in, and so the claims checked. stock and fix alike: the button greyed
with nothing selected, its click without effect; the kerbal's row selects the kerbal; the button then warps to the
morning. This mod puts nothing in the tracking station: a claim that fails means it broke something there, or the
protocol is broken.

One PASS or FAIL per claim, exit code 0 when every claim passes. Python 3 alone.
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import constructiontoolbar  # noqa: E402

from constructiontoolbar import ksptest  # noqa: E402


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("markdown", help="what extract.py wrote")
    parser.add_argument("--install", required=True, choices=sorted(constructiontoolbar.INSTALLS))
    options = parser.parse_args()
    tables = constructiontoolbar.read_markdown(options.markdown)
    checks = ksptest.Checks()
    constructiontoolbar.check_common(checks, tables, "tracking-station", options.install)
    constructiontoolbar.check_protocols(checks, tables, "tracking-station", options.install)
    checks.exit()


if __name__ == "__main__":
    main()
