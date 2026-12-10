"""Validates the results of "BurstPQS: the campaigns, the statics" (loading the same save) from the Markdown of
extract.py alone.

    python extract.py ../../non-regression/burst-pqs/the-campaigns/loads-burstpqs-kk-fix.txt ../../non-regression/burst-pqs/the-campaigns/loads-burstpqs-kk-fix.log.gz > out.md
    python validate.py out.md --install burstpqs-kk-fix

--install names the install the run was played in, and so the claims checked: those the page of the protocol checks
on its install of the same name without burstpqs- (statics.campaigns_install: burstpqs-kk-fix checks the claims of
kk-fix), with the same thresholds; then those of every page of BurstPQS (terrain.check_burstpqs): BurstPQS loaded
and building each body played, and, with this mod, its Terrain fix leaving each to BurstPQS.

    burstpqs-stock     Kerbin and the runway of the KSC, BurstPQS installed, without this mod
    burstpqs-fix       the same, with this mod as installed
    burstpqs-kk-stock  the Mun and a runway placed by Kerbal Konstructs, BurstPQS installed, without this mod
    burstpqs-kk-fix    the same, with this mod as installed

One PASS or FAIL per claim, exit code 0 when every claim passes. The claims marked (fix) are what this mod promises:
the results of a run without it, checked as one with it, fail on those only; any other failing means the protocol is
broken. Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import statics  # noqa: E402

if __name__ == "__main__":
    statics.validate_campaign(statics.CAMPAIGNS_LOADING, __doc__.splitlines()[0])
