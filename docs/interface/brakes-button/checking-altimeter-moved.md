# Checking KSP Community Fixes with the altimeter moved

Part of [No More Workarounds](../../../README.md#interface), [Brakes Button Fix](README.md). KSP Community Fixes'
`AltimeterHorizontalPosition` moves the altimeter, the three buttons with it, and hides and shows them around the map
view. The protocols of [the three buttons](checking-buttons.md) and of [the IVA and map views](checking-views.md) are
played with the altimeter moved. Do the buttons respond wherever they show? Played without this fix, then with it.

## The install

The same as for [the three buttons](checking-buttons.md#the-install), but with the altimeter moved:
`altimeterPosition = 0.3` in `GameData\KSPCommunityFixes\PluginData\AltimeterHorizontalPosition.cfg`, set by
hand before KSP starts. The altimeter then sits right of the middle of the screen:

<img src="imgs/checking-altimeter-moved/altimeter-moved.jpg" width="640" alt="The flight view, the altimeter right of the middle of the screen">

## The protocol

The protocols of [the three buttons](checking-buttons.md#the-protocol) and of
[the IVA and map views](checking-views.md#the-protocol), with their save,
[brakes-button.sfs](../../../ksp-auto-tests/interface/brakes-button/brakes-button.sfs). Played by
[run-buttons.py](../../../ksp-auto-tests/interface/brakes-button/automation/run-buttons.py), with `--protocol buttons`, then `--protocol views`: it finds
the buttons wherever they are, here 855 pixels from the left and 76 from the top for the lower left of the
brakes button. The images are cropped as on those pages. A button that is on shows a white icon; off, a black one.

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

| Step | The altimeter and the buttons | Brakes |
|---|---|---|
| 1. IVA view | hidden | off |
| 2. Flight view, click on the lower left of the brakes button | shown | **off** |
| 3. Map view | hidden | off |
| 4. Flight view, click on the lower left of the brakes button | shown | **off** |

As with the altimeter at its place, the lower left of the brakes button does not respond.

<p class="thumbs"><a href="imgs/checking-altimeter-moved/buttons/stock/0-flight.jpg"><img src="imgs/checking-altimeter-moved/buttons/stock/0-flight.jpg" width="96"></a> <a href="imgs/checking-altimeter-moved/buttons/stock/1-pointer-lower-left.jpg"><img src="imgs/checking-altimeter-moved/buttons/stock/1-pointer-lower-left.jpg" width="96"></a> <a href="imgs/checking-altimeter-moved/buttons/stock/2-pointer-middle.jpg"><img src="imgs/checking-altimeter-moved/buttons/stock/2-pointer-middle.jpg" width="96"></a> <a href="imgs/checking-altimeter-moved/buttons/stock/3-click-brakes-lower-left.jpg"><img src="imgs/checking-altimeter-moved/buttons/stock/3-click-brakes-lower-left.jpg" width="96"></a> <a href="imgs/checking-altimeter-moved/buttons/stock/4-click-brakes-middle.jpg"><img src="imgs/checking-altimeter-moved/buttons/stock/4-click-brakes-middle.jpg" width="96"></a> <a href="imgs/checking-altimeter-moved/buttons/stock/5-click-brakes-lower-left-again.jpg"><img src="imgs/checking-altimeter-moved/buttons/stock/5-click-brakes-lower-left-again.jpg" width="96"></a> <a href="imgs/checking-altimeter-moved/buttons/stock/6-click-lights-lower-left.jpg"><img src="imgs/checking-altimeter-moved/buttons/stock/6-click-lights-lower-left.jpg" width="96"></a> <a href="imgs/checking-altimeter-moved/buttons/stock/7-click-gear-lower-left.jpg"><img src="imgs/checking-altimeter-moved/buttons/stock/7-click-gear-lower-left.jpg" width="96"></a></p>

<details>
<summary>The eight screenshots, the three buttons on stock</summary>

At the start:

![At the start, the three buttons on stock](imgs/checking-altimeter-moved/buttons/stock/0-flight.jpg)

The pointer on the lower left of the brakes button:

![The pointer on the lower left of the brakes button, the three buttons on stock](imgs/checking-altimeter-moved/buttons/stock/1-pointer-lower-left.jpg)

The pointer on the middle of the brakes button:

![The pointer on the middle of the brakes button, the three buttons on stock](imgs/checking-altimeter-moved/buttons/stock/2-pointer-middle.jpg)

After the click on the lower left of the brakes button:

![After the click on the lower left of the brakes button, the three buttons on stock](imgs/checking-altimeter-moved/buttons/stock/3-click-brakes-lower-left.jpg)

After the click on its middle:

![After the click on its middle, the three buttons on stock](imgs/checking-altimeter-moved/buttons/stock/4-click-brakes-middle.jpg)

After the second click on its lower left:

![After the second click on its lower left, the three buttons on stock](imgs/checking-altimeter-moved/buttons/stock/5-click-brakes-lower-left-again.jpg)

After the click on the lower left of the lights button:

![After the click on the lower left of the lights button, the three buttons on stock](imgs/checking-altimeter-moved/buttons/stock/6-click-lights-lower-left.jpg)

After the click on the lower left of the gear button:

![After the click on the lower left of the gear button, the three buttons on stock](imgs/checking-altimeter-moved/buttons/stock/7-click-gear-lower-left.jpg)

</details>

<p class="thumbs"><a href="imgs/checking-altimeter-moved/views/stock/0-flight.jpg"><img src="imgs/checking-altimeter-moved/views/stock/0-flight.jpg" width="96"></a> <a href="imgs/checking-altimeter-moved/views/stock/1-iva-view.jpg"><img src="imgs/checking-altimeter-moved/views/stock/1-iva-view.jpg" width="96"></a> <a href="imgs/checking-altimeter-moved/views/stock/2-click-after-iva.jpg"><img src="imgs/checking-altimeter-moved/views/stock/2-click-after-iva.jpg" width="96"></a> <a href="imgs/checking-altimeter-moved/views/stock/3-map-view.jpg"><img src="imgs/checking-altimeter-moved/views/stock/3-map-view.jpg" width="96"></a> <a href="imgs/checking-altimeter-moved/views/stock/4-click-after-map-view.jpg"><img src="imgs/checking-altimeter-moved/views/stock/4-click-after-map-view.jpg" width="96"></a></p>

<details>
<summary>The five screenshots, the views on stock</summary>

At the start:

![At the start, the views on stock](imgs/checking-altimeter-moved/views/stock/0-flight.jpg)

In the IVA view:

![In the IVA view, the views on stock](imgs/checking-altimeter-moved/views/stock/1-iva-view.jpg)

Back in the flight view, after the click on the lower left of the brakes button:

![Back in the flight view, after the click on the lower left of the brakes button, the views on stock](imgs/checking-altimeter-moved/views/stock/2-click-after-iva.jpg)

In the map view:

![In the map view, the views on stock](imgs/checking-altimeter-moved/views/stock/3-map-view.jpg)

Back in the flight view, after the second click:

![Back in the flight view, after the second click, the views on stock](imgs/checking-altimeter-moved/views/stock/4-click-after-map-view.jpg)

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

| Step | The altimeter and the buttons | Brakes |
|---|---|---|
| 1. IVA view | hidden | off |
| 2. Flight view, click on the lower left of the brakes button | shown | **on** |
| 3. Map view | hidden | on |
| 4. Flight view, click on the lower left of the brakes button | shown | **off** |

The lower left of the brakes button responds, before and after the views.

<p class="thumbs"><a href="imgs/checking-altimeter-moved/buttons/fix/0-flight.jpg"><img src="imgs/checking-altimeter-moved/buttons/fix/0-flight.jpg" width="96"></a> <a href="imgs/checking-altimeter-moved/buttons/fix/1-pointer-lower-left.jpg"><img src="imgs/checking-altimeter-moved/buttons/fix/1-pointer-lower-left.jpg" width="96"></a> <a href="imgs/checking-altimeter-moved/buttons/fix/2-pointer-middle.jpg"><img src="imgs/checking-altimeter-moved/buttons/fix/2-pointer-middle.jpg" width="96"></a> <a href="imgs/checking-altimeter-moved/buttons/fix/3-click-brakes-lower-left.jpg"><img src="imgs/checking-altimeter-moved/buttons/fix/3-click-brakes-lower-left.jpg" width="96"></a> <a href="imgs/checking-altimeter-moved/buttons/fix/4-click-brakes-middle.jpg"><img src="imgs/checking-altimeter-moved/buttons/fix/4-click-brakes-middle.jpg" width="96"></a> <a href="imgs/checking-altimeter-moved/buttons/fix/5-click-brakes-lower-left-again.jpg"><img src="imgs/checking-altimeter-moved/buttons/fix/5-click-brakes-lower-left-again.jpg" width="96"></a> <a href="imgs/checking-altimeter-moved/buttons/fix/6-click-lights-lower-left.jpg"><img src="imgs/checking-altimeter-moved/buttons/fix/6-click-lights-lower-left.jpg" width="96"></a> <a href="imgs/checking-altimeter-moved/buttons/fix/7-click-gear-lower-left.jpg"><img src="imgs/checking-altimeter-moved/buttons/fix/7-click-gear-lower-left.jpg" width="96"></a></p>

<details>
<summary>The eight screenshots, the three buttons with this fix</summary>

At the start:

![At the start, the three buttons with this fix](imgs/checking-altimeter-moved/buttons/fix/0-flight.jpg)

The pointer on the lower left of the brakes button:

![The pointer on the lower left of the brakes button, the three buttons with this fix](imgs/checking-altimeter-moved/buttons/fix/1-pointer-lower-left.jpg)

The pointer on the middle of the brakes button:

![The pointer on the middle of the brakes button, the three buttons with this fix](imgs/checking-altimeter-moved/buttons/fix/2-pointer-middle.jpg)

After the click on the lower left of the brakes button:

![After the click on the lower left of the brakes button, the three buttons with this fix](imgs/checking-altimeter-moved/buttons/fix/3-click-brakes-lower-left.jpg)

After the click on its middle:

![After the click on its middle, the three buttons with this fix](imgs/checking-altimeter-moved/buttons/fix/4-click-brakes-middle.jpg)

After the second click on its lower left:

![After the second click on its lower left, the three buttons with this fix](imgs/checking-altimeter-moved/buttons/fix/5-click-brakes-lower-left-again.jpg)

After the click on the lower left of the lights button:

![After the click on the lower left of the lights button, the three buttons with this fix](imgs/checking-altimeter-moved/buttons/fix/6-click-lights-lower-left.jpg)

After the click on the lower left of the gear button:

![After the click on the lower left of the gear button, the three buttons with this fix](imgs/checking-altimeter-moved/buttons/fix/7-click-gear-lower-left.jpg)

</details>

<p class="thumbs"><a href="imgs/checking-altimeter-moved/views/fix/0-flight.jpg"><img src="imgs/checking-altimeter-moved/views/fix/0-flight.jpg" width="96"></a> <a href="imgs/checking-altimeter-moved/views/fix/1-iva-view.jpg"><img src="imgs/checking-altimeter-moved/views/fix/1-iva-view.jpg" width="96"></a> <a href="imgs/checking-altimeter-moved/views/fix/2-click-after-iva.jpg"><img src="imgs/checking-altimeter-moved/views/fix/2-click-after-iva.jpg" width="96"></a> <a href="imgs/checking-altimeter-moved/views/fix/3-map-view.jpg"><img src="imgs/checking-altimeter-moved/views/fix/3-map-view.jpg" width="96"></a> <a href="imgs/checking-altimeter-moved/views/fix/4-click-after-map-view.jpg"><img src="imgs/checking-altimeter-moved/views/fix/4-click-after-map-view.jpg" width="96"></a></p>

<details>
<summary>The five screenshots, the views with this fix</summary>

At the start:

![At the start, the views with this fix](imgs/checking-altimeter-moved/views/fix/0-flight.jpg)

In the IVA view:

![In the IVA view, the views with this fix](imgs/checking-altimeter-moved/views/fix/1-iva-view.jpg)

Back in the flight view, after the click on the lower left of the brakes button:

![Back in the flight view, after the click on the lower left of the brakes button, the views with this fix](imgs/checking-altimeter-moved/views/fix/2-click-after-iva.jpg)

In the map view:

![In the map view, the views with this fix](imgs/checking-altimeter-moved/views/fix/3-map-view.jpg)

Back in the flight view, after the second click:

![Back in the flight view, after the second click, the views with this fix](imgs/checking-altimeter-moved/views/fix/4-click-after-map-view.jpg)

</details>
