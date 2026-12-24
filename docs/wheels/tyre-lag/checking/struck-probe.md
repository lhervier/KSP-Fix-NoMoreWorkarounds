# Checking the culprit: a probe struck by a piston

Part of [No More Workarounds](../../../../README.md#wheels), [Tyre Lag](../README.md#checked):
[the LT-05 leg answers a second late](../a-leg-answers-a-second-late.md).

If the tyres of the LT-05 leg answer a slide late, a probe standing on them, struck from the side, first slides as on
ice, then is pushed back by tyres that go on fighting a slide already over. On stock, this one does. With this mod, its
feet should grip at once.

![A probe on three LT-05 legs struck from the side by a piston, on stock](../imgs/struck-probe.gif)

*KSP 1.12.5, KSP Community Fixes, without this mod: the target extension of the piston set to its maximum, in real time.
The camera aims at the piston, which stands still. The probe slides away, then comes back against the plate: nothing
pushes it back but its own tyres.*

The probe is read at every physics step through
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer): its speed, its lean, and for each leg where its
tyre touches the ground and the force of that tyre.

This mod is built on top of [KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes), the base most
players run, so this page is played in an install that has it: KSP 1.12.5 with Harmony, ModuleManager, KSP Community
Fixes 1.41.1 and KSP-Util-MCPServer, which plays the protocol. Two installs: *on stock*, without this mod; *with this
mod*, as installed. The Breaking Ground (the piston) and Making History (the tank) expansions are needed.

## The protocol

1. Load the save, and leave the probe alone for six seconds. On stock, it springs up as the save loads, and sometimes
   falls over: load again until it stands.
2. Open the window of the piston (right click) and set its *Target Extension* to the maximum. The piston goes out at
   4 m/s, strikes the probe, and stops 40 cm further.
3. Watch the probe.

This is done three times, then once more with the *Traverse Rate* of the piston set to 10 m/s first.

Both installs load
[`tyre-lag-struck-probe-save-again.sfs.zip`](../../../../ksp-auto-tests/wheels/tyre-lag/checking/struck-probe/tyre-lag-struck-probe-save-again.sfs.zip):
on the grass near the KSC, `TyreLag Probe`, an OKTO2 core over two full Oscar-B tanks, 0.54 t on three LT-05 legs, and
`TyreLag Pusher`, a full tank lying on the ground that carries the piston, its travel limited to 2.6 m. It is the save
made without this mod
([`tyre-lag-struck-probe.sfs.zip`](../../../../ksp-auto-tests/wheels/tyre-lag/checking/struck-probe/tyre-lag-struck-probe.sfs.zip))
loaded once with this mod, its suspensions set, and saved again once at rest.

The suspensions are set in the *Suspensions* window of [Fixed Tuning](../../fixed-tuning/README.md), as a player does:
*Current*, for the mass they carry now. The save keeps that setting, which only this mod reads: on stock, the legs have
the spring and the damper the game gives them. Everything else this mod wrote into the save is taken out.

## What it shows

The three blows at 4 m/s:

| | on stock | with this mod |
|---|---|---|
| speed the probe takes | 3.6, 3.5, 2.7 m/s | 3.5, 3.5, 3.5 m/s |
| its tyres push the most | 0.41, 0.40, 0.32 s after the blow | 0.08, 0.08, 0.08 s after the blow |
| their force then | 5.8, 7.5, 5.0 kN | 18.6, 18.4, 18.6 kN |
| its feet slide by | 1.12, 0.93, 0.55 m | 0.25, 0.25, 0.24 m |
| then come back by | 0.52, 0.44, 0.49 m | 0.01, 0.01, 0.00 m |
| it keeps moving for | 5.4, 4.7, 4.6 s | 2.6, 2.7, 2.7 s |
| it leans by at most | 4°, 6°, 4° | 26°, 26°, 26° |

The first blow, step by step:

| after the blow | on stock: tyre force | feet slid by | speed of the probe | with this mod: tyre force | feet slid by | speed of the probe |
|---|---|---|---|---|---|---|
| 0.1 s | 1.9 kN | 0.28 m | +3.33 m/s | 18.4 kN | 0.23 m | +1.89 m/s |
| 0.2 s | 3.8 kN | 0.58 m | +2.76 m/s | 3.5 kN | 0.20 m | +0.63 m/s |
| 0.3 s | 5.1 kN | 0.83 m | +2.05 m/s | 2.0 kN | 0.12 m | +0.53 m/s |
| 0.4 s | 5.8 kN | 1.01 m | +1.25 m/s | 1.1 kN | 0.21 m | +0.30 m/s |
| 0.5 s | 5.5 kN | 1.10 m | +0.45 m/s | 0.6 kN | 0.22 m | +0.04 m/s |
| 0.6 s | 4.8 kN | 1.11 m | −0.27 m/s | 0.8 kN | 0.22 m | −0.18 m/s |

**On stock**, the tyres hardly hold the probe at first: their force builds up for four tenths of a second while the
probe slides away. When the probe stops, they still push at nearly 5 kN, almost the weight of the probe, and throw it
back at more than 1 m/s; they are late again to stop it, and it goes to and fro for about five seconds.

**With this mod**, the tyres push the most less than a tenth of a second after the blow: the feet stop there and do not
come back. The probe leans over its feet, then falls back on them: what a vessel does when its feet grip.

### A harder blow

At 10 m/s, played once:

| | on stock | with this mod |
|---|---|---|
| speed the probe takes | 7.9 m/s | 7.0 m/s |
| its feet slide by | 3.85 m | 1.65 m |
| it leans by at most | 10° | it falls over |

Feet that grip can also trip: struck that hard, the probe falls over with this mod, where on stock it slides on and
stays up. The late tyres of stock do not make it safer, they let go of the ground.

## Played by a script

In [`ksp-auto-tests/wheels/tyre-lag/automation/`](../../../../ksp-auto-tests/wheels/tyre-lag/automation/),
after `_setup/setup.py` (steps 1 and 2 make the save this test loads): `struck-probe/setup.py --install stock` (or
`fix`), then `struck-probe/run.py --install stock --log struck-probe-stock.log.gz > struck-probe-stock.txt`;
`extract.py` writes one row per blow, and the first blow every tenth of a second, from the raw log and the `KSP.log` of
the session, and `validate.py --install stock` (or `fix`) checks them, one PASS or FAIL per claim: the probe stands
before every blow and is struck by it, keeps its 6 parts, and stands after each blow at 4 m/s; on stock, after each of
those, its tyres push the most after 0.25 s at least, its feet slide by more than 45 cm, then come back by more than
15 cm; with this mod, within 0.15 s, by less than 40 cm, and by less than 10 cm.

On stock, the save was loaded six times for the four blows: the probe had fallen over twice as it loaded. With this
mod, four times: it always stood.

The raw logs and the `KSP.log` of the runs, in
[`ksp-auto-tests/wheels/tyre-lag/checking/struck-probe/`](../../../../ksp-auto-tests/wheels/tyre-lag/checking/struck-probe/):
`struck-probe-stock` and `struck-probe-fix` (`.txt`, `.log.gz`).
