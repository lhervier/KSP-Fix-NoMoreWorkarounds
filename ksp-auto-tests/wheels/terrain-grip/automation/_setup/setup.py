"""Sets up the install of KSPDIR for every page of Terrain Grip: the sandbox game, the saves made without this
mod, and the saves a script makes again with this mod, validated.

    python setup.py                     every step, one after the other
    python setup.py --step 2            one step only

The steps, KSP closed at the start of each (a step that plays starts KSP from KSPDIR and quits it at its end):

    1   the game terrain-grip, its persistent.sfs from terrain-grip-legs-on-grass, and the four saves made without this
        mod (no script makes them), Valentina nearby in each: terrain-grip-legs-on-grass and terrain-grip-legs-on-ice
        (TerrainGrip Rocket, 6.5 t on four LT-2 legs, on a grassy slope of Kerbin and on the ice of Vall),
        terrain-grip-rover-on-the-mun and terrain-grip-rover-on-ice (TerrainGrip Rover, 14 t on six TR-2L wheels, on the
        Mun and on that ice). A game already there is kept, its saves written again. It changes nothing but saves/.
    2   with this mod (../mods-fix.txt): terrain-grip-legs-on-grass-save-again, the suspensions of the rocket set for
        the mass they carry now, saved again once at rest with this mod; what this mod wrote into the save taken out,
        but that setting (run-save-again.py)
    3   the same for terrain-grip-legs-on-ice-save-again: the rocket slides on the ice with this mod, so the game is
        saved once Valentina lies still, the rocket sliding
    4   the same as step 2 for terrain-grip-rover-on-the-mun-save-again
    5   the same as step 3 for terrain-grip-rover-on-ice-save-again, the rover sliding

With --pages (run-all.py gives the pages it plays, each on its install), a step is skipped when none of them loads its
save. A step that plays writes the settings.cfg of the tests and puts the mods of the install fix into GameData: CKAN's
by its command line, ours built from their clone when it lies next to the clone of this mod, taken from their GitHub
release otherwise (--from-github: always). With --no-install, it only checks that GameData holds ours as its list says.
Each page's setup.py then puts the mods of its own install. It asks before changing anything (--yes: it does not).

Each of them writes into --out its raw log (<page>-save-again.txt), the KSP.log of its session (.log.gz), the
Markdown of its extraction (.md) and the save it made (.sfs.zip), and stops when the validation of that save fails: a
vessel not at rest (on the ice, Valentina alone), missing, a suspension not set for the mass it carries, or whose own
setting changed.
Python 3 alone, and CKAN.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import terraingrip  # noqa: E402

if __name__ == "__main__":
    terraingrip.construction.setup_main(terraingrip, __doc__.splitlines()[0], HERE)
