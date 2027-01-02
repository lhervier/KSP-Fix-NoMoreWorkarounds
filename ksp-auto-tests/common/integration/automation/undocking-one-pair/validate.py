"""Validates the results of "Integration: one pair of two undocked", from the Markdown of extract.py alone.

    python extract.py undocking-one-pair-fix.txt undocking-one-pair-fix.log.gz > out.md
    python validate.py out.md --install fix

One PASS or FAIL per claim, exit code 0 when every claim passes. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import onepair  # noqa: E402

# The limit, above what the runs gave (2027-01-01): 0.2 cm at most. Before End-Stop Slide left the wheels the game has just
# rebuilt alone, the craft held by two pairs of ports rose by 11.5 cm.
RISE_CM = 2

if __name__ == "__main__":
    onepair.validate_main(__doc__.splitlines()[0], RISE_CM)
