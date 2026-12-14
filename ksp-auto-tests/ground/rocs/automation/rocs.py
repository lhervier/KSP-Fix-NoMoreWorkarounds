"""What the scripts of "Checking the ROCs" share, on top of ksptest.py: the installs, the game and its saves, and the
loading protocol of the ground played on a kerbal standing on a surface feature.

Two installs, one game: stock (without this mod) and fix (with it, as installed), both playing the sandbox game rocs.
This mod is checked whole: no install turns one of its fixes off.

The features cannot be read by any instrument, so a kerbal stands on one: it carries a collider, and wherever it comes
back at a load is where the kerbal comes to rest. The page plays the loading protocol of the ground as it is, with its
instruments (KSP Diag - Landed Vessel, KSP Diag - Terrain Height) and the tables of terrain.py (terrain_module):
Difference, the collision surface under the kerbal minus the height KSP computes, is then the top of the stone against
the ground.

A script of a page, in a folder of automation/, imports it from there:

    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
    import rocs
    from rocs import ksptest
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
import ksptest  # noqa: E402

AUTOMATION = os.path.dirname(os.path.abspath(__file__))
CHECKING = os.path.join(os.path.dirname(AUTOMATION), "checking")
INSTALLS = {"stock": "mods-stock.txt", "fix": "mods-fix.txt"}
GAME = "rocs"

# The page "Checking the ROCs: loading the same save". Its save made by hand, the starting point: Jebediah Kerman
# standing on a small Mun stone (latitude -12.4400, longitude 91.7898), the pod Jebediah stepped out of 6 m away. It was
# made with the terrain fix but not that of the surface features: with this mod the stone stands 9.4 mm lower, and the
# kerbal settles that much lower at every load. Step 2 of _setup/setup.py loads it with this mod and saves it again once
# both craft have come to rest; both installs load that save.
LOADING = "loading"
LOADING_START = "rocs-loading"
LOADING_SAVE = "rocs-loading-save-again"
LOADING_LOADS = 6
# The series of the page, as the tables of terrain.py name it: the column of the Mun.
SERIES = "mun"

PROVIDED = {GAME: [os.path.join(CHECKING, LOADING, LOADING_START + ".sfs.zip")]}
SAVES = {LOADING: {i: [LOADING_SAVE] for i in INSTALLS}}

GROUP = ksptest.Group(AUTOMATION, INSTALLS, PROVIDED, SAVES, name=GAME)

# What this mod writes in KSP.log: the fix of the surface features once when installed, and once per body the first
# time it draws its features from their quads.
ROCS_LOG = [("Rocs installed", r"\[NMW/Rocs\] Surface features fix installed"),
            ("features drawn from their quads", r"\[NMW/Rocs\] .*: surface features drawn from their terrain quads"),
            ("holder not hung", r"\[NMW/Rocs\] Could not hang a surface feature holder")]


def terrain_module():
    """terrain.py, the module of the tests of the ground: its instruments, the wait for their digits, its tables and
    what it takes out of a save. The pages of the ROCs play them as they are, on a kerbal standing on a stone instead of
    a craft on the ground."""
    folder = os.path.join(AUTOMATION, "..", "..", "terrain", "automation")
    if folder not in sys.path:
        sys.path.insert(0, folder)
    import terrain
    return terrain


def play_loads(options, save):
    """Plays the loading protocol of the ground on save, --loads times: load the save, wait until both craft lie
    still, watch the live line of both instruments until their digits stop moving, record in both. One section per
    load, "mun load <n>". It never saves the game."""
    terrain = terrain_module()
    ksptest.begin(options)
    folder = GROUP.folder(options)
    ksptest.open_game(folder)
    for load in range(1, options.loads + 1):
        ksptest.section("%s load %d" % (SERIES, load))
        ksptest.read("load_save", folder=folder, save=save)
        for instrument in terrain.INSTRUMENTS:
            ksptest.call(instrument + "_clear")
            ksptest.call(instrument + "_show_window", visible=False)
        ksptest.wait_for_rest(speed=0.005, least=5, most=120)
        ksptest.entry("digits", {i: terrain.wait_for_digits(i) for i in terrain.INSTRUMENTS})
        for instrument in terrain.INSTRUMENTS:
            ksptest.read(instrument + "_record")
    ksptest.finish(options)


def extract_loads(raw, log):
    """The page "Checking the ROCs: loading the same save": the tables of the loading page of the ground
    (terrain.extract_loads), one column, the Mun, then its section for the non-regression tests, with what this mod
    writes about the surface features."""
    terrain_module().extract_loads(raw, log, log_counts=ROCS_LOG)
