"""Validates the results of "Integration: planes landing", from the Markdown of extract.py alone.

    python extract.py planes-landing-mechjeb-fix.txt planes-landing-mechjeb-fix.log.gz > out.md
    python validate.py out.md --install mechjeb-fix

--install names the install the run was played in: mechjeb-stock (without this mod) or mechjeb-fix (with it). The claims
marked (fix) are what this mod promises: the gears of both planes have a spring before they touch, though the planes were
loaded in the air; the Aeris does not bounce, nor reach the end-stops of its main gears. A run in stock
KSP fails on those only; any other failing means the protocol is broken. One PASS or FAIL per claim, exit code 0 when
every claim passes. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import planes  # noqa: E402

# The limits, above what the runs gave (two with this mod, four for the Aeris and three for the Stearwing in stock KSP).
# With this mod, the Aeris: 69 % of the travel of its main gears, never back in the air; its nose gear, 100 % as it brakes
# to a stop, is not claimed; the Stearwing: 41 % and 87 %, never back in the air. In stock KSP, the Aeris goes to its end-stops, 99 to 103 %, and is back
# in the air for 4.8 to 5.4 s; the Stearwing: 60 to 74 % and 93 to 97 %, never back in the air.
LIMITS = {planes.AERIS: dict(speed=(58, 62), sink=2, pushed=(90, None), air=1, promised=True),
          planes.STEARWING: dict(speed=(83, 87), sink=2, pushed=(90, 99), air=1, promised=False)}

if __name__ == "__main__":
    planes.validate_main(__doc__.splitlines()[0], LIMITS)
