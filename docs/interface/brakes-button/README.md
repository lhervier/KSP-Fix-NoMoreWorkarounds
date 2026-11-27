# Brakes Button Fix

**⚠️ Not finished yet.** This is a new fix, not a finished mod. The code and the conclusions on this page can still change.

A fix for stock KSP 1.12, kept as small as possible: one Harmony patch, which puts one component on the
altimeter, in one source file. It is a mod of its own, built on top of
[KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes), the base most players run.
Here is what it fixes:

> **In flight, a click on the lower left of the brakes button, right of the altimeter at the top of the
> screen, does nothing.** The button shows there, but the altimeter's frame, drawn over it and transparent
> there, takes the click. The button only responds further right.

**How this was made.** The investigation and the code were written with Claude, Anthropic's AI
assistant. Everything here was reviewed and validated by a human — me. I am saying so up front, because
contributions made with an AI deserve a closer look than others, and because some people would rather
stop reading here. That look should be quick: the stock code involved is named on this page, every check
below is read on screenshots of the game, taken by a public script that plays its protocol, and the fix is
one source file you can read in a few minutes.

## Why it matters

Right of the altimeter, at the top of the screen, three buttons toggle the lights, the landing gear and the
brakes. The brakes button is the bottom one, the slanted plate marked (!). It is the one a player clicks
before leaving a rover or a plane on the ground.

<img src="imgs/why-it-matters/flight.jpg" width="640" alt="The flight view, the three buttons right of the altimeter ringed at the top of the screen">

On stock, the mouse on the lower left of the plate does not reach the button: the plate does not light up, and
its tooltip does not show. On the middle of the plate, both do.

<img src="imgs/why-it-matters/pointer-lower-left.jpg" width="640" alt="The mouse on the lower left of the brakes button: no highlight, no tooltip">

<img src="imgs/why-it-matters/pointer-middle.jpg" width="640" alt="The mouse on the middle of the brakes button: the plate lights up and the tooltip shows">

So a click on the lower left of the plate does nothing: the brakes stay off, their icon black. A click on its
middle puts them on, their icon white. Nothing on screen tells the player which part of the plate responds;
in a hurry, the click that should hold the craft still is lost.

<img src="imgs/why-it-matters/click-brakes-lower-left.jpg" width="640" alt="After a click on the lower left of the brakes button: the brakes are still off">

<img src="imgs/why-it-matters/click-brakes-middle.jpg" width="640" alt="After a click on the middle of the brakes button: the brakes are on">

*KSP 1.12.5 without this mod, with [KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes)
1.41.1, in French, in a 1280 × 720 window, interface at 100 %, a small capsule on the launch pad. Screenshots
do not show the mouse cursor: it is drawn where it was. The four close-ups are cropped from the top of the
screen around the buttons and zoomed. First, the mouse rests on the lower left of the brakes button, a quarter
of the way across its rectangle and three quarters of the way down, then on its middle, a couple of seconds
each. Then the lower left is clicked, then the middle, the mouse moved away after each click.*

## The culprit: the altimeter's frame is drawn over the buttons

The three buttons and the altimeter share a parent, `TopFrame/IVACollapseGroup`, and are drawn in the order
of its children: `ButtonActionGroupLights`, `ButtonActionGroupGears`, `ButtonActionGroupBrakes`,
`AbortGroupContainer`, then `SlideFrameParent`, the altimeter's frame, last. The user interface hands a click
to the topmost object under the pointer that takes clicks, so wherever the frame and a button overlap, the
frame gets the click first.

<img src="imgs/culprit/frame-over-buttons.jpg" width="640" alt="The altimeter with a red rectangle around its frame, whose right edge crosses the left of the brakes button">

