# Checking a kerbal on EVA

Part of [No More Workarounds](../../../README.md#interface), [Brakes Button Fix](README.md). A kerbal on EVA keeps the
three buttons right of the altimeter, and its lights button toggles the kerbal's lamp. The protocol of
[the three buttons](checking-buttons.md) is played again with the kerbal as the active vessel. Does each button respond
wherever it shows, and does the lamp follow the lights button? Played without this fix, then with it.

## The install

KSP 1.12.5 with KSP Community Fixes 1.41.1, in French, in a 1280 × 720 window, interface at 100 %, with
Brakes Button Fix at `Debug` for *With this fix*. KSPCF's altimeter is at its default place.
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer) is installed in both, to play the
protocol by script.

## The protocol

The save is [brakes-button-eva.sfs](../../../ksp-auto-tests/interface/brakes-button/brakes-button-eva.sfs): the small capsule of
[brakes-button.sfs](../../../ksp-auto-tests/interface/brakes-button/brakes-button.sfs) on the launch pad, at night, its pilot on EVA standing next to
it and facing it, the active vessel, the kerbal's brakes, lights and gear off. Copy it into the folder of a
sandbox game, and load it.

1. Move the camera close to the kerbal, from its side, the capsule in sight.
2. Rest the pointer on the lower left of the brakes button, the plate marked (!) right of the altimeter, below
   the lights and gear buttons: left of its icon, near its lower edge.
3. Rest the pointer on the middle of the brakes button.
4. Click the lower left of the brakes button.
5. Click its middle.
6. Click its lower left again.
7. Click the lower left of the lights button, the top one.
8. Click the lower left of the gear button, between the two others.

