"""Makes the saves the pages load on Real Solar System, with this mod: each save made by hand under Real Solar System
20.1.3 (terrain.RSS_STARTS), loaded with this mod under the release CKAN offers, and saved again once its craft have
come to rest on this mod's ground (terrain.saved_again: terrain-loading-moon → terrain-loading-save-again-moon). Step 3
of setup.py, which runs it.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but
Python 3: no AI, no package to install. setup.py sets the install up (rss-fix: Real Solar System and this mod as
installed), then runs:

    python run-rss-save-again.py --log rss-save-again.log.gz > rss-save-again.txt

It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running is given.

For each save it does what a player does: load it, wait until every craft loaded lies still, then save the game under
the new name, the craft flown and its target as the save opened. The save of the switching page opens on a rover 3 km
from the capsule it switches to, which no load reaches: it switches to the capsule, waits until it lies still, and
switches back to the rover before saving. Before saving, it waits until the live line of KSP Diag - Landed Vessel
stops moving and records it (the target when there is one: Moved, where it came to rest from where the save put it;
Highest, how far above that it went), with KSP Diag - Terrain Height. Then, but for the save of the switching page,
it takes out of the save what this mod wrote into it (terrain.strip_this_mod): without this mod, KSP must load it as
a save of its own. Last, it reads the save back from the disk.

Its output is the raw log of ksptest.py: one section per save, named after the save it makes, one JSON entry per
reading. extract-rss-save-again.py reads it with the KSP.log of the session (--log), which tells that this mod's fix
was installed, which release of Real Solar System ran, and where KSP moved a craft itself.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import terrain  # noqa: E402
from terrain import ksptest  # noqa: E402


def lie_still():
    ksptest.wait_for_rest(speed=0.005, least=15, most=120)


def record():
    ksptest.entry("digits", {i: terrain.wait_for_digits(i) for i in terrain.INSTRUMENTS})
    for instrument in terrain.INSTRUMENTS:
        ksptest.read(instrument + "_record")


def what_this_mod_wrote(path):
    """What of this mod a save on the disk holds: the nodes of its vessel modules, and the vessels whose
    skipGroundPositioning is True."""
    with open(path, encoding="utf-8") as f:
        text = f.read()
    return {"nodes": sum(len(re.findall(r"^\s*%s\s*$" % n, text, re.M)) for n in terrain.THIS_MOD_NODES),
            "skipGroundPositioning True": len(re.findall(r"^\s*skipGroundPositioning = True\s*$", text, re.M))}


def save_again(folder, start, made):
    ksptest.section(made)
    games = os.path.join(ksptest.call("get_state")["kspFolder"], "saves", folder)
    ksptest.entry("start", {"path": os.path.join(games, start + ".sfs"),
                            "vessels": ksptest.saved_vessels(os.path.join(games, start + ".sfs"))})
    ksptest.read("load_save", folder=folder, save=start)
    for instrument in terrain.INSTRUMENTS:
        ksptest.call(instrument + "_clear")
        ksptest.call(instrument + "_show_window", visible=False)
    flown = ksptest.call("get_state")["vessel"]
    targets = [v for v in ksptest.call("list_vessels") if v["target"]]
    target = targets[0] if targets else None
    ksptest.entry("opened", {"flown": flown["name"], "target": target and target["name"],
                             "distance": target and round(target["distance"], 1)})
    lie_still()
    if start == "terrain-" + terrain.SWITCHED:
        # The capsule lies beyond the reach of a load: switched to, it comes to rest on this mod's ground.
        ksptest.read("switch_vessel", vessel=target["id"])
        lie_still()
        record()
        ksptest.read("switch_vessel", vessel=flown["id"])
        lie_still()
    else:
        record()
    if target:
        ksptest.call("set_target", vessel=target["id"])
    ksptest.save_game(folder, made)
    path = os.path.join(games, made + ".sfs")
    removed = None
    if start not in terrain.RSS_KEEPS_THIS_MOD:
        removed = terrain.strip_this_mod(path)
    ksptest.entry("this mod", dict(what_this_mod_wrote(path), removed=removed))
    ksptest.entry("made", {"path": path, "vessels": ksptest.saved_vessels(path)})


def main():
    parser = ksptest.arguments(__doc__.splitlines()[0], folder=terrain.GAMES["rss-fix"])
    parser.add_argument("--save", nargs="+", default=terrain.RSS_STARTS, help="the saves it starts from, without .sfs")
    options = parser.parse_args()
    ksptest.begin(options)
    ksptest.open_game(options.folder)
    for start in options.save:
        save_again(options.folder, start, terrain.saved_again(start))
    ksptest.finish(options)


if __name__ == "__main__":
    main()
