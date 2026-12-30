"""Sets up the install of KSPDIR for every page of Damper Bounce: the sandbox game, the saves made without this mod,
and the saves a script makes again with this mod, validated.

    python setup.py                     every step, one after the other
    python setup.py --step 2            one step only

The steps, KSP closed at the start of each (a step that plays starts KSP from KSPDIR and quits it at its end):

    1   the game damper-bounce, its persistent.sfs from damper-bounce-heavy-rover, and the saves made without this mod
        (no script makes them): damper-bounce-heavy-rover and damper-bounce-bulldozer (a rover of 14 t at rest on
        Eve), damper-bounce-hinge-rover and damper-bounce-hinge-rover-springs-by-hand (a base held up on its hinges
        on Eve, its springs left to the game or set by hand); and, from ../../../common/ (shared with Fixed
        Tuning), wheels-landing-leg (Bill Kerman on EVA by a lander on Kerbin), wheels-light-rover-eve (a rover of a
        quarter of a ton on four RoveMax S2 wheels at rest on Eve) and wheels-tank-graze (an FL-T400 tank on the
        runway docked to a probe with an F-12 servo and an LT-2 leg, loaded as made); and the craft
        damper-bounce-light-probe.craft in Ships/VAB. A game already there is kept, its saves written again. It
        changes nothing but saves/.
    2   with this mod (../mods-fix.txt): damper-bounce-heavy-rover-save-again, its craft saved again once at rest with
        this mod, what this mod wrote into the save taken out (run-save-again.py)
    3   the same for damper-bounce-hinge-rover-save-again
    4   the same for damper-bounce-hinge-rover-springs-by-hand-save-again
    5   the same for damper-bounce-landing-leg-save-again, from wheels-landing-leg
    6   the same for damper-bounce-bulldozer-save-again, with Parallax and KSP-Mod-Bulldozer (../mods-parallax-fix.txt)
    7   the same for damper-bounce-light-rover-eve-save-again, from wheels-light-rover-eve

With --pages (run-all.py gives the pages it plays, each on its install), a step is skipped when none of them loads its
save. Steps 2 to 7 write the settings.cfg of the tests and put the mods of their install into GameData: CKAN's by its
line, ours built from their clone when it lies next to the clone of this mod, taken from their GitHub release otherwise
(--from-github: always). With --no-install, it only checks that GameData holds ours as its list says. Each page's
setup.py then puts the mods of its own install. It asks before changing anything (--yes: it does not).

Steps 2 to 7 write into --out their raw log (<scene>-save-again.txt), the KSP.log of their session (.log.gz), the
Markdown of their extraction (.md) and the save they made (.sfs.zip), and stop when the validation of that save fails: a
craft not at rest or missing, a suspension whose setting changed. Python 3 alone, and CKAN.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import damperbounce  # noqa: E402

if __name__ == "__main__":
    damperbounce.construction.setup_main(damperbounce, __doc__.splitlines()[0], HERE)
