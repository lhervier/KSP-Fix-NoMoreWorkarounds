"""Sets up the install of KSPDIR for every page of "Checking the statics": the sandbox game, the saves made by hand, and
the saves a script makes again with this mod, validated.

    python setup.py                     every step, one after the other
    python setup.py --step 2            one step only

The steps, KSP closed at the start of each (a step that plays starts KSP from KSPDIR and quits it at its end):

    1   the game statics, its persistent.sfs from statics-driving-kerbin (no craft in it), and the saves made by hand
        (no script makes them): statics-loading-kerbin, statics-loading-mun, statics-time-warp-mun, and the copies the
        campaigns of BurstPQS load, statics-the-campaigns-loading-kerbin, -loading-mun and -time-warp-mun; and the craft
        the pages launch, in Ships/VAB: Diag2-Rover (driving, the runway fix, time warp, the campaigns of BurstPQS),
        Capsule (the launch pad); and the game statics-rss of Real Solar System, its persistent.sfs from
        statics-the-runway-fix-earth (no craft in it either), the save made by hand
        statics-a-commnet-ground-station-earth, the same craft in Ships/VAB; and the career game statics-career, its
        persistent.sfs from career-with-the-parts, the craft of destroyed buildings, facility levels and scene changes
        in Ships/VAB (VAB-Fairing, Diag3-Rocket) and Ships/SPH (Diag3-Rover), the campaigns of BurstPQS too; and the
        career game statics-rss-career of Real Solar System, the same; and the game statics-opm of Outer Planets Mod,
        its persistent.sfs from statics-driving-kerbin, the same craft as statics in Ships/VAB; and the career game
        statics-kk-career of Kerbal Konstructs, its persistent.sfs from the save made by hand
        statics-a-ground-station-opened-in-flight, and that save. A game already there is kept, its saves written again.
        It changes nothing but saves/.
    2   with this mod (../mods-fix.txt): statics-loading-save-again-kerbin, the two craft by the runway of the KSC
        saved again once at rest on this mod's ground, what this mod wrote into the save taken out
        (run-save-again.py)
    3   with Kerbal Konstructs and this mod (../mods-kk-fix.txt): statics-loading-save-again-mun, the same by the runway
        Kerbal Konstructs places on the Mun

With --pages (run-all.py gives the pages it plays, each on its install), a step whose saves none of them loads is
skipped. Steps 2 and 3 write the settings.cfg of the tests and put the mods of their install into GameData: CKAN's by
its command line, ours built from their clone when it lies next to the clone of this mod, taken from their GitHub
release otherwise (--from-github: always); step 3 also merges the files of the statics of Kerbal Konstructs on the
Mun into GameData, the runway and the launch pad of time warp. With
--no-install, a step only checks that GameData holds ours as its list says. Each page's setup.py then puts the mods of
its own install. It asks before changing anything (--yes: it does not).

Steps 2 and 3 write into --out their raw log (.txt), the KSP.log of their session (.log.gz), the Markdown of their
extraction (.md) and the save they made (.sfs.zip), and stop when the validation of that save fails: a craft not at
rest, or thrown. The saves they make differ from those published by a fraction of a millimetre: where a craft comes
to rest varies a little from one load to the next. Python 3 alone, and CKAN.
"""
import os
import subprocess
import sys
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import statics  # noqa: E402
from statics import ksptest  # noqa: E402

# The steps that play: their install, the name of their outputs, the save they start from and the one they make.
PLAYED = {
    2: ("fix", "kerbin-save-again", statics.LOADING_STARTS["kerbin"]),
    3: ("kk-fix", "mun-save-again", statics.LOADING_STARTS["mun"]),
}


def script(kind):
    return os.path.join(HERE, "%s-save-again.py" % kind)


