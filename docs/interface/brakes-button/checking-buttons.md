# Checking the three buttons

Part of [No More Workarounds](../../../README.md#interface), [Brakes Button Fix](README.md). In flight, the pointer
rests on the lower left of the brakes button, then on its middle; then each is clicked, and the lights and gear buttons
are clicked on their lower left. Does each button respond wherever it shows? Played without this fix, then with it.

## The install

KSP 1.12.5 with KSP Community Fixes 1.41.1, in French, in a 1280 × 720 window, interface at 100 %, with
Brakes Button Fix at `Debug` for *With this fix*. KSPCF's altimeter is at its default place.
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer) is installed in both, to play the
protocol by script.

## The protocol

The save is [brakes-button.sfs](../../../ksp-auto-tests/interface/brakes-button/brakes-button.sfs): a small capsule with its pilot on the launch
pad of a sandbox game, its brakes, lights and gear off. Copy it into the folder of a sandbox game, and load
it.

1. Rest the pointer on the lower left of the brakes button, the plate marked (!) right of the altimeter, below
   the lights and gear buttons: left of its icon, near its lower edge.
2. Rest the pointer on the middle of the brakes button.
3. Click the lower left of the brakes button.
4. Click its middle.
5. Click its lower left again.
6. Click the lower left of the lights button, the top one.
7. Click the lower left of the gear button, between the two others.

**Played by a script.** [run-buttons.py](../../../ksp-auto-tests/interface/brakes-button/automation/run-buttons.py) plays it through
KSP-Util-MCPServer. Python 3 only, nothing to install: start KSP with KSP-Util-MCPServer, copy the save into a
sandbox game, then run `python run-buttons.py --folder <your sandbox game> --protocol buttons --out out`. It
moves the pointer and clicks with the mouse tools of KSP-Util-MCPServer. It finds each button by moving the
pointer over the screen first and reading what lies under it: for the brakes button, the rectangle over which
it lies under the pointer, whatever lies over it; for the lights and gear buttons, each partly beneath the one
above it, the rectangle over which each is on top. The lower left of a button is a quarter of the way across
that rectangle from its left edge, and three quarters of the way down: 801 pixels from the left and 76 from
the top for the brakes button here. Between two steps, the pointer rests in the middle of the screen, away
from the top, where it would open the altimeter's drawer.

A screenshot follows each step, the pointer resting, but for steps 1 and 2, where it stays on the button.
Screenshots do not show the mouse cursor: at steps 1 and 2, it is drawn where it was. The images below are
the top of the screen around the buttons, five buttons' widths wide, zoomed to 640 pixels wide. A button that is on shows a white icon; off, a black one.

## On stock

Read off the screenshots below:

| Step | Brakes | Lights | Gear |
|---|---|---|---|
| 1. Pointer on the lower left of the brakes button | off, **does not light up, no tooltip** | off | off |
| 2. Pointer on its middle | off, lights up, its tooltip shows | off | off |
| 3. Click on its lower left | **off** | off | off |
| 4. Click on its middle | on | off | off |
| 5. Click on its lower left again | **on** | off | off |
| 6. Click on the lower left of the lights button | on | on | off |
| 7. Click on the lower left of the gear button | on | on | on |

Both clicks on the lower left of the brakes button do nothing, and the pointer there does not light it up:
something else takes them. The middle of the button, and the lower left of the two others, respond.

<p class="thumbs"><a href="imgs/checking-buttons/stock/0-flight.jpg"><img src="imgs/checking-buttons/stock/0-flight.jpg" width="96"></a> <a href="imgs/checking-buttons/stock/1-pointer-lower-left.jpg"><img src="imgs/checking-buttons/stock/1-pointer-lower-left.jpg" width="96"></a> <a href="imgs/checking-buttons/stock/2-pointer-middle.jpg"><img src="imgs/checking-buttons/stock/2-pointer-middle.jpg" width="96"></a> <a href="imgs/checking-buttons/stock/3-click-brakes-lower-left.jpg"><img src="imgs/checking-buttons/stock/3-click-brakes-lower-left.jpg" width="96"></a> <a href="imgs/checking-buttons/stock/4-click-brakes-middle.jpg"><img src="imgs/checking-buttons/stock/4-click-brakes-middle.jpg" width="96"></a> <a href="imgs/checking-buttons/stock/5-click-brakes-lower-left-again.jpg"><img src="imgs/checking-buttons/stock/5-click-brakes-lower-left-again.jpg" width="96"></a> <a href="imgs/checking-buttons/stock/6-click-lights-lower-left.jpg"><img src="imgs/checking-buttons/stock/6-click-lights-lower-left.jpg" width="96"></a> <a href="imgs/checking-buttons/stock/7-click-gear-lower-left.jpg"><img src="imgs/checking-buttons/stock/7-click-gear-lower-left.jpg" width="96"></a></p>

<details>
<summary>The eight screenshots, on stock</summary>

At the start:

![At the start, on stock](imgs/checking-buttons/stock/0-flight.jpg)

