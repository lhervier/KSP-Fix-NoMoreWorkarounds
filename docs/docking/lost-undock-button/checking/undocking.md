# Checking Lost Undock Button: the undocking of several pairs

Part of [No More Workarounds](../../../../README.md#docking), [Lost Undock Button](../README.md#checked): two modules docked by
two pairs of ports, undocked pair by pair, on stock and with this mod.

Every run on this page is played in an install that has
[KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes): KSP 1.12.5 with Harmony, ModuleManager, KSP
Community Fixes 1.41.1, and [KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer), which plays the
protocol, and this mod as installed, or not. The bug is the same on KSP alone, with none of these mods but the server.

## The protocol

Two FL-T800 tanks in orbit, each with a probe core, face each other with two Clamp-O-Trons each, and one comes at 15 cm/s. One of them has its tanks half empty: the
game gives the ports their roles from the masses of the two vessels. In a sandbox game:

1. **Load `lost-undock-button-active-lighter`**, and wait until both pairs are docked.
2. Press **Undock** in the window of the pair that docked first. The other one still holds the modules.
3. Look for **Undock** in the windows of its two ports. Save the game, load that save, and look again.
4. Press it, if it is there: the modules come apart.
5. **Load `lost-undock-button-active-heavier`**, and do the same.
6. Do both again, but save the game and load it between steps 1 and 2, instead of in step 3.

## On stock

| scene | its ports, once the first pair is undocked | Undock offered | Undock offered, after a save and a load | the modules, at the end |
|---|---|---|---|---|
| the arriving module lighter | Docked (dockee) + Docked (dockee) | no | no | still docked |
| the arriving module heavier | Docked (dockee) + Docked (dockee) | no | no | still docked |
| the arriving module lighter, loaded while docked | Docked (dockee) + Docked (docker) | yes | not played | still docked |
| the arriving module heavier, loaded while docked | Docked (dockee) + Docked (docker) | yes | not played | still docked |

**The modules never come apart.** In the first two scenes, both ports are dockees, and nothing offers **Undock**. In the last two,
the button is there, but pressing it throws an exception and undocks nothing, and `KSP.log` fills with the same exception, one
at every frame.

## This mod as installed

| scene | its ports, once the first pair is undocked | Undock offered | Undock offered, after a save and a load | the modules, at the end |
|---|---|---|---|---|
| the arriving module lighter | Docked (dockee) + Docked (docker) | yes | yes | apart |
| the arriving module heavier | Docked (dockee) + Docked (docker) | yes | yes | apart |
| the arriving module lighter, loaded while docked | Docked (dockee) + Docked (docker) | yes | not played | apart |
| the arriving module heavier, loaded while docked | Docked (dockee) + Docked (docker) | yes | not played | apart |

**The modules come apart every time**, and `KSP.log` has no exception of a docking port.

## Played by a script

The protocol is played by scripts, through KSP-Util-MCPServer: no AI, nothing but Python 3 and the command line of
[CKAN](https://github.com/KSP-CKAN/CKAN), which installs the mods. They change the KSP install the environment
variable `KSPDIR` points at (its mods, its `settings.cfg`, a game under `saves/`), and ask first: a clean stock
install, kept for the tests, is best. They start KSP and quit it themselves. In
[`ksp-auto-tests/docking/lost-undock-button/automation/`](../../../../ksp-auto-tests/docking/lost-undock-button/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox game `lost-undock-button`, and the saves made by hand put into it | `_setup` | `python setup.py` |
| The install: on stock, or with this mod | `undocking` | `python setup.py --install stock` (or `fix`) |
| The protocol, on the same install | `undocking` | `python run.py --install stock --log undocking-stock.log.gz > undocking-stock.txt` |

From the raw log of `run.py` and the `KSP.log` of the session, `extract.py` writes the tables of this page, and
`validate.py --install stock` (or `fix`) checks what this page says of them, one PASS or FAIL per claim. A run takes about two
minutes.

The saves, the raw logs and the `KSP.log` of the runs on this page:

- the saves: [`lost-undock-button-active-lighter.sfs.zip`](../../../../ksp-auto-tests/docking/lost-undock-button/checking/undocking/lost-undock-button-active-lighter.sfs.zip),
  [`lost-undock-button-active-heavier.sfs.zip`](../../../../ksp-auto-tests/docking/lost-undock-button/checking/undocking/lost-undock-button-active-heavier.sfs.zip);
- on stock: [`undocking-stock.txt`](../../../../ksp-auto-tests/docking/lost-undock-button/checking/undocking/undocking-stock.txt), [`undocking-stock.log.gz`](../../../../ksp-auto-tests/docking/lost-undock-button/checking/undocking/undocking-stock.log.gz);
- this mod as installed: [`undocking-fix.txt`](../../../../ksp-auto-tests/docking/lost-undock-button/checking/undocking/undocking-fix.txt), [`undocking-fix.log.gz`](../../../../ksp-auto-tests/docking/lost-undock-button/checking/undocking/undocking-fix.log.gz).
