"""Extracts the results of "Integration: planes landing" from the raw log of run.py and the KSP.log of its session, as
Markdown.

    python extract.py planes-landing-mechjeb-fix.txt planes-landing-mechjeb-fix.log.gz > out.md

The tables the page shows: each landing, how fast and where the plane touches, whether it goes back in the air, where it
stops and whole or not; then how far each landing gear is pushed in. Then what the page does not show (validate.py reads
both). Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import planes  # noqa: E402

if __name__ == "__main__":
    planes.extract_main()
