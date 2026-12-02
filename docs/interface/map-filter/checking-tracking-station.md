# Checking the tracking station

Part of [No More Workarounds](../../../README.md#interface), [Map Filter Fix](README.md). The tracking station shows the
same vessel filters, in its top bar. Its filters are clicked with both buttons of the mouse. Do they still respond?
Played without this fix, then with it.

## The install

The same as for [the map view](checking-map-view.md#the-install).

## The protocol

The save of [the map view](checking-map-view.md#the-protocol), [map-filter-kerbin.sfs](../../../ksp-auto-tests/interface/map-filter/map-filter-kerbin.sfs):
a sandbox game with a few vessels, two rovers landed on Kerbin and a small capsule on the launch pad, every
vessel filter on. Copy it into the folder of a sandbox game, and load it.

1. Leave the flight for the space centre, and open the tracking station. On a first visit, it shows a
   welcome message: close it.
2. Click the second filter of the top bar, *Probes*.
3. Right-click the fifth, *Ships*: that shows ships alone.

**Played by a script.** [run-filters.py](../../../ksp-auto-tests/interface/map-filter/automation/run-filters.py), with
`--protocol tracking-station`. It goes to the space centre and to the tracking station as the game's
buttons do, closes a welcome message by its button if one shows, and waits five seconds for the name of
the body in view to fade from the screen. It finds each filter by moving the pointer along the top bar
first and reading what lies under it, and clicks the middle of its button with the mouse tools of
KSP-Util-MCPServer.

A screenshot follows each step. The images below are the top left of the screen, 960 by 260 pixels, at 640
pixels wide: the list of tracked objects, and the filters. An unchecked filter has a black icon.

## On stock

Read off the screenshots below:

| Step | Filters off | Tracked objects listed |
|---|---|---|
| 1. The tracking station | none | Slop-Rover, Slop-Rover Atterrisseur, Capsule |
| 2. Click on *Probes* | Probes | Slop-Rover, Slop-Rover Atterrisseur, Capsule |
| 3. Right-click on *Ships* | every one but Ships | Capsule |

The row of filters has no tab here and never folds.

<p class="thumbs"><a href="imgs/checking-tracking-station/stock/1-tracking-station.jpg"><img src="imgs/checking-tracking-station/stock/1-tracking-station.jpg" width="96"></a> <a href="imgs/checking-tracking-station/stock/2-probes-clicked.jpg"><img src="imgs/checking-tracking-station/stock/2-probes-clicked.jpg" width="96"></a> <a href="imgs/checking-tracking-station/stock/3-ships-right-clicked.jpg"><img src="imgs/checking-tracking-station/stock/3-ships-right-clicked.jpg" width="96"></a></p>

<details>
<summary>The three screenshots, on stock</summary>

The tracking station:

![The tracking station, on stock](imgs/checking-tracking-station/stock/1-tracking-station.jpg)

After the click on Probes:

![After the click on Probes, on stock](imgs/checking-tracking-station/stock/2-probes-clicked.jpg)

After the right-click on Ships:

![After the right-click on Ships, on stock](imgs/checking-tracking-station/stock/3-ships-right-clicked.jpg)

</details>

## With this fix

Read off the screenshots below, the same as on stock:

| Step | Filters off | Tracked objects listed |
|---|---|---|
| 1. The tracking station | none | Slop-Rover, Slop-Rover Atterrisseur, Capsule |
| 2. Click on *Probes* | Probes | Slop-Rover, Slop-Rover Atterrisseur, Capsule |
| 3. Right-click on *Ships* | every one but Ships | Capsule |

The fix leaves these filters alone, since they do not fold. Its log says so when the tracking station
opens:

```
[KSPFixMapFilter] [DEBUG] These vessel filters do not fold, nothing to fix
```

<p class="thumbs"><a href="imgs/checking-tracking-station/fix/1-tracking-station.jpg"><img src="imgs/checking-tracking-station/fix/1-tracking-station.jpg" width="96"></a> <a href="imgs/checking-tracking-station/fix/2-probes-clicked.jpg"><img src="imgs/checking-tracking-station/fix/2-probes-clicked.jpg" width="96"></a> <a href="imgs/checking-tracking-station/fix/3-ships-right-clicked.jpg"><img src="imgs/checking-tracking-station/fix/3-ships-right-clicked.jpg" width="96"></a></p>

<details>
<summary>The three screenshots, with this fix</summary>

The tracking station:

![The tracking station, with this fix](imgs/checking-tracking-station/fix/1-tracking-station.jpg)

After the click on Probes:

![After the click on Probes, with this fix](imgs/checking-tracking-station/fix/2-probes-clicked.jpg)

After the right-click on Ships:

![After the right-click on Ships, with this fix](imgs/checking-tracking-station/fix/3-ships-right-clicked.jpg)

</details>
