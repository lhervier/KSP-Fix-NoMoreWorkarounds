# Checking the culprit: a light probe on the runway

Part of [No More Workarounds](../../../../README.md#wheels), [Fixed Tuning](../README.md#checking-the-culprit):
[a damper too strong for a light vessel](../a-damper-too-strong-for-a-light-vessel.md): a probe of 100 kg launched onto
the runway, on stock and with this mod as installed.

<table>
<tr>
<td width="50%"><img src="../imgs/small-probe.gif" alt="The probe launched on the runway, on stock"></td>
<td width="50%"><img src="../imgs/smallprobe-modded.gif" alt="The probe launched on the runway, with this mod"></td>
</tr>
<tr>
<td valign="top"><em>On stock: the probe, launched from the SPH onto the runway.</em></td>
<td valign="top"><em>With this mod: the same.</em></td>
</tr>
</table>

The probe and each of its legs are read at every other physics step through
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer): its speed over the ground, as the navball shows
it, its vertical speed, its parts, and which legs touch the ground. `KSP.log` is read for the parts that explode.

This mod is built on top of [KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes), the base most
players run, so this campaign is run in an install that has it: KSP 1.12.5 with Harmony, ModuleManager, KSP Community
Fixes 1.41.1 and KSP-Util-MCPServer, which plays the protocol. Two installs: *on stock*, without this mod; *with this
mod*, as installed.

## The protocol

A probe of about 100 kg: an OKTO2 probe core, three LT-05 micro landing struts, a Z-100 battery and two OX-STAT solar
panels, 7 parts, about 33 kg per leg. Its suspensions were never set: with this mod, launched as they are, they are set
at the first physics step, from the probe's mass shared equally among its legs
([Suspensions never set](../README.md#suspensions-never-set)); on stock, the game sets them.

1. Launch the craft onto the runway from the space centre. (Launched from the SPH with this mod, it first stops on
   *Suspensions not set*: answer *Launch as they are*.)
2. Watch it for 20 s from the moment physics runs.

The craft, made without this mod,
[`fixed-tuning-probe.craft`](../../../../ksp-auto-tests/wheels/fixed-tuning/checking/probe/fixed-tuning-probe.craft):
copy it into `Ships/SPH` (or `Ships/VAB`) of a sandbox game.

## The probe, launched

| | on stock | with this mod |
|---|---|---|
| time with no leg on the ground | 99.2 % | 0 |
| top speed over the ground | 101 m/s | 0.56 m/s |
| top speed from 1 s on | 81 m/s | 1.9 mm/s |
| parts at the end | 7 of 7 | 7 of 7 |
| `KSP.log`: `Exploded!!` | none | none |

## What the measurements say

**On stock, the probe leaves the runway the moment physics starts**, and does not come back down to stay: it spends
all but the first steps off the ground, flung up and falling back again and again. Putting it back on the ground by
any other means (the *Set Position* tool of the debug menu, for one) ends the same way.

**With this mod, the probe sinks onto its legs within the first half second**, at up to 0.56 m/s straight down, its
three legs on the ground throughout, then stays still.

## Played by a script

The protocol is played by scripts, through KSP-Util-MCPServer: no AI, nothing but Python 3 and the command line of
[CKAN](https://github.com/KSP-CKAN/CKAN), which installs the mods. They change the KSP install the environment
variable `KSPDIR` points at (its mods, its `settings.cfg`, a game under `saves/`), and ask first: a clean stock
install, kept for the tests, is best. They start KSP and quit it themselves. In
[`ksp-auto-tests/wheels/fixed-tuning/automation/`](../../../../ksp-auto-tests/wheels/fixed-tuning/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox game `fixed-tuning`, the craft put into its `Ships/VAB` | `_setup` | `python setup.py --step 1` |
| The install: on stock, or with this mod | `probe` | `python setup.py --install stock` (or `fix`) |
| The protocol, on the same install | `probe` | `python run.py --install stock --log probe-stock.log.gz > probe-stock.txt` |

`run.py` prints a raw log: a section per scene, one line per reading of the game. From it and the `KSP.log` of the
session, `extract.py` writes the table of this page, and `validate.py --install stock` (or `fix`) checks what this page
says of it, one PASS or FAIL per claim: on both installs, one flight started, the probe read for 20 s; on stock, no leg
on the ground half the time at least, and the probe over 3 m/s; with this mod, this mod running and setting the
suspensions never set, the probe never off the ground, under 50 mm/s from 1 s on, its 7 parts kept. Each script tells
how to run it.

The raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/wheels/fixed-tuning/checking/probe/`](../../../../ksp-auto-tests/wheels/fixed-tuning/checking/probe/):

- on stock: [`probe-stock.txt`](../../../../ksp-auto-tests/wheels/fixed-tuning/checking/probe/probe-stock.txt),
  [`probe-stock.log.gz`](../../../../ksp-auto-tests/wheels/fixed-tuning/checking/probe/probe-stock.log.gz);
- with this mod: [`probe-fix.txt`](../../../../ksp-auto-tests/wheels/fixed-tuning/checking/probe/probe-fix.txt),
  [`probe-fix.log.gz`](../../../../ksp-auto-tests/wheels/fixed-tuning/checking/probe/probe-fix.log.gz).
