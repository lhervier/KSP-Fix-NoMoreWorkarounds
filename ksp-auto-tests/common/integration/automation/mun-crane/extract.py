"""Extracts the results of "Integration: a crane on the Mun" from the raw log of run.py and the KSP.log of its session,
as Markdown.

    python extract.py mun-crane-fix.txt mun-crane-fix.log.gz > out.md

The tables the page shows, stage by stage: the parts and the speed, the shape, the place on the Mun, the robotic
parts, the Suspensions window, the legs and wheels. Then what KSP.log says, which the page does not show (validate.py
reads both). Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import integration  # noqa: E402

if __name__ == "__main__":
    integration.extract_main(integration.MUN_CRANE)
