# Checking the culprit: launching from a launch pad of Making History

Part of [No More Workarounds](../../../../README.md#ground), [Statics](../README.md#checked): the measurements that
check [the statics](../the-culprit.md) on a launch pad of the Making History expansion, the Desert Launch Site, on stock
and with this fix.

[KSP Diag - Terrain Height](https://github.com/lhervier/KSP-Diag-TerrainHeight) takes the readings: it measures the
ground under a craft, here the deck of the launch pad the craft stands on, against the height KSP computes for the
ground there. It has its own page, with its method.

This fix is built on top of [KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes), so every run
on this page is played in an install that has it: KSP 1.12.5 with the Making History expansion, Harmony,
ModuleManager, KSP Community Fixes 1.41.1, the instrument, and
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer), which plays the protocol, and this fix, or not.

The Desert Launch Site is a deck on four legs, placed by `PQSCity2` like a static of the KSC. The game sets it on the
ground once in a session of the game, when a craft is first launched from it: it lifts itself if one of its feet is
under the ground, and says so in `KSP.log`, then stretches its legs down to the ground
([Measuring a launch pad against the ground](../the-fix.md#measuring-a-launch-pad-against-the-ground)). So a capsule
is launched from it in six sessions of the game, one launch each, and the deck under it is read each time:
[the launch pad protocol](launch-pad-protocol.md).

## On stock

The deck under the capsule, *Difference*, its height above the ground the game flattens around the launch site, and
what `KSP.log` says of the launch pad lifting itself, in each session:

| launch | *Difference* | the launch pad lifted itself |
|---|---|---|
| 1 | +4,329.019 | 0.02490234 m |
| 2 | +3,736.212 | — |
| 3 | +4,253.758 | 0.002929688 m |
| 4 | +3,736.212 | — |
| 5 | +3,736.212 | — |
| 6 | +3,736.212 | — |

Over the six launches:

| what | value |
|---|---|
| *Difference*, lowest | +3,736.212 |
| *Difference*, highest | +4,329.019 |
| *Difference*, spread | 592.808 mm |
| the height KSP computes | 820,000.000 mm |
| distance to the centre | 600.8 km |
| float step there | 62.5 mm |
| launches the launch pad lifted itself | 2 |

The launch pad lifted itself in two sessions of the six, by 24.9 and 2.9 mm, and its deck stood at three heights,
over 592.8 mm: the same 3,736.212 mm in the four sessions it did not lift itself, 4,329.019 and 4,253.758 mm in the
two it did. The height KSP computes for the ground there is the same at every launch.

## This fix as installed

| launch | *Difference* | the launch pad lifted itself |
|---|---|---|
| 1 | +3,720.300 | — |
| 2 | +3,720.300 | — |
| 3 | +3,720.300 | — |
| 4 | +3,720.300 | — |
| 5 | +3,720.300 | — |
| 6 | +3,720.300 | — |

Over the six launches:

| what | value |
|---|---|
| *Difference*, lowest | +3,720.300 |
| *Difference*, highest | +3,720.300 |
| *Difference*, spread | 0.000 mm |
| the height KSP computes | 820,000.000 mm |
| distance to the centre | 600.8 km |
| float step there | 62.5 mm |
| launches the launch pad lifted itself | 0 |

The deck stands at the same height at all six launches, to the thousandth of a millimetre, and the launch pad never
lifts itself.

## What the measurements say

**On stock, the launch pad measures the ground from a rounded position.** It sets itself on the ground while the
craft is being launched, hanging from its terrain sphere, so from a position rounded to a float step
([The culprit: the statics](../the-culprit.md)), different from one session to the next. When the rounding takes one
of its feet under the ground, it lifts itself; when it does not, it stays where it is. In these six sessions, it lifted
itself twice, by different amounts, and its deck spreads over 592.8 mm.

**With this fix, the launch pad is in the same place at every launch.** It measures the ground from a position in
double ([Measuring a launch pad against the ground](../the-fix.md#measuring-a-launch-pad-against-the-ground)): none of
its feet comes out under the ground, it never lifts itself, and its deck reads the same height at all six launches.

**With this fix, the launch pad stands lower than stock sets it when it lifts itself.** Its deck reads 3,720.300 mm
above the ground, where stock set it 533 to 609 mm higher in the sessions it lifted itself, and 3,736.212 mm in the
others, within a float step of this fix. It is not a new place: it is the one stock gives the launch pad whenever the
rounding leaves its feet above the ground.

## Played by a script

The protocol is played by scripts, through KSP-Util-MCPServer: no AI, nothing but Python 3 and the command line of
[CKAN](https://github.com/KSP-CKAN/CKAN), which installs the mods. They change the KSP install the environment
variable `KSPDIR` points at (its mods, its `settings.cfg`, a game under `saves/`), and ask first: a clean stock
install, kept for the tests, is best. They start KSP and quit it themselves. In
[`ksp-auto-tests/ground/statics/automation/`](../../../../ksp-auto-tests/ground/statics/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox game `statics`, with no craft in it, and the capsule put into its `Ships/VAB` | `_setup` | `python setup.py --step 1` |
| The install: on stock, or with this fix | `launch-pad` | `python setup.py --install stock` (or `fix`) |
| The protocol, on the same install | `launch-pad` | `python run.py --install stock --log launches-stock.log.gz > launches-stock.txt` |

`run.py` plays the six sessions one after the other, starting KSP and quitting it for each, and prints a raw log: one
section per session, one line per reading of the game. It keeps the `KSP.log` of every session, one after the other,
in the one file `--log` names. From both, `extract.py` writes the tables of this page, and `validate.py --install
stock` (or `fix`) checks what this page says of them, one PASS or FAIL per claim: six sessions, a launch in each, the
capsule on the deck; on stock, that the deck spreads over more than a tenth of a float step; with this fix, that it
stays within a tenth of a millimetre and that the launch pad never lifts itself. Each script tells how to run it. The
install must have the Making History expansion.

The capsule, the raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/ground/statics/checking/launch-pad/`](../../../../ksp-auto-tests/ground/statics/checking/launch-pad/):

- the capsule: [`Capsule.craft`](../../../../ksp-auto-tests/ground/statics/checking/launch-pad/Capsule.craft);
- on stock: [`launches-stock.txt`](../../../../ksp-auto-tests/ground/statics/checking/launch-pad/launches-stock.txt), [`launches-stock.log.gz`](../../../../ksp-auto-tests/ground/statics/checking/launch-pad/launches-stock.log.gz);
- this fix as installed: [`launches-fix.txt`](../../../../ksp-auto-tests/ground/statics/checking/launch-pad/launches-fix.txt), [`launches-fix.log.gz`](../../../../ksp-auto-tests/ground/statics/checking/launch-pad/launches-fix.log.gz).
