"""Sets up the install of KSPDIR for every page of Fixed Tuning: the sandbox game, its craft, the saves made without
this mod, and the save a script makes again with this mod, validated.

    python setup.py                     every step, one after the other
    python setup.py --step 2            one step only

The steps, KSP closed at the start of each (a step that plays starts KSP from KSPDIR and quits it at its end):

    1   the game fixed-tuning, its persistent.sfs from fixed-tuning-rover-eve, the saves made without this mod (no
        script makes them): fixed-tuning-rover-eve (a rover of a quarter of a ton on four RoveMax S2 wheels at rest on
        Eve), fixed-tuning-tank-graze (an FL-T400 tank on the runway docked to a probe with an F-12 servo and an LT-2
        leg) and fixed-tuning-loaded-in-flight (the Aeris 3A in the air); two saves of other groups the pages of
        automatic load, integration-mun-crane and damper-bounce-landing-leg-save-again; fixed-tuning-broken-wheel (the
        rover saved again, one wheel then broken, made once with this mod); and the crafts
        fixed-tuning-probe.craft and fixed-tuning-tall-lander.craft in Ships/VAB. A game already there is kept, its
        saves written again. It changes nothing but saves/.
    2   with this mod (../mods-fix.txt): fixed-tuning-rover-eve-save-again, the rover saved again once at rest with
        this mod, what this mod wrote into the save taken out (run-save-again.py)

The tank's save is loaded as made: the game docks its two vessels again as it loads, and a save made again would hold
one vessel where it holds two. The plane's is too: it is in the air.

With --pages (run-all.py gives the pages it plays, each on its install), a step is skipped when none of them loads its
save. Step 2 writes the settings.cfg of the tests and puts the mods of the install fix into GameData: CKAN's by its
line, ours built from their clone when it lies next to the clone of this mod, taken from their GitHub release otherwise
(--from-github: always). With --no-install, it only checks that GameData holds ours as its list says. Each page's
setup.py then puts the mods of its own install. It asks before changing anything (--yes: it does not).

Step 2 writes into --out its raw log (rover-eve-save-again.txt), the KSP.log of its session (.log.gz), the Markdown of
its extraction (.md) and the save it made (.sfs.zip), and stops when the validation of that save fails: a craft not at
rest or missing, a suspension whose setting changed. Python 3 alone, and CKAN.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import fixedtuning  # noqa: E402

if __name__ == "__main__":
    fixedtuning.construction.setup_main(fixedtuning, __doc__.splitlines()[0], HERE)
