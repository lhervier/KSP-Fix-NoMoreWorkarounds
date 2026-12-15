"""Validates the results of "Checking the drift: a part moved at the end of a sagging arm", from the Markdown of
extract.py alone.

    python extract.py ../../checking/translate/translate-fix.txt ../../checking/translate/translate-fix.log.gz > out.md
    python validate.py out.md --install fix

--install names the install the run was played in, and so the claims checked:

    stock   without this mod: loaded again, the TD-12 comes back off its node by the sag of the arm, and by twice as
            much after a second edit
    fix     with this mod as installed: the TD-12 stays on its node, released and loaded again, edit after edit

One PASS or FAIL per claim, exit code 0 when every claim passes. The claims marked (fix) are what this mod promises:
the results of a run without it, checked with --install fix, fail on those only; any other failing means the protocol
is broken. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import constructiondrift  # noqa: E402

if __name__ == "__main__":
    constructiondrift.validate_edits(__doc__.splitlines()[0], constructiondrift.TRANSLATE)