The pointer on the lower left of the brakes button:

![The pointer on the lower left of the brakes button, on stock](imgs/checking-buttons/stock/1-pointer-lower-left.jpg)

The pointer on the middle of the brakes button:

![The pointer on the middle of the brakes button, on stock](imgs/checking-buttons/stock/2-pointer-middle.jpg)

After the click on the lower left of the brakes button:

![After the click on the lower left of the brakes button, on stock](imgs/checking-buttons/stock/3-click-brakes-lower-left.jpg)

After the click on its middle:

![After the click on its middle, on stock](imgs/checking-buttons/stock/4-click-brakes-middle.jpg)

After the second click on its lower left:

![After the second click on its lower left, on stock](imgs/checking-buttons/stock/5-click-brakes-lower-left-again.jpg)

After the click on the lower left of the lights button:

![After the click on the lower left of the lights button, on stock](imgs/checking-buttons/stock/6-click-lights-lower-left.jpg)

After the click on the lower left of the gear button:

![After the click on the lower left of the gear button, on stock](imgs/checking-buttons/stock/7-click-gear-lower-left.jpg)

</details>

## With this fix

Read off the screenshots below:

| Step | Brakes | Lights | Gear |
|---|---|---|---|
| 1. Pointer on the lower left of the brakes button | off, **lights up, its tooltip shows** | off | off |
| 2. Pointer on its middle | off, lights up, its tooltip shows | off | off |
| 3. Click on its lower left | **on** | off | off |
| 4. Click on its middle | off | off | off |
| 5. Click on its lower left again | **on** | off | off |
| 6. Click on the lower left of the lights button | on | on | off |
| 7. Click on the lower left of the gear button | on | on | on |

The lower left of the brakes button responds as its middle does, and the two other buttons as on stock. The
fix's log says where it found the frame, and that the pointer went through it at step 1 and at both clicks on
the lower left:

```
[KSPFixBrakesButton] [DEBUG] Altimeter frame found, 30 images, drawn over the buttons Light, Gear, Brakes
[KSPFixBrakesButton] [DEBUG] Pointer at (801, 76), over the Brakes button where the altimeter's frame does not show: clicks go through to the button
```

<p class="thumbs"><a href="imgs/checking-buttons/fix/0-flight.jpg"><img src="imgs/checking-buttons/fix/0-flight.jpg" width="96"></a> <a href="imgs/checking-buttons/fix/1-pointer-lower-left.jpg"><img src="imgs/checking-buttons/fix/1-pointer-lower-left.jpg" width="96"></a> <a href="imgs/checking-buttons/fix/2-pointer-middle.jpg"><img src="imgs/checking-buttons/fix/2-pointer-middle.jpg" width="96"></a> <a href="imgs/checking-buttons/fix/3-click-brakes-lower-left.jpg"><img src="imgs/checking-buttons/fix/3-click-brakes-lower-left.jpg" width="96"></a> <a href="imgs/checking-buttons/fix/4-click-brakes-middle.jpg"><img src="imgs/checking-buttons/fix/4-click-brakes-middle.jpg" width="96"></a> <a href="imgs/checking-buttons/fix/5-click-brakes-lower-left-again.jpg"><img src="imgs/checking-buttons/fix/5-click-brakes-lower-left-again.jpg" width="96"></a> <a href="imgs/checking-buttons/fix/6-click-lights-lower-left.jpg"><img src="imgs/checking-buttons/fix/6-click-lights-lower-left.jpg" width="96"></a> <a href="imgs/checking-buttons/fix/7-click-gear-lower-left.jpg"><img src="imgs/checking-buttons/fix/7-click-gear-lower-left.jpg" width="96"></a></p>

<details>
<summary>The eight screenshots, with this fix</summary>

At the start:

![At the start, with this fix](imgs/checking-buttons/fix/0-flight.jpg)

The pointer on the lower left of the brakes button:

![The pointer on the lower left of the brakes button, with this fix](imgs/checking-buttons/fix/1-pointer-lower-left.jpg)

The pointer on the middle of the brakes button:

![The pointer on the middle of the brakes button, with this fix](imgs/checking-buttons/fix/2-pointer-middle.jpg)

After the click on the lower left of the brakes button:

![After the click on the lower left of the brakes button, with this fix](imgs/checking-buttons/fix/3-click-brakes-lower-left.jpg)

After the click on its middle:

![After the click on its middle, with this fix](imgs/checking-buttons/fix/4-click-brakes-middle.jpg)

After the second click on its lower left:

![After the second click on its lower left, with this fix](imgs/checking-buttons/fix/5-click-brakes-lower-left-again.jpg)

After the click on the lower left of the lights button:

![After the click on the lower left of the lights button, with this fix](imgs/checking-buttons/fix/6-click-lights-lower-left.jpg)

After the click on the lower left of the gear button:

![After the click on the lower left of the gear button, with this fix](imgs/checking-buttons/fix/7-click-gear-lower-left.jpg)

</details>
