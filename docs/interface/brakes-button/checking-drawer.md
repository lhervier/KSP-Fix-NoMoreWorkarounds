# Checking the altimeter's drawer

Part of [No More Workarounds](../../../README.md#interface), [Brakes Button Fix](README.md). The pointer at the top of
the screen, over the altimeter, opens a drawer under it with two buttons, *Recover* and *Space Center*; open, the drawer
reaches over the left of the brakes button. The covered part of the brakes button is clicked, then its middle, then the
drawer is opened again and *Space Center* clicked. Does the drawer still open, does what it covers keep the click, and
do its buttons respond? Played without this fix, then with it.

## The install

The same as for [the three buttons](checking-buttons.md#the-install).

## The protocol

The save of [the three buttons](checking-buttons.md#the-protocol), [brakes-button.sfs](../../../ksp-auto-tests/interface/brakes-button/brakes-button.sfs).

1. Move the pointer to the top row of pixels of the screen, over the altimeter, left of the three buttons, and
   wait: the drawer opens.
2. Move the pointer straight down onto the lower left of the brakes button, which the open drawer covers, and
   click.
3. Click the middle of the brakes button.
4. Move the pointer to the top of the screen over the altimeter again, then click the drawer's *Space Center*
   button (*Centre spatial* in French).

**Played by a script.** [run-buttons.py](../../../ksp-auto-tests/interface/brakes-button/automation/run-buttons.py), with `--protocol drawer`. It finds
the brakes button as for [the three buttons](checking-buttons.md#the-protocol); the point of step 1 is on the
top row, two buttons' widths left of the brakes button; *Space Center*, the middle of the rows of that column
where the button is on top, the drawer open.

A screenshot follows each step, the pointer resting in the middle of the screen, but for steps 1 and 2, where
it stays on the drawer and is drawn where it was. The images below are the top of the screen, from left of
the altimeter to right of the buttons, zoomed to 640 pixels wide, and the whole window for the space centre.

## On stock

Read off the screenshots below:

| Step | The drawer | Brakes |
|---|---|---|
| 1. Pointer at the top, over the altimeter | **open** | off |
| 2. Click on the lower left of the brakes button, under the open drawer | open | **off** |
| 3. Click on the middle of the brakes button | folded | on |
| 4. Pointer at the top again, click on *Space Center* | — | the space centre opens |

<p class="thumbs"><a href="imgs/checking-drawer/stock/0-flight.jpg"><img src="imgs/checking-drawer/stock/0-flight.jpg" width="96"></a> <a href="imgs/checking-drawer/stock/1-drawer-open.jpg"><img src="imgs/checking-drawer/stock/1-drawer-open.jpg" width="96"></a> <a href="imgs/checking-drawer/stock/2-click-covered-lower-left.jpg"><img src="imgs/checking-drawer/stock/2-click-covered-lower-left.jpg" width="96"></a> <a href="imgs/checking-drawer/stock/3-click-brakes-middle.jpg"><img src="imgs/checking-drawer/stock/3-click-brakes-middle.jpg" width="96"></a> <a href="imgs/checking-drawer/stock/4-space-center.jpg"><img src="imgs/checking-drawer/stock/4-space-center.jpg" width="96"></a></p>

<details>
<summary>The five screenshots, on stock</summary>

At the start:

![At the start, on stock](imgs/checking-drawer/stock/0-flight.jpg)

The pointer at the top of the screen, over the altimeter:

![The pointer at the top of the screen, over the altimeter, on stock](imgs/checking-drawer/stock/1-drawer-open.jpg)

After the click on the lower left of the brakes button, the drawer open:

![After the click on the lower left of the brakes button, the drawer open, on stock](imgs/checking-drawer/stock/2-click-covered-lower-left.jpg)

After the click on the middle of the brakes button:

![After the click on the middle of the brakes button, on stock](imgs/checking-drawer/stock/3-click-brakes-middle.jpg)

After the click on Space Center:

![After the click on Space Center, on stock](imgs/checking-drawer/stock/4-space-center.jpg)

</details>

## With this fix

Read off the screenshots below:

| Step | The drawer | Brakes |
|---|---|---|
| 1. Pointer at the top, over the altimeter | **open** | off |
| 2. Click on the lower left of the brakes button, under the open drawer | open | **off** |
| 3. Click on the middle of the brakes button | folded | on |
| 4. Pointer at the top again, click on *Space Center* | — | the space centre opens |

As on stock: the drawer opens, the part of the brakes button it covers stays the drawer's, and its button
responds. The fix's log has no line saying a click went through the frame while the drawer was open.

<p class="thumbs"><a href="imgs/checking-drawer/fix/0-flight.jpg"><img src="imgs/checking-drawer/fix/0-flight.jpg" width="96"></a> <a href="imgs/checking-drawer/fix/1-drawer-open.jpg"><img src="imgs/checking-drawer/fix/1-drawer-open.jpg" width="96"></a> <a href="imgs/checking-drawer/fix/2-click-covered-lower-left.jpg"><img src="imgs/checking-drawer/fix/2-click-covered-lower-left.jpg" width="96"></a> <a href="imgs/checking-drawer/fix/3-click-brakes-middle.jpg"><img src="imgs/checking-drawer/fix/3-click-brakes-middle.jpg" width="96"></a> <a href="imgs/checking-drawer/fix/4-space-center.jpg"><img src="imgs/checking-drawer/fix/4-space-center.jpg" width="96"></a></p>

<details>
<summary>The five screenshots, with this fix</summary>

At the start:

![At the start, with this fix](imgs/checking-drawer/fix/0-flight.jpg)

The pointer at the top of the screen, over the altimeter:

![The pointer at the top of the screen, over the altimeter, with this fix](imgs/checking-drawer/fix/1-drawer-open.jpg)

After the click on the lower left of the brakes button, the drawer open:

![After the click on the lower left of the brakes button, the drawer open, with this fix](imgs/checking-drawer/fix/2-click-covered-lower-left.jpg)

After the click on the middle of the brakes button:

![After the click on the middle of the brakes button, with this fix](imgs/checking-drawer/fix/3-click-brakes-middle.jpg)

After the click on Space Center:

![After the click on Space Center, with this fix](imgs/checking-drawer/fix/4-space-center.jpg)

</details>
