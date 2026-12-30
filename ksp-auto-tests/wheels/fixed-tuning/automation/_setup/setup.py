"""Sets up the install of KSPDIR for every page of Fixed Tuning: the sandbox game, its craft, the saves made without
this mod, and the saves a script makes again with this mod, validated.

    python setup.py                     every step, one after the other
    python setup.py --step 2            one step only

The steps, KSP closed at the start of each (a step that plays starts KSP from KSPDIR and quits it at its end):

    1   the game fixed-tuning, its persistent.sfs from wheels-light-rover-eve, and the saves no script makes:
        fixed-tuning-docking (a rover on the runway facing a base standing on girders, without this mod),
        fixed-tuning-loaded-in-flight (the Aeris 3A in the air, made with MechJeb, without this mod),
        fixed-tuning-broken-wheel (the light rover saved again, one wheel then broken, made once with this mod),
        integration-mun-crane (a crane on six wheels on the Mun, of the group common/integration), and, from
        ../../../common/ (shared with Damper Bounce, made without this mod), wheels-light-rover-eve (a rover of a
        quarter of a ton on four RoveMax S2 wheels at rest on Eve), wheels-landing-leg (Bill Kerman on EVA by a lander
        on Kerbin) and wheels-tank-graze (an FL-T400 tank on the runway docked to a probe with an F-12 servo and an
        LT-2 leg, loaded as made); and the craft fixed-tuning-tall-lander.craft and
        fixed-tuning-moved-load.craft in Ships/VAB. A game already there is kept, its saves written again. It changes
        nothing but saves/.
    2   with this mod (../mods-fix.txt): fixed-tuning-light-rover-eve-save-again, the rover saved again once at rest
        with this mod, what this mod wrote into the save taken out (run-save-again.py)
    3   the same for fixed-tuning-landing-leg-save-again, from wheels-landing-leg
    4   the same for fixed-tuning-docking-save-again, from fixed-tuning-docking (a rover on the runway, 11 m from a
        base standing on four girders)

The tank's save is loaded as made: the game docks its two vessels again as it loads, and a save made again would hold
one vessel where it holds two. The plane's is too: it is in the air.

With --pages (run-all.py gives the pages it plays, each on its install), a step is skipped when none of them loads its
save. Steps 2 to 4 write the settings.cfg of the tests and put the mods of the install fix into GameData: CKAN's by its
line, ours built from their clone when it lies next to the clone of this mod, taken from their GitHub release otherwise
(--from-github: always). With --no-install, it only checks that GameData holds ours as its list says. Each page's
setup.py then puts the mods of its own install. It asks before changing anything (--yes: it does not).

Steps 2 to 4 write into --out their raw log (<scene>-save-again.txt), the KSP.log of their session (.log.gz), the
Markdown of their extraction (.md) and the save they made (.sfs.zip), and stop when the validation of that save fails:
a craft not at rest or missing, a suspension whose setting changed. The saves made again of the published runs, and
the runs that made them, lie in ../../saved-again/. Python 3 alone, and CKAN.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import fixedtuning  # noqa: E402

if __name__ == "__main__":
    fixedtuning.construction.setup_main(fixedtuning, __doc__.splitlines()[0], HERE)
