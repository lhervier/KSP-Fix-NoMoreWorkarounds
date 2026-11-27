# Checking Map Filter Fix

Part of [Brakes Button Fix](README.md).
[Map Filter Fix](https://github.com/lhervier/KSP-Fix-MapFilter) fixes the tab of the map view's vessel
filters, at the top of the screen, which the altimeter's open drawer reaches over in the map view. Both mods
change what takes clicks at the top of the screen. The protocols of [the three buttons](checking-buttons.md)
and of [the altimeter's drawer](checking-drawer.md), then Map Filter Fix's own map view protocol, are played
with both mods. Does each give the result it gives with its own mod alone?

## The install

The same as for [the three buttons](checking-buttons.md#the-install), with Brakes Button Fix 0.1.0 and Map
Filter Fix 0.1.0, both at `Debug`.

## The protocols

- [The three buttons](checking-buttons.md#the-protocol) and [the altimeter's drawer](checking-drawer.md#the-protocol),
  with their save, [brakes-button.sfs](../../../ksp-auto-tests/interface/brakes-button/brakes-button.sfs), played by
  [run-buttons.py](../../../ksp-auto-tests/interface/brakes-button/automation/run-buttons.py), with `--protocol buttons`, then `--protocol drawer`.
- Map Filter Fix's [map view protocol](https://github.com/lhervier/KSP-Fix-MapFilter/blob/main/docs/checking-map-view.md#the-protocol),
  with its own save, played by its own script, `run-filters.py --protocol map-view`. Its images are the top of
  the screen around the tab; an unchecked filter has a black icon.

## The three buttons

Read off the screenshots below. A button that is on shows a white icon; off, a black one.

| Step | Brakes | Lights | Gear |
|---|---|---|---|
| 1. Pointer on the lower left of the brakes button | off, **lights up, its tooltip shows** | off | off |
| 2. Pointer on its middle | off, lights up, its tooltip shows | off | off |
| 3. Click on its lower left | **on** | off | off |
| 4. Click on its middle | off | off | off |
| 5. Click on its lower left again | **on** | off | off |
| 6. Click on the lower left of the lights button | on | on | off |
| 7. Click on the lower left of the gear button | on | on | on |

As with Brakes Button Fix alone.

<p class="thumbs"><a href="imgs/checking-map-filter-fix/buttons/0-flight.jpg"><img src="imgs/checking-map-filter-fix/buttons/0-flight.jpg" width="96"></a> <a href="imgs/checking-map-filter-fix/buttons/1-pointer-lower-left.jpg"><img src="imgs/checking-map-filter-fix/buttons/1-pointer-lower-left.jpg" width="96"></a> <a href="imgs/checking-map-filter-fix/buttons/2-pointer-middle.jpg"><img src="imgs/checking-map-filter-fix/buttons/2-pointer-middle.jpg" width="96"></a> <a href="imgs/checking-map-filter-fix/buttons/3-click-brakes-lower-left.jpg"><img src="imgs/checking-map-filter-fix/buttons/3-click-brakes-lower-left.jpg" width="96"></a> <a href="imgs/checking-map-filter-fix/buttons/4-click-brakes-middle.jpg"><img src="imgs/checking-map-filter-fix/buttons/4-click-brakes-middle.jpg" width="96"></a> <a href="imgs/checking-map-filter-fix/buttons/5-click-brakes-lower-left-again.jpg"><img src="imgs/checking-map-filter-fix/buttons/5-click-brakes-lower-left-again.jpg" width="96"></a> <a href="imgs/checking-map-filter-fix/buttons/6-click-lights-lower-left.jpg"><img src="imgs/checking-map-filter-fix/buttons/6-click-lights-lower-left.jpg" width="96"></a> <a href="imgs/checking-map-filter-fix/buttons/7-click-gear-lower-left.jpg"><img src="imgs/checking-map-filter-fix/buttons/7-click-gear-lower-left.jpg" width="96"></a></p>

<details>
<summary>The eight screenshots, with both mods</summary>

At the start:

![At the start, with both mods](imgs/checking-map-filter-fix/buttons/0-flight.jpg)

The pointer on the lower left of the brakes button:

![The pointer on the lower left of the brakes button, with both mods](imgs/checking-map-filter-fix/buttons/1-pointer-lower-left.jpg)

The pointer on the middle of the brakes button:

![The pointer on the middle of the brakes button, with both mods](imgs/checking-map-filter-fix/buttons/2-pointer-middle.jpg)

After the click on the lower left of the brakes button:

![After the click on the lower left of the brakes button, with both mods](imgs/checking-map-filter-fix/buttons/3-click-brakes-lower-left.jpg)

After the click on its middle:

![After the click on its middle, with both mods](imgs/checking-map-filter-fix/buttons/4-click-brakes-middle.jpg)

After the second click on its lower left:

![After the second click on its lower left, with both mods](imgs/checking-map-filter-fix/buttons/5-click-brakes-lower-left-again.jpg)

After the click on the lower left of the lights button:

![After the click on the lower left of the lights button, with both mods](imgs/checking-map-filter-fix/buttons/6-click-lights-lower-left.jpg)

After the click on the lower left of the gear button:

![After the click on the lower left of the gear button, with both mods](imgs/checking-map-filter-fix/buttons/7-click-gear-lower-left.jpg)

</details>

## The altimeter's drawer

Read off the screenshots below:

| Step | The drawer | Brakes |
|---|---|---|
| 1. Pointer at the top, over the altimeter | **open** | off |
| 2. Click on the lower left of the brakes button, under the open drawer | open | **off** |
| 3. Click on the middle of the brakes button | folded | on |
| 4. Pointer at the top again, click on *Space Center* | — | the space centre opens |

As with Brakes Button Fix alone, and as on stock.

<p class="thumbs"><a href="imgs/checking-map-filter-fix/drawer/0-flight.jpg"><img src="imgs/checking-map-filter-fix/drawer/0-flight.jpg" width="96"></a> <a href="imgs/checking-map-filter-fix/drawer/1-drawer-open.jpg"><img src="imgs/checking-map-filter-fix/drawer/1-drawer-open.jpg" width="96"></a> <a href="imgs/checking-map-filter-fix/drawer/2-click-covered-lower-left.jpg"><img src="imgs/checking-map-filter-fix/drawer/2-click-covered-lower-left.jpg" width="96"></a> <a href="imgs/checking-map-filter-fix/drawer/3-click-brakes-middle.jpg"><img src="imgs/checking-map-filter-fix/drawer/3-click-brakes-middle.jpg" width="96"></a> <a href="imgs/checking-map-filter-fix/drawer/4-space-center.jpg"><img src="imgs/checking-map-filter-fix/drawer/4-space-center.jpg" width="96"></a></p>

<details>
<summary>The five screenshots, with both mods</summary>

At the start:

![At the start, with both mods](imgs/checking-map-filter-fix/drawer/0-flight.jpg)

The pointer at the top of the screen, over the altimeter:

![The pointer at the top of the screen, over the altimeter, with both mods](imgs/checking-map-filter-fix/drawer/1-drawer-open.jpg)

After the click on the lower left of the brakes button, the drawer open:

![After the click on the lower left of the brakes button, the drawer open, with both mods](imgs/checking-map-filter-fix/drawer/2-click-covered-lower-left.jpg)

After the click on the middle of the brakes button:

![After the click on the middle of the brakes button, with both mods](imgs/checking-map-filter-fix/drawer/3-click-brakes-middle.jpg)

After the click on Space Center:

![After the click on Space Center, with both mods](imgs/checking-map-filter-fix/drawer/4-space-center.jpg)

</details>

## Map Filter Fix's map view

Read off the screenshots below:

| Step | The row | Filters off |
|---|---|---|
| 2. Click on the top row | **open** | **none** |
| 3. (the row is open: no click) | open | none |
| 4. Click on *Probes* | open | Probes |
| 5. Right-click on *Ships* | open | every one but Ships |
| 6. Click on the tab | folded | — |

As with Map Filter Fix alone: the click on the top row opens the row, and no filter changes.

<p class="thumbs"><a href="imgs/checking-map-filter-fix/map-view/0-flight.jpg"><img src="imgs/checking-map-filter-fix/map-view/0-flight.jpg" width="96"></a> <a href="imgs/checking-map-filter-fix/map-view/1-click-top-edge.jpg"><img src="imgs/checking-map-filter-fix/map-view/1-click-top-edge.jpg" width="96"></a> <a href="imgs/checking-map-filter-fix/map-view/2-row-open.jpg"><img src="imgs/checking-map-filter-fix/map-view/2-row-open.jpg" width="96"></a> <a href="imgs/checking-map-filter-fix/map-view/3-probes-clicked.jpg"><img src="imgs/checking-map-filter-fix/map-view/3-probes-clicked.jpg" width="96"></a> <a href="imgs/checking-map-filter-fix/map-view/4-ships-right-clicked.jpg"><img src="imgs/checking-map-filter-fix/map-view/4-ships-right-clicked.jpg" width="96"></a> <a href="imgs/checking-map-filter-fix/map-view/5-row-folded.jpg"><img src="imgs/checking-map-filter-fix/map-view/5-row-folded.jpg" width="96"></a></p>

<details>
<summary>The six screenshots, with both mods</summary>

At the start:

![At the start, with both mods](imgs/checking-map-filter-fix/map-view/0-flight.jpg)

After the click on the top row:

![After the click on the top row, with both mods](imgs/checking-map-filter-fix/map-view/1-click-top-edge.jpg)

At step 3, no click:

![At step 3, no click, with both mods](imgs/checking-map-filter-fix/map-view/2-row-open.jpg)

After the click on Probes:

![After the click on Probes, with both mods](imgs/checking-map-filter-fix/map-view/3-probes-clicked.jpg)

After the right-click on Ships:

![After the right-click on Ships, with both mods](imgs/checking-map-filter-fix/map-view/4-ships-right-clicked.jpg)

After the click on the tab:

![After the click on the tab, with both mods](imgs/checking-map-filter-fix/map-view/5-row-folded.jpg)

</details>
