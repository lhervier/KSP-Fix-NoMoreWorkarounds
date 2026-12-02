# Checking the map view

Part of [No More Workarounds](../../../README.md#interface), [Map Filter Fix](README.md). In the map view of a flight,
the tab of the vessel filters is clicked on the top row of pixels of the screen, then the filters of the open row are
clicked. Does the tab open the row, and do the filters still respond? Played without this fix, then with it.

## The install

KSP 1.12.5 with KSP Community Fixes 1.41.1, in French, in a 1280 × 720 window, with Map Filter Fix
at `Debug` for *With this fix*. KSPCF's altimeter is at its stock place.
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer) is installed in both, to play the
protocol by script.

## The protocol

Any vessel in flight will do. The save is [map-filter-kerbin.sfs](../../../ksp-auto-tests/interface/map-filter/map-filter-kerbin.sfs): a small
capsule on the launch pad of a sandbox game, every vessel filter on. Copy the save into the folder of a
sandbox game, and load it. The row of filters is folded.

1. Enter the map view.
2. Click the top row of pixels of the screen, over the middle of the tab.
3. If the row is still folded, click the tab lower down, below the hidden filter buttons.
4. Click the second filter of the row, *Probes*.
5. Right-click the fifth, *Ships*: that shows ships alone.
6. Click the tab, under the open row, to fold it.

**Played by a script.** [run-filters.py](../../../ksp-auto-tests/interface/map-filter/automation/run-filters.py) plays it through
KSP-Util-MCPServer. Python 3 only, nothing to install: start KSP with KSP-Util-MCPServer, copy the save
into a sandbox game, then run
`python run-filters.py --folder <your sandbox game> --protocol map-view --out out`. It enters the map view
as the M key does, and clicks with the mouse tools of KSP-Util-MCPServer. It finds each point by moving the
pointer over the screen first and reading what lies under it: the middle of the tab on the top row (676
pixels from the left here); at step 3, the middle of the rows where the tab, and no hidden button, is on
top (6 pixels from the top here); the middle of each filter's button; the middle of the tab under the open
row. Between two steps, the pointer rests on empty space, away from the top of the screen, where it would
unfold the altimeter over the tab.

A screenshot follows each of steps 2 to 6. The images below are the top of the screen, between 448 and
928 pixels from the left and 64 pixels high, at 640 pixels wide. An unchecked filter has a black icon.

## On stock

Read off the screenshots below:

| Step | The row | Filters off |
|---|---|---|
| 2. Click on the top row | **folded** | — |
| 3. Click lower down | open | **Planes** |
| 4. Click on *Probes* | open | Probes, Planes |
| 5. Right-click on *Ships* | open | every one but Ships |
| 6. Click on the tab | folded | — |

The click on the top row leaves the row folded, and turns the planes filter off: its hidden button, not
the tab, took it. The filters of the open row respond to both buttons of the mouse.

<p class="thumbs"><a href="imgs/checking-map-view/stock/1-click-top-edge.jpg"><img src="imgs/checking-map-view/stock/1-click-top-edge.jpg" width="96"></a> <a href="imgs/checking-map-view/stock/2-row-open.jpg"><img src="imgs/checking-map-view/stock/2-row-open.jpg" width="96"></a> <a href="imgs/checking-map-view/stock/3-probes-clicked.jpg"><img src="imgs/checking-map-view/stock/3-probes-clicked.jpg" width="96"></a> <a href="imgs/checking-map-view/stock/4-ships-right-clicked.jpg"><img src="imgs/checking-map-view/stock/4-ships-right-clicked.jpg" width="96"></a> <a href="imgs/checking-map-view/stock/5-row-folded.jpg"><img src="imgs/checking-map-view/stock/5-row-folded.jpg" width="96"></a></p>

<details>
<summary>The five screenshots, on stock</summary>

After the click on the top row:

![After the click on the top row, on stock](imgs/checking-map-view/stock/1-click-top-edge.jpg)

After the click lower down:

![After the click lower down, on stock](imgs/checking-map-view/stock/2-row-open.jpg)

After the click on Probes:

![After the click on Probes, on stock](imgs/checking-map-view/stock/3-probes-clicked.jpg)

After the right-click on Ships:

![After the right-click on Ships, on stock](imgs/checking-map-view/stock/4-ships-right-clicked.jpg)

After the click on the tab:

![After the click on the tab, on stock](imgs/checking-map-view/stock/5-row-folded.jpg)

</details>

## With this fix

Read off the screenshots below:

| Step | The row | Filters off |
|---|---|---|
| 2. Click on the top row | **open** | **none** |
| 3. (the row is open: no click) | open | none |
| 4. Click on *Probes* | open | Probes |
| 5. Right-click on *Ships* | open | every one but Ships |
| 6. Click on the tab | folded | — |

The click on the top row opens the row, and no filter changes. The filters of the open row respond to
both buttons of the mouse, as on stock, and the tab folds the row. The fix's log follows the row, one line
each time it settles folded or starts to move:

```
[KSPFixMapFilter] [DEBUG] Vessel filter panel folded, its filter buttons ignore clicks
[KSPFixMapFilter] [DEBUG] Vessel filter panel moving or open, its filter buttons take clicks
```

<p class="thumbs"><a href="imgs/checking-map-view/fix/1-click-top-edge.jpg"><img src="imgs/checking-map-view/fix/1-click-top-edge.jpg" width="96"></a> <a href="imgs/checking-map-view/fix/2-row-open.jpg"><img src="imgs/checking-map-view/fix/2-row-open.jpg" width="96"></a> <a href="imgs/checking-map-view/fix/3-probes-clicked.jpg"><img src="imgs/checking-map-view/fix/3-probes-clicked.jpg" width="96"></a> <a href="imgs/checking-map-view/fix/4-ships-right-clicked.jpg"><img src="imgs/checking-map-view/fix/4-ships-right-clicked.jpg" width="96"></a> <a href="imgs/checking-map-view/fix/5-row-folded.jpg"><img src="imgs/checking-map-view/fix/5-row-folded.jpg" width="96"></a></p>

<details>
<summary>The five screenshots, with this fix</summary>

After the click on the top row:

![After the click on the top row, with this fix](imgs/checking-map-view/fix/1-click-top-edge.jpg)

At step 3, no click:

![At step 3, with this fix](imgs/checking-map-view/fix/2-row-open.jpg)

After the click on Probes:

![After the click on Probes, with this fix](imgs/checking-map-view/fix/3-probes-clicked.jpg)

After the right-click on Ships:

![After the right-click on Ships, with this fix](imgs/checking-map-view/fix/4-ships-right-clicked.jpg)

After the click on the tab:

![After the click on the tab, with this fix](imgs/checking-map-view/fix/5-row-folded.jpg)

</details>
