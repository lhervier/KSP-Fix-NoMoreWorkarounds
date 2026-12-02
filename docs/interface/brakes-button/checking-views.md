# Checking the IVA and map views

Part of [No More Workarounds](../../../README.md#interface), [Brakes Button Fix](README.md). The IVA view and the map
view hide the altimeter and the three buttons, by sliding the top of the interface out of the screen. Each view is
entered and left, then the lower left of the brakes button is clicked. Does it still respond once back in the flight
view? Played without this fix, then with it.

## The install

The same as for [the three buttons](checking-buttons.md#the-install).

## The protocol

The save of [the three buttons](checking-buttons.md#the-protocol), [brakes-button.sfs](../../../ksp-auto-tests/interface/brakes-button/brakes-button.sfs).

1. Press C: the IVA view.
2. Press C again, then click the lower left of the brakes button.
3. Press M: the map view.
4. Press M again, then click the lower left of the brakes button.

**Played by a script.** [run-buttons.py](../../../ksp-auto-tests/interface/brakes-button/automation/run-buttons.py), with `--protocol views`. It
enters and leaves the views with the server's `iva_view` and `map_view` tools, as the C and M keys do, and
finds the lower left of the brakes button as for [the three buttons](checking-buttons.md#the-protocol).

A screenshot follows each step, the pointer resting in the middle of the screen. The images below are cropped
as for [the three buttons](checking-buttons.md#the-protocol), and the whole window for the two views. A button that is on shows a white icon; off, a black one.

## On stock

Read off the screenshots below:

| Step | The altimeter and the buttons | Brakes |
|---|---|---|
| 1. IVA view | hidden | off |
| 2. Flight view, click on the lower left of the brakes button | shown | **off** |
| 3. Map view | hidden | off |
| 4. Flight view, click on the lower left of the brakes button | shown | **off** |

<p class="thumbs"><a href="imgs/checking-views/stock/0-flight.jpg"><img src="imgs/checking-views/stock/0-flight.jpg" width="96"></a> <a href="imgs/checking-views/stock/1-iva-view.jpg"><img src="imgs/checking-views/stock/1-iva-view.jpg" width="96"></a> <a href="imgs/checking-views/stock/2-click-after-iva.jpg"><img src="imgs/checking-views/stock/2-click-after-iva.jpg" width="96"></a> <a href="imgs/checking-views/stock/3-map-view.jpg"><img src="imgs/checking-views/stock/3-map-view.jpg" width="96"></a> <a href="imgs/checking-views/stock/4-click-after-map-view.jpg"><img src="imgs/checking-views/stock/4-click-after-map-view.jpg" width="96"></a></p>

<details>
<summary>The five screenshots, on stock</summary>

At the start:

![At the start, on stock](imgs/checking-views/stock/0-flight.jpg)

In the IVA view:

![In the IVA view, on stock](imgs/checking-views/stock/1-iva-view.jpg)

Back in the flight view, after the click on the lower left of the brakes button:

![Back in the flight view, after the click on the lower left of the brakes button, on stock](imgs/checking-views/stock/2-click-after-iva.jpg)

In the map view:

![In the map view, on stock](imgs/checking-views/stock/3-map-view.jpg)

Back in the flight view, after the second click:

![Back in the flight view, after the second click, on stock](imgs/checking-views/stock/4-click-after-map-view.jpg)

</details>

## With this fix

Read off the screenshots below:

| Step | The altimeter and the buttons | Brakes |
|---|---|---|
| 1. IVA view | hidden | off |
| 2. Flight view, click on the lower left of the brakes button | shown | **on** |
| 3. Map view | hidden | on |
| 4. Flight view, click on the lower left of the brakes button | shown | **off** |

After each view, the lower left of the brakes button responds.

<p class="thumbs"><a href="imgs/checking-views/fix/0-flight.jpg"><img src="imgs/checking-views/fix/0-flight.jpg" width="96"></a> <a href="imgs/checking-views/fix/1-iva-view.jpg"><img src="imgs/checking-views/fix/1-iva-view.jpg" width="96"></a> <a href="imgs/checking-views/fix/2-click-after-iva.jpg"><img src="imgs/checking-views/fix/2-click-after-iva.jpg" width="96"></a> <a href="imgs/checking-views/fix/3-map-view.jpg"><img src="imgs/checking-views/fix/3-map-view.jpg" width="96"></a> <a href="imgs/checking-views/fix/4-click-after-map-view.jpg"><img src="imgs/checking-views/fix/4-click-after-map-view.jpg" width="96"></a></p>

<details>
<summary>The five screenshots, with this fix</summary>

At the start:

![At the start, with this fix](imgs/checking-views/fix/0-flight.jpg)

In the IVA view:

![In the IVA view, with this fix](imgs/checking-views/fix/1-iva-view.jpg)

Back in the flight view, after the click on the lower left of the brakes button:

![Back in the flight view, after the click on the lower left of the brakes button, with this fix](imgs/checking-views/fix/2-click-after-iva.jpg)

In the map view:

![In the map view, with this fix](imgs/checking-views/fix/3-map-view.jpg)

Back in the flight view, after the second click:

![Back in the flight view, after the second click, with this fix](imgs/checking-views/fix/4-click-after-map-view.jpg)

</details>
