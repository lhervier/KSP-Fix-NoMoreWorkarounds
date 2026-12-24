"""Validates the results of "Checking the culprit: a probe struck by a piston", from the Markdown of extract.py alone.

    python extract.py struck-probe-fix.txt struck-probe-fix.log.gz > out.md
    python validate.py out.md --install fix

--install names the install the run was played in, and so the claims checked:

    both      the probe stands before every blow, and is struck; it keeps its 6 parts; after each of the three blows at
              4 m/s, it stands
    stock     without this mod, at 4 m/s: its tyres push the most 0.25 s after the blow at least; its feet slide by
              more than 45 cm, then come back by more than 15 cm
    fix       with this mod, at 4 m/s: its tyres push the most within 0.15 s; its feet slide by less than 40 cm, then
              come back by less than 10 cm

One PASS or FAIL per claim, exit code 0 when every claim passes. The claims marked (fix) are what this mod promises: the
results of a run without it, checked with --install fix, fail on those only. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import tyrelag as tl  # noqa: E402
from construction import first  # noqa: E402

# The MCP trial (2026-12-23), at 4 m/s: on stock, the most after 0.4 s, 1 m, then 0.4 m back; with this mod, after
# 0.07 s, 0.26 m, then 0.02 m back.
LATE_MIN, IN_TIME_MAX = 0.25, 0.15
# On stock the probe hops as the save loads and does not stand at the same place before each blow: struck at 2.7 to
# 3.6 m/s, its feet slide by 0.55 to 1.12 m (2026-12-23).
SLIDES_MIN, SLIDES_MAX = 0.45, 0.4
BACK_MIN, BACK_MAX = 0.15, 0.1
STANDS_MAX = 10


def validate(checks, blows, install):
    rows = [blows.get(label, {}) for label, _ in tl.BLOWS]
    light = [blows.get(label, {}) for label, speed in tl.BLOWS if speed is None]

    def every(claim, some, column, holds, fix=False):
        values = [first(r.get(column)) for r in some]
        checks.check(claim, all(v is not None and holds(v) for v in values), fix=fix,
                     detail=", ".join("%s: %s" % (r.get("blow"), r.get(column)) for r in some))

    every("the probe stands before every blow", rows, "leans before", lambda v: v <= STANDS_MAX)
    every("every blow strikes it", rows, "speed it takes", lambda v: v > 1)
    every("it keeps its %d parts" % tl.PARTS, rows, "parts", lambda v: v == tl.PARTS)
    every("4 m/s: it stands at the end", light, "leans at the end", lambda v: v <= STANDS_MAX)
    if install in tl.WITH_THIS_MOD:
        every("4 m/s: its tyres push the most within %g s" % IN_TIME_MAX, light, "reached after",
              lambda v: v <= IN_TIME_MAX, True)
        every("4 m/s: its feet slide by less than %g m" % SLIDES_MAX, light, "feet slide by",
              lambda v: v < SLIDES_MAX, True)
        every("4 m/s: then come back by less than %g m" % BACK_MAX, light, "then come back by",
              lambda v: v < BACK_MAX, True)
        return
    every("4 m/s: its tyres push the most after %g s at least" % LATE_MIN, light, "reached after",
          lambda v: v >= LATE_MIN)
    every("4 m/s: its feet slide by more than %g m" % SLIDES_MIN, light, "feet slide by", lambda v: v > SLIDES_MIN)
    every("4 m/s: then come back by more than %g m" % BACK_MIN, light, "then come back by", lambda v: v > BACK_MIN)


if __name__ == "__main__":
    tl.validate_main(__doc__.splitlines()[0], tl.PROBE, validate)