def needed(step, pages):
    """Whether a page played (page/install) loads the save the step makes; every step is when pages is None."""
    if pages is None:
        return True
    made = statics.saved_again(PLAYED[step][2])
    for played in pages:
        page, _, install = played.partition("/")
        by_install = statics.SAVES.get(page, {})
        if made in sum((by_install.get(i, []) for i in ([install] if install else by_install)), []):
            return True
    return False


def play(ksp, options, step):
    """Plays one step that makes a save: the install, the run, its extraction and its validation."""
    install, name, start = PLAYED[step]
    made = statics.saved_again(start)
    folder = statics.GAMES[install]
    if not os.path.isfile(os.path.join(ksp, "saves", folder, start + ".sfs")):
        raise SystemExit("step %d: the game %s holds no %s: run step 1 first" % (step, folder, start))
    ksptest.say("--- step %d: %s, on %s" % (step, made, install))
    statics.GROUP.prepare(ksp, install, options)
    raw, log, markdown = [os.path.join(options.out, name + ext) for ext in (".txt", ".log.gz", ".md")]
    command = [sys.executable, script("run"), "--folder", folder, "--save", start, "--saved", made, "--log", log,
               "--port", str(options.port)]
    with open(raw, "w", encoding="utf-8", newline="\n") as f:
        code = subprocess.run(command, stdout=f).returncode
    if code != 0:
        raise SystemExit("step %d: run-save-again.py failed (exit %d), its raw log: %s" % (step, code, raw))
    with open(markdown, "w", encoding="utf-8", newline="\n") as f:
        code = subprocess.run([sys.executable, script("extract"), raw, log], stdout=f).returncode
    if code != 0:
        raise SystemExit("step %d: extract-save-again.py failed (exit %d)" % (step, code))
    code = subprocess.run([sys.executable, script("validate"), markdown, "--install", install],
                          stdout=sys.stderr).returncode
    if code != 0:
        raise SystemExit("step %d: %s fails its validation (above, and %s): the pages that load it would measure "
                         "nothing; play it again" % (step, made, markdown))
    archive = os.path.join(options.out, made + ".sfs.zip")
    with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED) as z:
        z.write(os.path.join(ksp, "saves", folder, made + ".sfs"), made + ".sfs")
    ksptest.say("step %d: %s made and validated, kept in %s" % (step, made, options.out))


def main():
    parser = ksptest.setup_arguments(__doc__.splitlines()[0])
    parser.add_argument("--step", type=int, choices=[1, 2, 3], help="this step only")
    parser.add_argument("--out", default="setup-results",
                        help="where the steps that play write what they made (default: setup-results)")
    parser.add_argument("--port", type=int, default=ksptest.PORT, help="the port of KSP-Util-MCPServer")
    options = parser.parse_args()
    ksptest.connect(options.port)
    ksp = ksptest.ksp_folder()
    steps = [options.step] if options.step else [1] + [s for s in sorted(PLAYED) if needed(s, options.pages)]

    lines = []
    if 1 in steps:
        lines.append("the games %s, their saves and their craft" % ", ".join(list(statics.PROVIDED) +
                                                                           [statics.CAREER_GAME,
                                                                            statics.RSS_CAREER_GAME,
                                                                            statics.KK_CAREER_GAME]))
    lines += statics.GROUP.describe([PLAYED[s][0] for s in steps if s in PLAYED], options)
    ksptest.confirm(ksp, lines, options.yes)
    if ksptest.ksp_running():
        raise SystemExit("quit KSP first")
    os.makedirs(options.out, exist_ok=True)
    if 1 in steps:
        ksptest.say("--- step 1: the game and the saves no script makes")
        statics.GROUP.put_games(ksp)
        statics.put_career_game(ksp)
        statics.put_career_game(ksp, statics.RSS_CAREER_GAME)
        statics.put_kk_career_game(ksp)
    for step in steps:
        if step in PLAYED:
            play(ksp, options, step)
    ksptest.say("done: steps %s" % ", ".join(str(s) for s in steps))


if __name__ == "__main__":
    main()
