"""Validates the results of "Checking other screen sizes and interface scales: 1920 x 1080, interface at 150 %", from
the Markdown of extract.py alone.

    python validate.py out.md --install fix

--install names the install the run was played in, and so the claims checked. stock shows the defects of DEFECTS in
constructiontoolbar.py for this page (the clicks on the Place tool lost to the drawer, the drawer below the time
display, the time display over the construction mode with the next alarm shown); with this mod, every tool and the
list respond, and the drawer opens from the time display alone. The claims marked (fix) are those defects: the results
of a run without this mod, checked with --install fix, fail on those only; any other failing means the protocol is
broken.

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
    constructiontoolbar.check_common(checks, tables, "window-1080-interface-150", options.install)
    constructiontoolbar.check_protocols(checks, tables, "window-1080-interface-150", options.install)
    checks.exit()


if __name__ == "__main__":
    main()