*The same game as in [Why it matters](#why-it-matters), without this mod, the pointer resting in the middle of
the screen. The red rectangle, drawn on the screenshot, is where the frame lies under the pointer: the pointer
moved along a row 40 pixels from the top and down a column through the altimeter, with the mouse tools of
KSP-Util-MCPServer, which list the objects under it, as the [script of the checks](checking-buttons.md)
finds the buttons. It kept 20 pixels away from the top of the screen, where it would open the altimeter's
drawer; the rectangle is drawn up to it.*

- **The frame's rectangle reaches under the brakes button.** The frame (`SlideFrameParent`) holds the
  altimeter's background, its gauges, and a drawer with the *Recover* and *Space Center* buttons. It carries
  an image that draws nothing, over its whole rectangle: the target of the hover that opens the drawer
  (`AltimeterSliderButtons.LateUpdate` opens it while its `hoverArea` is hovered with the pointer near the top
  of the screen). Its background and its vertical speed gauge are drawn from images with transparent corners.
  All of them end at the same right edge, which passes under the slanted brakes plate.
- **A transparent pixel takes clicks.** A Unity `Image` takes clicks over its whole rectangle, transparent
  pixels included, unless its `alphaHitTestMinimumThreshold` is set; that test reads the image's texture, and
  the textures of the game's interface cannot be read from the CPU. So on the lower left of the brakes plate,
  where the plate shows through the frame's transparent corner, the click reaches the frame, whose hover area
  does nothing with it.
- **The lights and gear buttons lose nothing.** Their rectangles reach under the frame too, but there the
  frame's background shows: the plates themselves start right of it.
- **The cause is in the layout, not in the buttons' code**: `ActionGroupToggleButton` only passes the click on
  to `ActionGroups.SetGroup`.

## The fix: the frame lets clicks through where it does not show

One patch, with its own switch in [Settings](#settings), on by default. Nothing is saved; removing the mod
gives the stock behaviour back at once.

- **`BrakesButton`.** After `AltimeterSliderButtons.Start`, the mod puts a component on the
  frame that implements `ICanvasRaycastFilter`. Before an image takes a click, Unity asks every such filter on
  the image and on its parents (`Graphic.Raycast`), so the one component answers for the whole frame, its
  gauges and its drawer included. It turns a click down at one point only: where a brakes, lights or gear
  button lies beneath the frame, and nothing of the frame shows. The click then reaches the button. Everywhere
  else, the frame takes clicks as on stock: over the altimeter, over the parts of the plates the frame covers,
  over the whole drawer while it is open.
- **What "shows" means.** At that point, every image of the frame is transparent (its alpha, colour included,
  below one half) or does not reach it. The mod reads the alpha of each sprite the frame draws once, by drawing
  its texture into a render texture and reading it back, and maps the point to the sprite as
  `Image.IsRaycastLocationValid` does for its own test. Text, and images sliced or tiled, are taken as opaque
  over their whole rectangle, as stock takes their clicks.
- **The drawer.** Its hover is left alone where the frame shows. Over the part of a plate the frame lets
  through, the pointer leaves the frame, as it does over the rest of the plate on stock.
- **Only those three buttons.** The abort button, also drawn before the frame, is left alone: a click meant
  for the frame never goes to it.

**Why not draw the buttons after the frame.** Moving them to the end of their parent's children
(`SetAsLastSibling`) is shorter, but the open drawer reaches over the brakes plate: the plate would then be
drawn over the drawer, and take the clicks the drawer should keep. It would also change what the player sees.

**Why not give away the buttons' whole rectangles.** A filter that only tested the buttons' rectangles would hand
to them the clicks on the frame's background, left of the lights and gear plates, and on the open drawer.

## Checked: the three buttons

In flight, the brakes button is hovered and clicked on its lower left and on its middle, then the lights and
gear buttons on their lower left. On stock, the lower left of the brakes button neither lights up nor takes
clicks; with this mod, it does both, and the other buttons respond as on stock.

**→ Full chapter: [Checking the three buttons](checking-buttons.md)**

## Checked: the altimeter's drawer

The drawer is opened from the top of the screen, the part of the brakes button it covers is clicked, then its
middle, then *Space Center*. On stock as with this mod, the drawer opens, the covered part keeps the click, and
*Space Center* opens the space centre.

**→ Full chapter: [Checking the altimeter's drawer](checking-drawer.md)**

## Checked: the IVA and map views

The IVA view, then the map view, are entered and left, and the lower left of the brakes button clicked after
each. On stock, both clicks do nothing; with this mod, both toggle the brakes.

**→ Full chapter: [Checking the IVA and map views](checking-views.md)**

## Checked: a kerbal on EVA

On EVA, the lights button toggles the kerbal's lamp. The buttons protocol is played again with a kerbal on EVA
as the active vessel. On stock, the lower left of the brakes button does not respond; with this mod, it does,
and on both the lamp follows the lights button.

**→ Full chapter: [Checking a kerbal on EVA](checking-eva.md)**

## Checked: KSP Community Fixes with the altimeter moved

With KSPCF's altimeter moved right, the buttons and views protocols are played again. On stock, the lower left
of the brakes button still does not respond; with this mod, it does, before and after the views.

**→ Full chapter: [Checking KSP Community Fixes with the altimeter moved](checking-altimeter-moved.md)**

## Checked: other interface scales

The buttons protocol is played again with the interface at 150 %, then with the altimeter alone at 80 %. Each
time, the lower left of the brakes button does not respond on stock, and responds with this mod.

**→ Full chapter: [Checking other interface scales](checking-interface-scales.md)**

## Checked: Map Filter Fix

[Map Filter Fix](https://github.com/lhervier/KSP-Fix-MapFilter) also changes what takes clicks at the top of
the screen. With both mods, the buttons and drawer protocols, and Map Filter Fix's own map view protocol, give
the results each mod gives alone.

**→ Full chapter: [Checking Map Filter Fix](checking-map-filter-fix.md)**

## Work in progress

What a player would see if this mod broke something, and how to try it by hand, with the mod and without:

- **Other screen sizes.** Only a 1280 × 720 window was played. If the mod broke there, a click on the plates
  would do nothing, or a click on the altimeter would toggle a button. In full screen at 1920 × 1080, hover and
  click the lower left of the brakes button, then the altimeter's gauge just left of it, then open the drawer
  and click *Recover*.
- **A mission of Making History that forbids recovery.** The game then moves *Recover* out of the drawer. If
  the mod broke it, the drawer would not open, or *Space Center* would not respond. In such a mission, open the
  drawer and click *Space Center*.
- **Other mods that change the top of the screen.** A mod that moves, rescales or redraws the altimeter, or
  adds buttons next to it, could change what shows over the plates. With such a mod installed, hover and click
  the lower left of each plate, then the altimeter just left of the plates, then open the drawer and click its
  buttons.

## Installing

Part of [No More Workarounds](../../../README.md): installed with it, see [Installing](../../../README.md#installing).
On by default; its node of the settings turns it off ([Settings](#settings)).

## Settings

Its `BrakesButton` node in `GameData/KSPFixNoMoreWorkarounds/PluginData/settings.cfg`, read once, when
KSP starts:

```
// Lets the clicks through the altimeter's frame to the brakes, lights and gear buttons, right of the
// altimeter, wherever the frame does not show over them. The frame is drawn over those buttons, and its
// rectangle, transparent at its edges, reaches under the left of the brakes button: on stock, a click on
// the lower left of that button reaches the frame and does nothing.
// At Debug, one line when the fix finds the altimeter's frame and its buttons, one for each image of the frame
// whose shape it reads, and one every time the pointer starts or stops going through the frame to a button.
BrakesButton
{
    enabled = true
    logLevel = Info
}
```

- With `enabled = false`, the frame takes the clicks as on stock.
- At `Debug`, the fix writes one line to `KSP.log` when it finds the altimeter's frame and its buttons, one for
  each image of the frame whose shape it reads, and one every time the pointer starts or stops going through
  the frame to a button.
