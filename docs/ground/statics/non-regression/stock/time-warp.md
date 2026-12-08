# Time warp

Part of [No More Workarounds](../../../../../README.md#ground), [Statics](../../README.md#non-regression-tests): one
non-regression test, on stock.

**Status: checked on Kerbin and on the Mun.** On the ground, a rover on the runway through about six days of time
warp at the highest rate, then a night and a day: the KSC stays out of its sphere throughout, and the runway stays
within 0.089 mm under the rover, as without this fix (0.045 mm). In flight, a craft passing 3 km over a static of the
Mun in time warp on rails: the static is out of its sphere all the time the craft is within reach, and a capsule
standing on it reads it within 0.018 mm before and after the pass; without this fix, it comes back where the loading
puts it, 33 to 34 mm away in three runs out of four.

*Why.* Time warp does not turn the body under a static this fix has taken out of its sphere. Whether KSP
turns the body or the world around the craft depends on the craft's altitude alone, not on the time warp
(`OrbitPhysicsManager.checkReferenceFrame`), and no body turns while a craft is near enough for a static to
be out of its sphere ([A static turning with its body](a-static-turning-with-its-body.md)). What time warp
does change depends on where the craft is:

- **on the ground**, the floating origin does not move: KSP moves it at every frame at the highest rates,
  but not for a craft landed or splashed (`FloatingOrigin.FixedUpdate`), so time warp gives this fix nothing
  to do. The craft goes on rails, then off rails onto the ground; and days and nights go by, which switch
  lights of the KSC on and off ([The lights of the KSC](the-lights-of-the-ksc.md)). The test checks that
  nothing in them moves the KSC, or puts it back under its sphere;
- **in flight**, from the lowest rate on rails, 5×, KSP moves the floating origin at every frame, and a
  craft covers kilometres in a second. Every move of the origin moves the terrain sphere, and this fix moves
  each static out of it along
  ([Keeping a static out of its sphere in place](../../the-fix.md#keeping-a-static-out-of-its-sphere-in-place)):
  if it missed one, the static would be left behind, and this fix would take where it was left as its new
  place. On Kerbin, KSP does not allow time warp on rails in the atmosphere, so no craft flies in time warp
  near the KSC: the test is played on the Mun, which has no atmosphere.

## On the ground

### The test

KSP 1.12.5 with Harmony, ModuleManager, KSP Community Fixes 1.41.1 and [KSP Diag - Terrain
Height](https://github.com/lhervier/KSP-Diag-TerrainHeight), which reads, under a craft, the first surface a ray
pointed straight down meets, here the deck of the runway, and the height KSP computes for the ground at the same spot.
Every figure below is one of its lines: *Difference*, the first minus the second, in millimetres.

In a sandbox game with no craft in it, its time set to 3 600 s, in daylight at the KSC:

1. the rover of [the driving protocol](../../checking/driving-protocol.md),
   [`Diag2-Rover`](../../../../../ksp-auto-tests/ground/statics/non-regression/stock/time-warp/Diag2-Rover.craft), is
   launched onto the runway, its brakes put on at once;
2. time warp on rails at the highest rate, 100 000×, with the `.` key, for three days of Kerbin at least, then back to
   normal time with the `,` key: KSP takes a moment to slow down from 100 000×, and the warp ends after about six
   days;
3. *Warp To* the night at the KSC, nine tenths into its day (noon being half), as from the map view or an alarm; twelve
   seconds later, once the lights of the KSC have read the time, a screenshot along the runway for [The lights of the
   KSC](the-lights-of-the-ksc.md);
4. *Warp To* the next noon at the KSC, the same way.

At the launch and at the end of each warp, once the rover lies still and the digits of Diag Terrain Height have
stopped moving, Diag Terrain Height records the deck under it. That is played without this mod, then with it, its
Statics fix at `logLevel = Debug` (the `Statics` node of [the settings](../../../../common/settings.md)): at that level,
`KSP.log` says each time this fix takes a static out of its sphere or puts it back under it.

### Without this mod

| reading | universal time | local time at the KSC | *Difference* |
|---|---|---|---|
| launched onto the runway | 3,641 s | 0.711 | +4,248.919 |
| after the days at the highest rate | 133,725 s | 0.734 | +4,248.950 |
| *Warp To* the night | 137,354 s | 0.902 | +4,248.905 |
| *Warp To* noon | 150,302 s | 0.501 | +4,248.933 |

| what | value |
|---|---|
| *Difference*, lowest | +4,248.905 |
| *Difference*, highest | +4,248.950 |
| *Difference*, spread | 0.045 mm |
| distance to the centre | 600.1 km |
| float step there | 62.5 mm |

| what | value |
|---|---|
| the highest rate | 100,000× |
| at that rate | 6.02 days of Kerbin, 130,073 s |
| *Warp To* the night | 3,592 s, to local time 0.9000 |
| *Warp To* noon | 12,923 s, to local time 0.5000 |

### With this mod

| reading | universal time | local time at the KSC | *Difference* |
|---|---|---|---|
| launched onto the runway | 3,610 s | 0.710 | +4,301.083 |
| after the days at the highest rate | 135,380 s | 0.810 | +4,301.045 |
| *Warp To* the night | 137,342 s | 0.901 | +4,301.002 |
| *Warp To* noon | 150,301 s | 0.501 | +4,300.994 |

| what | value |
|---|---|
| *Difference*, lowest | +4,300.994 |
| *Difference*, highest | +4,301.083 |
| *Difference*, spread | 0.089 mm |
| distance to the centre | 600.1 km |
| float step there | 62.5 mm |

| what | value |
|---|---|
| the highest rate | 100,000× |
| at that rate | 6.10 days of Kerbin, 131,760 s |
| *Warp To* the night | 1,938 s, to local time 0.9000 |
| *Warp To* noon | 12,935 s, to local time 0.5000 |

In `KSP.log`, this fix takes the KSC out of its sphere as the rover arrives on the runway, once, and never puts it
back under it before the test quits KSP: nothing in between, through the days at 100 000× and the two *Warp To*.
Stripped of the rest:

```
[NMW/Statics] Kerbin: statics placed in double precision (first one, 'KSC', corrected by 46.41 mm)
[NMW/Statics] [DEBUG] Kerbin static 'KSC': out of its sphere, corrected by 46.41 mm
Warping to UT:137318.0. Max Rate Allowed: 5.0x.
Real-time resumed. Current UT is: 137318.0. TgtUT Error is -0.0097s. (Undershot)
Warping to UT:150278.0. Max Rate Allowed: 5.0x.
Real-time resumed. Current UT is: 150278.0. TgtUT Error is -0.0066s. (Undershot)
[KSPUtilMCPServer] Quitting KSP, as asked
```

### What the results show

**Time warp on the ground gives this fix nothing to do, and nothing in it moves the KSC.** Without this mod, the
floating origin does not move under a landed craft, and the deck stays within 0.045 mm through the warp and the two
*Warp To*. With it, the log shows the KSC out of its sphere from the rover's arrival to the end of the test, not put back under
it even for a frame, and the deck stays within 0.089 mm: a KSC put back and left there would have moved it by the
correction this fix made as it took it out, 46.41 mm. While the test plays, both logs show no error, and the
same one exception, as KSP starts: `Terminating stock loader coroutine, this is intended and not an error`, of KSP
Community Fixes. As KSP quits from the flight, the log without this mod shows errors of the Knowledge Base, part of the
game's interface being torn down.

### Played by a script

The test is played by scripts, through [KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer): no AI,
nothing but Python 3 and the command line of [CKAN](https://github.com/KSP-CKAN/CKAN), which installs the mods. They
change the KSP install the environment variable `KSPDIR` points at (its mods, its `settings.cfg`, a game under
`saves/`), and ask first: a clean stock install, kept for the tests, is best. They start KSP and quit it themselves.
In [`ksp-auto-tests/ground/statics/automation/`](../../../../../ksp-auto-tests/ground/statics/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox game `statics`, with no craft in it, and the rover put into its `Ships/VAB` | `_setup` | `python setup.py --step 1` |
| The install: without this mod, or with it, its Statics fix at `logLevel = Debug` | `time-warp-on-the-ground` | `python setup.py --install stock` (or `fix`) |
| The test, on the same install | `time-warp-on-the-ground` | `python run.py --install stock --log on-the-ground-stock.log.gz > on-the-ground-stock.txt` |

`run.py` launches the rover, warps, takes the screenshots of the lights and prints a raw log: one section per reading,
one line per reading of the game. From it and the `KSP.log` of the session, `extract.py` writes the tables of this page
(with `--images`, it also puts the screenshots next to the page of the lights), and `validate.py --install stock` (or
`fix`) checks what this page says of them, one PASS or FAIL per claim: four readings, each on the deck, the rover
landed and at rest; the warp at 100 000× for three days at least, and each *Warp To* at the local time asked; two
*Warp To* in `KSP.log`, no part exploding, no error while the test plays; the deck within half a millimetre over the
four readings; and, with this mod, the KSC taken out of its sphere once, with no warning, and not put back under it
before the test quits KSP. Each script tells how to run it.

The rover, the raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/ground/statics/non-regression/stock/time-warp/`](../../../../../ksp-auto-tests/ground/statics/non-regression/stock/time-warp/):

- the rover: [`Diag2-Rover.craft`](../../../../../ksp-auto-tests/ground/statics/non-regression/stock/time-warp/Diag2-Rover.craft);
- without this mod: [`on-the-ground-stock.txt`](../../../../../ksp-auto-tests/ground/statics/non-regression/stock/time-warp/on-the-ground-stock.txt),
  [`on-the-ground-stock.log.gz`](../../../../../ksp-auto-tests/ground/statics/non-regression/stock/time-warp/on-the-ground-stock.log.gz);
- with this mod: [`on-the-ground-fix.txt`](../../../../../ksp-auto-tests/ground/statics/non-regression/stock/time-warp/on-the-ground-fix.txt),
  [`on-the-ground-fix.log.gz`](../../../../../ksp-auto-tests/ground/statics/non-regression/stock/time-warp/on-the-ground-fix.log.gz).

## In flight, low over a static

### The test

KSP 1.12.5 with Harmony, ModuleManager, KSP Community Fixes 1.41.1, [Kerbal
Konstructs](https://github.com/KSP-RO/Kerbal-Konstructs) and its CustomPreLaunchChecks, at the latest version CKAN
offers (1.12.3.0 and 1.8.1.0 for the runs below), KSP Diag - Terrain Height and KSP Diag - Colliders. Every figure
below is a line of Diag Terrain Height: *Difference*, the first surface a ray pointed straight down meets under the
capsule, here the deck of the launch pad, minus the height KSP computes for the ground at the same spot, in
millimetres.

The static is a launch pad placed with Kerbal Konstructs (*KSC LaunchPad lv 1*, of its *Squad KSC* statics): stock has
no static on the Mun a craft can stand on. It stands near the highest point of the Mun's equator, at latitude
−0.2773°, longitude −132.9521°, with a capsule landed on it: the save
[`statics-time-warp-mun.sfs.zip`](../../../../../ksp-auto-tests/ground/statics/non-regression/stock/time-warp/statics-time-warp-mun.sfs.zip),
and the launch pad in
[`statics-time-warp-mun/`](../../../../../ksp-auto-tests/ground/statics/non-regression/stock/time-warp/statics-time-warp-mun/),
to copy into the `GameData` of KSP. Then:

1. the save loaded, and the capsule read;
2. the space centre, and
   [`Diag2-Rover`](../../../../../ksp-auto-tests/ground/statics/non-regression/stock/time-warp/Diag2-Rover.craft)
   launched onto the runway: not from the launchpad, which KSP clears before a launch, recovering whatever stands on
   a launch pad, this one included;
3. the rover put on a circular orbit of the Mun 9 000 m up (`Alt+F12 → Cheats → Set Orbit`), inclined by the
   capsule's latitude, its southernmost point over the capsule, 60 km before it: KSP allows every rate of time warp on
   rails once the orbit is 250 m above the Mun's highest relief, 8 300 m;
4. time warp on rails at 10×, with the `.` key, until the rover is past the capsule and 40 km from it, then back to
   normal time;
5. *Switch To* the capsule, from the map view, and the capsule read again.

A reading: once the capsule lies still and the digits of Diag Terrain Height have stopped moving, Diag Terrain Height
records the deck under it. That is played without this mod, then with it, its Statics fix at `logLevel = Debug`.

### The pass

The same in both runs below, and in every run: the rover passes 3.0 km from the capsule, 9 000 m up, 3 km above the
capsule, at 549 m/s over the ground. This fix takes a static out of its sphere within 27.5 km of the craft flown and
puts it back beyond 30.25 km: the time warp starts 56 km from the capsule and stops 40 km past it, and the rover is
within 30.25 km of it for 11 seconds, all of them at 10×.

### Without this mod

| reading | universal time | *Difference* |
|---|---|---|
| the save loaded | 74,571 s | +27,579.762 |
| after the pass, *Switch To* the capsule | 74,780 s | +27,614.027 |

| what | value |
|---|---|
| *Difference*, after minus before | +34.265 |
| distance to the centre | 205.9 km |
| float step there | 15.6 mm |

| what | value |
|---|---|
| the rate | 10× |
| the rover's altitude at the closest | 9,000 m |
| the capsule's altitude | 5,977 m |
| the rover's speed over the ground | 549 m/s |
| the closest to the capsule | 3,025 m |
| from the capsule as the time warp starts | 56,329 m |
| from the capsule as it stops | 40,716 m |
| the time warp, in real time | 17.9 s |
| within 30.25 km of the capsule | 11.0 s, 75 readings |
| the lowest rate within 30.25 km | 10× |

Played four times: the launch pad came back 34.265, 34.243 and 33.180 mm higher in three runs, and 0.029 mm in one.
The *Switch To* loads the capsule's scene again, and where the launch pad comes back is a draw of that loading, as in
[Checking the statics: loading the same save](../../checking/loading.md): two float steps here, or none.

### With this mod

| reading | universal time | *Difference* |
|---|---|---|
| the save loaded | 74,602 s | +27,575.032 |
| after the pass, *Switch To* the capsule | 74,809 s | +27,575.050 |

| what | value |
|---|---|
| *Difference*, after minus before | +0.018 |
| distance to the centre | 205.9 km |
| float step there | 15.6 mm |

| what | value |
|---|---|
| the rate | 10× |
| the rover's altitude at the closest | 9,000 m |
| the capsule's altitude | 5,977 m |
| the rover's speed over the ground | 549 m/s |
| the closest to the capsule | 3,026 m |
| from the capsule as the time warp starts | 56,391 m |
| from the capsule as it stops | 40,221 m |
| the time warp, in real time | 17.8 s |
| within 30.25 km of the capsule | 11.0 s, 75 readings |
| the lowest rate within 30.25 km | 10× |

In `KSP.log`, this fix takes the launch pad (its group, `NewGroup`) out of its sphere as the capsule is loaded, and
puts it back as the game goes to the space centre; it takes it out again as the rover comes within reach, in time
warp, and puts it back as the rover leaves, still in time warp; then once more after the *Switch To*, until the test
quits KSP. On the way, as Set Orbit places the rover, this fix takes the Armstrong Memorial, a stock static of the
Mun, out of its sphere and back. Stripped of the rest:

```
[FLIGHT GLOBALS]: Switching To Vessel Capsule
[NMW/Statics] Mun: statics placed in double precision (first one, 'NewGroup', corrected by 12.57 mm)
[NMW/Statics] [DEBUG] Mun static 'NewGroup': out of its sphere, corrected by 12.57 mm
[NMW/Statics] [DEBUG] Mun static 'NewGroup': back under its sphere
[FLIGHT GLOBALS]: Switching To Vessel Diag2-Rover
[NMW/Statics] [DEBUG] Mun static 'ArmstrongMemorial': out of its sphere, corrected by 27.27 mm
[NMW/Statics] [DEBUG] Mun static 'ArmstrongMemorial': back under its sphere
[NMW/Statics] [DEBUG] Mun static 'NewGroup': out of its sphere, corrected by 26.53 mm
[NMW/Statics] [DEBUG] Mun static 'NewGroup': back under its sphere
[FLIGHT GLOBALS]: Switching To Vessel Capsule
[NMW/Statics] [DEBUG] Mun static 'NewGroup': out of its sphere, corrected by 33.32 mm
[KSPUtilMCPServer] Quitting KSP, as asked
```

### What the results show

**The launch pad follows the moves of the world in time warp, and comes back where it was.** With this fix, the log
shows it out of its sphere for the whole time the rover is within reach, all of it at 10×, where KSP moves the
floating origin at every frame; after the *Switch To*, the capsule reads it 0.018 mm from where it was before the
pass. Had this fix left it behind during the pass, it would have taken where it was left as its new place. Without
this mod, where the launch pad comes back after the *Switch To* is a draw of the loading: 33 to 34 mm away in three
runs out of four. Both logs show the same errors, as the save is first loaded, before the rover is launched: the
exception of KSP Community Fixes as KSP starts (`Terminating stock loader coroutine, this is intended and not an
error`), `CompileID failed because it reached the scene root without finding a 'SpaceCenter' game object`,
`Triggers on concave MeshColliders are not supported` twice, and `Material doesn't have a texture property
'_MainTex'`, the first time Kerbal Konstructs shows the launch pad; none from the launch of the rover to the end of
the test. As KSP quits from the flight, the log with this mod shows an exception of the game's interface being torn
down.

### Played by a script

The test is played by scripts, through [KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer), as [on
the ground](#played-by-a-script), on the installs of Kerbal Konstructs. In
[`ksp-auto-tests/ground/statics/automation/`](../../../../../ksp-auto-tests/ground/statics/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox game `statics`, the save put into it, and the rover put into its `Ships/VAB` | `_setup` | `python setup.py --step 1` |
| The install, the launch pad merged into its `GameData`: without this mod, or with it, its Statics fix at `logLevel = Debug` | `time-warp-in-flight` | `python setup.py --install kk-stock` (or `kk-fix`) |
| The test, on the same install | `time-warp-in-flight` | `python run.py --install kk-stock --log in-flight-kk-stock.log.gz > in-flight-kk-stock.txt` |

`run.py` loads the save, flies the rover over the capsule and prints a raw log: one section per step, one line per
reading of the game, the distance to the capsule and the rate of time warp read about seven times a second during
the pass. From it and the `KSP.log` of the session, `extract.py` writes the tables of this part, and
`validate.py --install kk-stock` (or `kk-fix`) checks what this part says of them, one PASS or FAIL per claim: two
readings, the capsule landed on the deck and at rest; the rover within 27.5 km of the capsule, the time warp at 10×
starting and stopping beyond 30.25 km, and at 10× all the time the rover is within it; no part exploding, no warning
of this fix, no error from the launch of the rover until the test quits KSP; and, with this mod, the launch pad the
first static of the Mun taken out of its sphere, out and back at the first reading, out and back once during the
pass, out after the *Switch To* and not back before the test quits KSP, and back within half a millimetre of where it
was. Without this mod, how far the launch pad comes back is read, not judged: a draw. Each script tells how to run it.

The raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/ground/statics/non-regression/stock/time-warp/`](../../../../../ksp-auto-tests/ground/statics/non-regression/stock/time-warp/):

- without this mod: [`in-flight-kk-stock.txt`](../../../../../ksp-auto-tests/ground/statics/non-regression/stock/time-warp/in-flight-kk-stock.txt),
  [`in-flight-kk-stock.log.gz`](../../../../../ksp-auto-tests/ground/statics/non-regression/stock/time-warp/in-flight-kk-stock.log.gz);
- with this mod: [`in-flight-kk-fix.txt`](../../../../../ksp-auto-tests/ground/statics/non-regression/stock/time-warp/in-flight-kk-fix.txt),
  [`in-flight-kk-fix.log.gz`](../../../../../ksp-auto-tests/ground/statics/non-regression/stock/time-warp/in-flight-kk-fix.log.gz).