**Played by a script.** [run-buttons.py](../../../ksp-auto-tests/interface/brakes-button/automation/run-buttons.py) plays it through
KSP-Util-MCPServer, as it plays [the three buttons](checking-buttons.md#the-protocol): copy the save into a
sandbox game, then run `python run-buttons.py --folder <your sandbox game> --protocol eva --out out`. It sets
the camera 5 m from the kerbal, looking west, 15 degrees from above, finds the buttons and clicks them as for
the three buttons, at the same points: 801 pixels from the left and 76 from the top for the lower left of the
brakes button.

A screenshot follows each step, as for the three buttons: the top of the screen around the buttons, zoomed to
640 pixels wide. A button that is on shows a white icon; off, a black one. At the start and after the click on
the lights button, the kerbal and the capsule are shot too: the middle of the screen, from 40 % to 75 % of its
width and from 18 % to 62 % of its height, zoomed to 640 pixels wide. The kerbal's lamp, when on, lights the
capsule.

## On stock

Read off the screenshots below:

| Step | Brakes | Lights | Gear |
|---|---|---|---|
| 2. Pointer on the lower left of the brakes button | off, **does not light up, no tooltip** | off | off |
| 3. Pointer on its middle | off, lights up, its tooltip shows | off | off |
| 4. Click on its lower left | **off** | off | off |
| 5. Click on its middle | on | off | off |
| 6. Click on its lower left again | **on** | off | off |
| 7. Click on the lower left of the lights button | on | on, **the lamp lights the capsule** | off |
| 8. Click on the lower left of the gear button | on | on | on |

On EVA as in the capsule, both clicks on the lower left of the brakes button do nothing, and the pointer there
does not light it up. The middle of the button, and the lower left of the two others, respond; the lamp follows
the lights button.

<p class="thumbs"><a href="imgs/checking-eva/stock/0-flight.jpg"><img src="imgs/checking-eva/stock/0-flight.jpg" width="96"></a> <a href="imgs/checking-eva/stock/0-kerbal.jpg"><img src="imgs/checking-eva/stock/0-kerbal.jpg" width="96"></a> <a href="imgs/checking-eva/stock/1-pointer-lower-left.jpg"><img src="imgs/checking-eva/stock/1-pointer-lower-left.jpg" width="96"></a> <a href="imgs/checking-eva/stock/2-pointer-middle.jpg"><img src="imgs/checking-eva/stock/2-pointer-middle.jpg" width="96"></a> <a href="imgs/checking-eva/stock/3-click-brakes-lower-left.jpg"><img src="imgs/checking-eva/stock/3-click-brakes-lower-left.jpg" width="96"></a> <a href="imgs/checking-eva/stock/4-click-brakes-middle.jpg"><img src="imgs/checking-eva/stock/4-click-brakes-middle.jpg" width="96"></a> <a href="imgs/checking-eva/stock/5-click-brakes-lower-left-again.jpg"><img src="imgs/checking-eva/stock/5-click-brakes-lower-left-again.jpg" width="96"></a> <a href="imgs/checking-eva/stock/6-click-lights-lower-left.jpg"><img src="imgs/checking-eva/stock/6-click-lights-lower-left.jpg" width="96"></a> <a href="imgs/checking-eva/stock/6-kerbal.jpg"><img src="imgs/checking-eva/stock/6-kerbal.jpg" width="96"></a> <a href="imgs/checking-eva/stock/7-click-gear-lower-left.jpg"><img src="imgs/checking-eva/stock/7-click-gear-lower-left.jpg" width="96"></a></p>

<details>
<summary>The ten screenshots, on stock</summary>

At the start:

![At the start, on stock](imgs/checking-eva/stock/0-flight.jpg)

The kerbal and the capsule at the start:

![The kerbal and the capsule at the start, on stock](imgs/checking-eva/stock/0-kerbal.jpg)

The pointer on the lower left of the brakes button:

![The pointer on the lower left of the brakes button, on stock](imgs/checking-eva/stock/1-pointer-lower-left.jpg)

The pointer on the middle of the brakes button:

![The pointer on the middle of the brakes button, on stock](imgs/checking-eva/stock/2-pointer-middle.jpg)

After the click on the lower left of the brakes button:

![After the click on the lower left of the brakes button, on stock](imgs/checking-eva/stock/3-click-brakes-lower-left.jpg)

After the click on its middle:

![After the click on its middle, on stock](imgs/checking-eva/stock/4-click-brakes-middle.jpg)

After the second click on its lower left:

![After the second click on its lower left, on stock](imgs/checking-eva/stock/5-click-brakes-lower-left-again.jpg)

After the click on the lower left of the lights button:

![After the click on the lower left of the lights button, on stock](imgs/checking-eva/stock/6-click-lights-lower-left.jpg)

The kerbal and the capsule after the click on the lights button:

![The kerbal and the capsule after the click on the lights button, on stock](imgs/checking-eva/stock/6-kerbal.jpg)

After the click on the lower left of the gear button:

![After the click on the lower left of the gear button, on stock](imgs/checking-eva/stock/7-click-gear-lower-left.jpg)

</details>

## With this fix

Read off the screenshots below:

| Step | Brakes | Lights | Gear |
|---|---|---|---|
| 2. Pointer on the lower left of the brakes button | off, **lights up, its tooltip shows** | off | off |
| 3. Pointer on its middle | off, lights up, its tooltip shows | off | off |
| 4. Click on its lower left | **on** | off | off |
| 5. Click on its middle | off | off | off |
| 6. Click on its lower left again | **on** | off | off |
| 7. Click on the lower left of the lights button | on | on, **the lamp lights the capsule** | off |
| 8. Click on the lower left of the gear button | on | on | on |

The lower left of the brakes button responds as its middle does, the two other buttons as on stock, and the
lamp follows the lights button. The fix's log says that the pointer went through the frame at step 2 and at
both clicks on the lower left:

```
[KSPFixBrakesButton] [DEBUG] Pointer at (801, 76), over the Brakes button where the altimeter's frame does not show: clicks go through to the button
```

<p class="thumbs"><a href="imgs/checking-eva/fix/0-flight.jpg"><img src="imgs/checking-eva/fix/0-flight.jpg" width="96"></a> <a href="imgs/checking-eva/fix/0-kerbal.jpg"><img src="imgs/checking-eva/fix/0-kerbal.jpg" width="96"></a> <a href="imgs/checking-eva/fix/1-pointer-lower-left.jpg"><img src="imgs/checking-eva/fix/1-pointer-lower-left.jpg" width="96"></a> <a href="imgs/checking-eva/fix/2-pointer-middle.jpg"><img src="imgs/checking-eva/fix/2-pointer-middle.jpg" width="96"></a> <a href="imgs/checking-eva/fix/3-click-brakes-lower-left.jpg"><img src="imgs/checking-eva/fix/3-click-brakes-lower-left.jpg" width="96"></a> <a href="imgs/checking-eva/fix/4-click-brakes-middle.jpg"><img src="imgs/checking-eva/fix/4-click-brakes-middle.jpg" width="96"></a> <a href="imgs/checking-eva/fix/5-click-brakes-lower-left-again.jpg"><img src="imgs/checking-eva/fix/5-click-brakes-lower-left-again.jpg" width="96"></a> <a href="imgs/checking-eva/fix/6-click-lights-lower-left.jpg"><img src="imgs/checking-eva/fix/6-click-lights-lower-left.jpg" width="96"></a> <a href="imgs/checking-eva/fix/6-kerbal.jpg"><img src="imgs/checking-eva/fix/6-kerbal.jpg" width="96"></a> <a href="imgs/checking-eva/fix/7-click-gear-lower-left.jpg"><img src="imgs/checking-eva/fix/7-click-gear-lower-left.jpg" width="96"></a></p>

<details>
<summary>The ten screenshots, with this fix</summary>

At the start:

![At the start, with this fix](imgs/checking-eva/fix/0-flight.jpg)

The kerbal and the capsule at the start:

![The kerbal and the capsule at the start, with this fix](imgs/checking-eva/fix/0-kerbal.jpg)

The pointer on the lower left of the brakes button:

![The pointer on the lower left of the brakes button, with this fix](imgs/checking-eva/fix/1-pointer-lower-left.jpg)

The pointer on the middle of the brakes button:

![The pointer on the middle of the brakes button, with this fix](imgs/checking-eva/fix/2-pointer-middle.jpg)

After the click on the lower left of the brakes button:

![After the click on the lower left of the brakes button, with this fix](imgs/checking-eva/fix/3-click-brakes-lower-left.jpg)

After the click on its middle:

![After the click on its middle, with this fix](imgs/checking-eva/fix/4-click-brakes-middle.jpg)

After the second click on its lower left:

![After the second click on its lower left, with this fix](imgs/checking-eva/fix/5-click-brakes-lower-left-again.jpg)

After the click on the lower left of the lights button:

![After the click on the lower left of the lights button, with this fix](imgs/checking-eva/fix/6-click-lights-lower-left.jpg)

The kerbal and the capsule after the click on the lights button:

![The kerbal and the capsule after the click on the lights button, with this fix](imgs/checking-eva/fix/6-kerbal.jpg)

After the click on the lower left of the gear button:

![After the click on the lower left of the gear button, with this fix](imgs/checking-eva/fix/7-click-gear-lower-left.jpg)

</details>
