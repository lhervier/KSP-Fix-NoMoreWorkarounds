# Checking other interface scales

Part of [No More Workarounds](../../../README.md#interface), [Brakes Button Fix](README.md). The interface scale and the
altimeter's own scale change the size and the place of the altimeter and of the three buttons. The protocol of [the
three buttons](checking-buttons.md) is played at an interface scale of 150 %, then with the altimeter alone at 80 %. Do
the buttons respond wherever they show? Played without this fix, then with it, in each.

## The install

The same as for [the three buttons](checking-buttons.md#the-install), but with, set by hand in KSP's
`settings.cfg` before KSP starts:

- **Interface at 150 %**: `UI_SCALE = 1.5`, the altimeter's own scale left at `UI_SCALE_ALTIMETER = 1`.
- **Altimeter at 80 %**: `UI_SCALE = 1`, `UI_SCALE_ALTIMETER = 0.8`.

<img src="imgs/checking-interface-scales/interface-150.jpg" width="640" alt="The flight view, interface at 150 %">

<img src="imgs/checking-interface-scales/altimeter-80.jpg" width="640" alt="The flight view, the altimeter at 80 %">

## The protocol

The protocol of [the three buttons](checking-buttons.md#the-protocol), with its save,
[brakes-button.sfs](../../../ksp-auto-tests/interface/brakes-button/brakes-button.sfs), played by [run-buttons.py](../../../ksp-auto-tests/interface/brakes-button/automation/run-buttons.py)
with `--protocol buttons`: it finds the buttons whatever their size, and crops the screenshots to five buttons'
widths, so the images look alike. The lower left of the brakes button is 1062 pixels from the left and 115
from the top at 150 %, 754 and 61 with the altimeter at 80 %. The pointer drawn at steps 1 and 2 keeps its
size: the system's pointer does not follow the interface scale. A button that is on shows a white icon; off, a black one.

## The results

Read off the screenshots below. For each step, the brakes button when the pointer rests on it, or which
buttons are on after the click:

| Step | 150 %, stock | 150 %, this fix | Altimeter 80 %, stock | Altimeter 80 %, this fix |
|---|---|---|---|---|
| 1. Pointer on the lower left of the brakes button | not lit, no tooltip | **lit, tooltip** | not lit, no tooltip | **lit, tooltip** |
| 2. Pointer on its middle | lit, tooltip | lit, tooltip | lit, tooltip | lit, tooltip |
| 3. Click on its lower left | **none** | **brakes** | **none** | **brakes** |
| 4. Click on its middle | brakes | none | brakes | none |
| 5. Click on its lower left again | **brakes** | **brakes** | **brakes** | **brakes** |
| 6. Click on the lower left of the lights button | brakes, lights | brakes, lights | brakes, lights | brakes, lights |
| 7. Click on the lower left of the gear button | all three | all three | all three | all three |

At both scales, on stock, the lower left of the brakes button does not respond; with this fix, it does, and the
two other buttons respond as on stock.

## Interface at 150 %

<p class="thumbs"><a href="imgs/checking-interface-scales/interface-150/stock/0-flight.jpg"><img src="imgs/checking-interface-scales/interface-150/stock/0-flight.jpg" width="96"></a> <a href="imgs/checking-interface-scales/interface-150/stock/1-pointer-lower-left.jpg"><img src="imgs/checking-interface-scales/interface-150/stock/1-pointer-lower-left.jpg" width="96"></a> <a href="imgs/checking-interface-scales/interface-150/stock/2-pointer-middle.jpg"><img src="imgs/checking-interface-scales/interface-150/stock/2-pointer-middle.jpg" width="96"></a> <a href="imgs/checking-interface-scales/interface-150/stock/3-click-brakes-lower-left.jpg"><img src="imgs/checking-interface-scales/interface-150/stock/3-click-brakes-lower-left.jpg" width="96"></a> <a href="imgs/checking-interface-scales/interface-150/stock/4-click-brakes-middle.jpg"><img src="imgs/checking-interface-scales/interface-150/stock/4-click-brakes-middle.jpg" width="96"></a> <a href="imgs/checking-interface-scales/interface-150/stock/5-click-brakes-lower-left-again.jpg"><img src="imgs/checking-interface-scales/interface-150/stock/5-click-brakes-lower-left-again.jpg" width="96"></a> <a href="imgs/checking-interface-scales/interface-150/stock/6-click-lights-lower-left.jpg"><img src="imgs/checking-interface-scales/interface-150/stock/6-click-lights-lower-left.jpg" width="96"></a> <a href="imgs/checking-interface-scales/interface-150/stock/7-click-gear-lower-left.jpg"><img src="imgs/checking-interface-scales/interface-150/stock/7-click-gear-lower-left.jpg" width="96"></a></p>

<details>
<summary>The eight screenshots, at 150 %, on stock</summary>

At the start:

![At the start, at 150 %, on stock](imgs/checking-interface-scales/interface-150/stock/0-flight.jpg)

The pointer on the lower left of the brakes button:

![The pointer on the lower left of the brakes button, at 150 %, on stock](imgs/checking-interface-scales/interface-150/stock/1-pointer-lower-left.jpg)

The pointer on the middle of the brakes button:

![The pointer on the middle of the brakes button, at 150 %, on stock](imgs/checking-interface-scales/interface-150/stock/2-pointer-middle.jpg)

After the click on the lower left of the brakes button:

![After the click on the lower left of the brakes button, at 150 %, on stock](imgs/checking-interface-scales/interface-150/stock/3-click-brakes-lower-left.jpg)

After the click on its middle:

![After the click on its middle, at 150 %, on stock](imgs/checking-interface-scales/interface-150/stock/4-click-brakes-middle.jpg)

After the second click on its lower left:

![After the second click on its lower left, at 150 %, on stock](imgs/checking-interface-scales/interface-150/stock/5-click-brakes-lower-left-again.jpg)

After the click on the lower left of the lights button:

![After the click on the lower left of the lights button, at 150 %, on stock](imgs/checking-interface-scales/interface-150/stock/6-click-lights-lower-left.jpg)

After the click on the lower left of the gear button:

![After the click on the lower left of the gear button, at 150 %, on stock](imgs/checking-interface-scales/interface-150/stock/7-click-gear-lower-left.jpg)

</details>

<p class="thumbs"><a href="imgs/checking-interface-scales/interface-150/fix/0-flight.jpg"><img src="imgs/checking-interface-scales/interface-150/fix/0-flight.jpg" width="96"></a> <a href="imgs/checking-interface-scales/interface-150/fix/1-pointer-lower-left.jpg"><img src="imgs/checking-interface-scales/interface-150/fix/1-pointer-lower-left.jpg" width="96"></a> <a href="imgs/checking-interface-scales/interface-150/fix/2-pointer-middle.jpg"><img src="imgs/checking-interface-scales/interface-150/fix/2-pointer-middle.jpg" width="96"></a> <a href="imgs/checking-interface-scales/interface-150/fix/3-click-brakes-lower-left.jpg"><img src="imgs/checking-interface-scales/interface-150/fix/3-click-brakes-lower-left.jpg" width="96"></a> <a href="imgs/checking-interface-scales/interface-150/fix/4-click-brakes-middle.jpg"><img src="imgs/checking-interface-scales/interface-150/fix/4-click-brakes-middle.jpg" width="96"></a> <a href="imgs/checking-interface-scales/interface-150/fix/5-click-brakes-lower-left-again.jpg"><img src="imgs/checking-interface-scales/interface-150/fix/5-click-brakes-lower-left-again.jpg" width="96"></a> <a href="imgs/checking-interface-scales/interface-150/fix/6-click-lights-lower-left.jpg"><img src="imgs/checking-interface-scales/interface-150/fix/6-click-lights-lower-left.jpg" width="96"></a> <a href="imgs/checking-interface-scales/interface-150/fix/7-click-gear-lower-left.jpg"><img src="imgs/checking-interface-scales/interface-150/fix/7-click-gear-lower-left.jpg" width="96"></a></p>

<details>
<summary>The eight screenshots, at 150 %, with this fix</summary>

At the start:

![At the start, at 150 %, with this fix](imgs/checking-interface-scales/interface-150/fix/0-flight.jpg)

The pointer on the lower left of the brakes button:

![The pointer on the lower left of the brakes button, at 150 %, with this fix](imgs/checking-interface-scales/interface-150/fix/1-pointer-lower-left.jpg)

The pointer on the middle of the brakes button:

![The pointer on the middle of the brakes button, at 150 %, with this fix](imgs/checking-interface-scales/interface-150/fix/2-pointer-middle.jpg)

After the click on the lower left of the brakes button:

![After the click on the lower left of the brakes button, at 150 %, with this fix](imgs/checking-interface-scales/interface-150/fix/3-click-brakes-lower-left.jpg)

After the click on its middle:

![After the click on its middle, at 150 %, with this fix](imgs/checking-interface-scales/interface-150/fix/4-click-brakes-middle.jpg)

After the second click on its lower left:

![After the second click on its lower left, at 150 %, with this fix](imgs/checking-interface-scales/interface-150/fix/5-click-brakes-lower-left-again.jpg)

After the click on the lower left of the lights button:

![After the click on the lower left of the lights button, at 150 %, with this fix](imgs/checking-interface-scales/interface-150/fix/6-click-lights-lower-left.jpg)

After the click on the lower left of the gear button:

![After the click on the lower left of the gear button, at 150 %, with this fix](imgs/checking-interface-scales/interface-150/fix/7-click-gear-lower-left.jpg)

</details>

## Altimeter at 80 %

<p class="thumbs"><a href="imgs/checking-interface-scales/altimeter-80/stock/0-flight.jpg"><img src="imgs/checking-interface-scales/altimeter-80/stock/0-flight.jpg" width="96"></a> <a href="imgs/checking-interface-scales/altimeter-80/stock/1-pointer-lower-left.jpg"><img src="imgs/checking-interface-scales/altimeter-80/stock/1-pointer-lower-left.jpg" width="96"></a> <a href="imgs/checking-interface-scales/altimeter-80/stock/2-pointer-middle.jpg"><img src="imgs/checking-interface-scales/altimeter-80/stock/2-pointer-middle.jpg" width="96"></a> <a href="imgs/checking-interface-scales/altimeter-80/stock/3-click-brakes-lower-left.jpg"><img src="imgs/checking-interface-scales/altimeter-80/stock/3-click-brakes-lower-left.jpg" width="96"></a> <a href="imgs/checking-interface-scales/altimeter-80/stock/4-click-brakes-middle.jpg"><img src="imgs/checking-interface-scales/altimeter-80/stock/4-click-brakes-middle.jpg" width="96"></a> <a href="imgs/checking-interface-scales/altimeter-80/stock/5-click-brakes-lower-left-again.jpg"><img src="imgs/checking-interface-scales/altimeter-80/stock/5-click-brakes-lower-left-again.jpg" width="96"></a> <a href="imgs/checking-interface-scales/altimeter-80/stock/6-click-lights-lower-left.jpg"><img src="imgs/checking-interface-scales/altimeter-80/stock/6-click-lights-lower-left.jpg" width="96"></a> <a href="imgs/checking-interface-scales/altimeter-80/stock/7-click-gear-lower-left.jpg"><img src="imgs/checking-interface-scales/altimeter-80/stock/7-click-gear-lower-left.jpg" width="96"></a></p>

<details>
<summary>The eight screenshots, with the altimeter at 80 %, on stock</summary>

At the start:

![At the start, with the altimeter at 80 %, on stock](imgs/checking-interface-scales/altimeter-80/stock/0-flight.jpg)

The pointer on the lower left of the brakes button:

![The pointer on the lower left of the brakes button, with the altimeter at 80 %, on stock](imgs/checking-interface-scales/altimeter-80/stock/1-pointer-lower-left.jpg)

The pointer on the middle of the brakes button:

![The pointer on the middle of the brakes button, with the altimeter at 80 %, on stock](imgs/checking-interface-scales/altimeter-80/stock/2-pointer-middle.jpg)

After the click on the lower left of the brakes button:

![After the click on the lower left of the brakes button, with the altimeter at 80 %, on stock](imgs/checking-interface-scales/altimeter-80/stock/3-click-brakes-lower-left.jpg)

After the click on its middle:

![After the click on its middle, with the altimeter at 80 %, on stock](imgs/checking-interface-scales/altimeter-80/stock/4-click-brakes-middle.jpg)

After the second click on its lower left:

![After the second click on its lower left, with the altimeter at 80 %, on stock](imgs/checking-interface-scales/altimeter-80/stock/5-click-brakes-lower-left-again.jpg)

After the click on the lower left of the lights button:

![After the click on the lower left of the lights button, with the altimeter at 80 %, on stock](imgs/checking-interface-scales/altimeter-80/stock/6-click-lights-lower-left.jpg)

After the click on the lower left of the gear button:

![After the click on the lower left of the gear button, with the altimeter at 80 %, on stock](imgs/checking-interface-scales/altimeter-80/stock/7-click-gear-lower-left.jpg)

</details>

<p class="thumbs"><a href="imgs/checking-interface-scales/altimeter-80/fix/0-flight.jpg"><img src="imgs/checking-interface-scales/altimeter-80/fix/0-flight.jpg" width="96"></a> <a href="imgs/checking-interface-scales/altimeter-80/fix/1-pointer-lower-left.jpg"><img src="imgs/checking-interface-scales/altimeter-80/fix/1-pointer-lower-left.jpg" width="96"></a> <a href="imgs/checking-interface-scales/altimeter-80/fix/2-pointer-middle.jpg"><img src="imgs/checking-interface-scales/altimeter-80/fix/2-pointer-middle.jpg" width="96"></a> <a href="imgs/checking-interface-scales/altimeter-80/fix/3-click-brakes-lower-left.jpg"><img src="imgs/checking-interface-scales/altimeter-80/fix/3-click-brakes-lower-left.jpg" width="96"></a> <a href="imgs/checking-interface-scales/altimeter-80/fix/4-click-brakes-middle.jpg"><img src="imgs/checking-interface-scales/altimeter-80/fix/4-click-brakes-middle.jpg" width="96"></a> <a href="imgs/checking-interface-scales/altimeter-80/fix/5-click-brakes-lower-left-again.jpg"><img src="imgs/checking-interface-scales/altimeter-80/fix/5-click-brakes-lower-left-again.jpg" width="96"></a> <a href="imgs/checking-interface-scales/altimeter-80/fix/6-click-lights-lower-left.jpg"><img src="imgs/checking-interface-scales/altimeter-80/fix/6-click-lights-lower-left.jpg" width="96"></a> <a href="imgs/checking-interface-scales/altimeter-80/fix/7-click-gear-lower-left.jpg"><img src="imgs/checking-interface-scales/altimeter-80/fix/7-click-gear-lower-left.jpg" width="96"></a></p>

<details>
<summary>The eight screenshots, with the altimeter at 80 %, with this fix</summary>

At the start:

![At the start, with the altimeter at 80 %, with this fix](imgs/checking-interface-scales/altimeter-80/fix/0-flight.jpg)

The pointer on the lower left of the brakes button:

![The pointer on the lower left of the brakes button, with the altimeter at 80 %, with this fix](imgs/checking-interface-scales/altimeter-80/fix/1-pointer-lower-left.jpg)

The pointer on the middle of the brakes button:

![The pointer on the middle of the brakes button, with the altimeter at 80 %, with this fix](imgs/checking-interface-scales/altimeter-80/fix/2-pointer-middle.jpg)

After the click on the lower left of the brakes button:

![After the click on the lower left of the brakes button, with the altimeter at 80 %, with this fix](imgs/checking-interface-scales/altimeter-80/fix/3-click-brakes-lower-left.jpg)

After the click on its middle:

![After the click on its middle, with the altimeter at 80 %, with this fix](imgs/checking-interface-scales/altimeter-80/fix/4-click-brakes-middle.jpg)

After the second click on its lower left:

![After the second click on its lower left, with the altimeter at 80 %, with this fix](imgs/checking-interface-scales/altimeter-80/fix/5-click-brakes-lower-left-again.jpg)

After the click on the lower left of the lights button:

![After the click on the lower left of the lights button, with the altimeter at 80 %, with this fix](imgs/checking-interface-scales/altimeter-80/fix/6-click-lights-lower-left.jpg)

After the click on the lower left of the gear button:

![After the click on the lower left of the gear button, with the altimeter at 80 %, with this fix](imgs/checking-interface-scales/altimeter-80/fix/7-click-gear-lower-left.jpg)

</details>
