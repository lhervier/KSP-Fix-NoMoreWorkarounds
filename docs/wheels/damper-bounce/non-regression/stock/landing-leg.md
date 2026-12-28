# A landing leg placed alone

Part of [No More Workarounds](../../../../../README.md#wheels), [Damper Bounce](../../README.md#non-regression-tests):
one non-regression test, on stock.

**Status: checked on Kerbin.** An LT-1 landing leg taken off a lander in EVA construction and set down alone, foot
down, tips over onto its side and comes to rest next to where it was set down, on stock and with this mod: it is never
thrown, never destroyed. They differ in how long it takes to come to rest: on stock, within a second; with this mod,
it rolls and rocks on its side for 10 to 30 s, from one run to another, before it lies still.

*Why.* A leg set down alone weighs 50 kg, and keeps the damper of its share of the lander, far too strong for it
([a part set for another vessel](../../a-damper-too-strong-for-what-it-moves.md#a-part-set-for-another-vessel)).
On stock, that never shows: `ModuleCargoPart.MakePartSettle` makes a part set down alone weigh 4 t for its first 3 s
on the ground, which holds the leg down while it tips over, and by the time it weighs 50 kg again it lies on its
side, its foot off the ground. With this mod, the leg weighs its own 50 kg from the start, its damper bounded for that
mass: it is not thrown, but this light, it takes longer to settle on its side.

## The test

Bill Kerman, an engineer, on EVA next to a lander on LT-1 landing legs, on Kerbin.

1. Load the save, wait until every craft lies still.
2. Turn the camera around Bill: 12 m away, heading 17.19°, pitch 20°.
3. Open the EVA construction panel and pick the *Place* tool.
4. Click one of the lander's legs that does not touch the ground: it is now held.
5. Move the pointer onto the ground in front of Bill, and click there, foot down.
6. Watch the leg for 60 s: it is now a vessel of its own.

The leg is read at every other physics step through
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer): its horizontal speed over the ground, its
altitude, and its parts. Its rise is its highest altitude less its altitude 0.1 s after it is set down.

The save made without this mod,
[`damper-bounce-landing-leg.sfs.zip`](../../../../../ksp-auto-tests/wheels/damper-bounce/non-regression/stock/landing-leg/damper-bounce-landing-leg.sfs.zip),
is the starting point: loaded once with this mod, the game saved again once every craft has come to rest, and what this
mod wrote into the save taken out,
[`damper-bounce-landing-leg-save-again.sfs.zip`](../../../../../ksp-auto-tests/wheels/damper-bounce/non-regression/stock/landing-leg/damper-bounce-landing-leg-save-again.sfs.zip)
is the save both installs load.

## The leg, once set down

| | on stock | with this mod |
|---|---|---|
| top speed over the ground | 2.05 m/s | 1.63 m/s |
| rise | 0.00 m | 0.01 m |
| top speed over the last 10 s | 0.04 mm/s | 0.14 mm/s |
| from where it was set down, at the end | 1.75 m | 2.66 m |
| last over 1 cm/s | 0.9 s after it is set down | 10 s after |
| `landingLeg1 (…) Exploded!!` in `KSP.log` | never | never |

With this mod and `logLevel = Debug`, `KSP.log` says the dampers of the lander's eight legs were bounded as the save
loaded, then the leg's own once alone, for the leg alone:

```
[NMW/DamperBounce] [DEBUG] Damper of landingLeg1 (2034769083) of Jambes d'atterrissage LT-1 limited to 1.114 for 0.045 t carried and 0.05 t moved, wheel off the ground, KSP computed 22.5
```

## Played by a script

The test is played by scripts, through KSP-Util-MCPServer, as the pages of Damper Bounce are
([a heavy rover on Eve](../../checking/heavy-rover.md#played-by-a-script)); they click the leg and the ground with the
mouse: nobody may use the mouse meanwhile. In
[`ksp-auto-tests/wheels/damper-bounce/automation/`](../../../../../ksp-auto-tests/wheels/damper-bounce/automation/):
`_setup/setup.py --step 1` and `--step 5` for the game and the save, then in `landing-leg/`,
`python setup.py --install stock` (or `fix`) and
`python run.py --install stock --log landing-leg-stock.log.gz > landing-leg-stock.txt`. `extract.py` writes the tables
of this page from the raw log and the `KSP.log`, and `validate.py --install stock` (or `fix`) checks, one PASS or FAIL
per claim, on both installs: the save loaded once, the leg set down as a vessel of its own and read for 60 s, its part
kept, no part exploded, the leg under 8 m/s, never rising 1 m over where it was set down, under 0.1 m/s over the last
10 s, and within 5 m of where it was set down; with this mod, its lines in `KSP.log`.

The save, the raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/wheels/damper-bounce/non-regression/stock/landing-leg/`](../../../../../ksp-auto-tests/wheels/damper-bounce/non-regression/stock/landing-leg/):

- saving it again (step 5 of `_setup`): `save-again` (`.txt`, `.log.gz`);
- on stock: [`landing-leg-stock.txt`](../../../../../ksp-auto-tests/wheels/damper-bounce/non-regression/stock/landing-leg/landing-leg-stock.txt),
  [`landing-leg-stock.log.gz`](../../../../../ksp-auto-tests/wheels/damper-bounce/non-regression/stock/landing-leg/landing-leg-stock.log.gz);
- with this mod: [`landing-leg-fix.txt`](../../../../../ksp-auto-tests/wheels/damper-bounce/non-regression/stock/landing-leg/landing-leg-fix.txt),
  [`landing-leg-fix.log.gz`](../../../../../ksp-auto-tests/wheels/damper-bounce/non-regression/stock/landing-leg/landing-leg-fix.log.gz).
