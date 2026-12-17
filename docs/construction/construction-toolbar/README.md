# Construction Toolbar Fix

[← No More Workarounds: Construction](../../../README.md#construction-eva-construction-and-the-ground-anchor)

> **In EVA construction mode, a click on the Place tool, the first of the tools at the top left of the screen,
> warps time to the next morning.** The pointer resting on the top of the tool slides down the warp-to-morning
> drawer of the time display, whose sunrise button lands under the pointer and takes the click.

> **With the next alarm shown above the time display, the time display covers the top of the construction
> mode.** The alarm clock button slides the time display down, over the first row of the list of parts and the
> top of the tools, which stay where they are.

<img src="imgs/toolbar.gif" width="640" alt="Bill on EVA next to a small capsule on the launch pad; the construction mode is opened, the pointer rests on the top of the Place tool, the drawer of the time display slides down under it with its tooltip, Warp to next morning, and the click warps time to the next sunrise">

*Stock KSP 1.12 with KSP Community Fixes, in French. Bill, on EVA, opens the construction mode; the pointer rests on
the top of the Place tool, a quarter of the way down, and clicks there.*

## Why it matters

In EVA construction mode, an engineer on EVA gets a list of parts at the left of the screen and four buttons at its
top right: the Place, Move and Rotate tools, and the exit. They sit right below the time display, at the top left of
the screen.

On stock, the pointer resting on the top of the Place tool slides down the drawer of the time display, and its
sunrise button, *Warp to next morning*, lands under the pointer. The drawer opens over nothing that shows: a player
aiming at the tool has no warning. The click meant for the Place tool warps time to the next sunrise, and the tool
selected before stays selected.

And with the next alarm shown, it gets worse. The alarm clock button, left of the time display, shows the next alarm
in a row above it and slides the time display down, while the construction mode stays where it is: the time display
covers the top of the tools and the first row of the list, the kerbal's own inventory. The pointer brought there
opens the drawer, which comes down further still.

To play it yourself, unzip
[construction-toolbar-tools-save-again.sfs.zip](../../../ksp-auto-tests/construction/construction-toolbar/checking/tools/construction-toolbar-tools-save-again.sfs.zip)
into the folder of a sandbox game and load it: Bill, an engineer, is on EVA next to a small capsule on the launch
pad. If the next alarm shows above the time display, click the alarm clock button left of it to hide it. Then open
the construction mode, rest the pointer on the top of the Place tool, a quarter of the way down, until the drawer
slides down, and click.

## The culprits

### The drawer's mask takes the pointer, the drawer closed

The time display in flight (`TimeFrame/TimeQuadrant`) carries a `UITimeWarpHoverController`, a
`UIHoverSlidePanel`: while the pointer is over any of its children (`OnPointerEnter`, `OnPointerExit`), it
slides down and shows the drawer of `UIWarpToNextMorning`, its sunrise button. That drawer is clipped by a
`Mask`, `WarpToSunriseMask` (the controller's `fixedMask`), that does not move with it.

- **The mask's image takes the pointer.** A `Mask` clips with the image of its object, and that `Image` is a
  raycast target. So, the drawer closed, the mask is an invisible rectangle below the time display that takes
  the pointer, and with it the hover of the time display. It reaches over the space below the time display,
  where nothing shows, and over the top half of the Place tool, its middle included: a click on the middle of
  the tool is lost too ([Checking the construction tools](checking/tools.md)).
- **The drawer then opens under the pointer.** Resting there, the pointer slides the drawer down; its sunrise
  button lands right under the pointer, over the top of the Place tool, and takes the next click. The tooltip
  of the Place tool does not show there.
- **Open, the mask is needed.** Between the time display slid down and the sunrise button, the mask is what
  keeps the pointer over the time display on its way to the button: without it, the drawer closes on the way.

### The time display slides down over the construction mode

`FlightUIModeController.NextAlarmToggle` moves the time display's `In` position (`timeFrame`, a
`UIPanelTransition`) from `withoutNextAlarm` to `withNextAlarm`, 32 units further down, to make room for the
next alarm. The construction mode's block (`EVA Construction Mode`, placed by the `constructionModeTransition`
of `EVAConstructionModeController`) is not told: the time display, drawn after it, covers its top.

## The fixes

Two patches, each with its own switch in [Settings](#settings), both on by default. Nothing is saved; removing
the fix gives the stock behaviour back at once.

- **`closedDrawerLetsPointerThrough`.** After `UIHoverSlidePanel.Start`, for the time display's controller
  only, the fix puts a component on the drawer's mask that implements `ICanvasRaycastFilter`. Before an image
  takes the pointer, Unity asks every such filter on the image and on its parents (`Graphic.Raycast`), so the
  one component answers for the mask, the drawer and its sunrise button. It turns the pointer down only while
  the drawer is closed, resting at its normal position (`MoveToState` ends a slide there exactly). Open, or
  sliding, the drawer takes the pointer as on stock.
- **`constructionModeBelowAlarm`.** After `EVAConstructionModeController.Start`, the fix puts a component on the
  construction mode's block that follows `FlightUIModeController.NextAlarmShowing`. With the next alarm shown,
  it moves both states of the block's transition, `In` and `Out`, down by as much as the time display moves,
  and shrinks the block by as much: the block stretches over the screen's height, its pivot at its top, so its
  top comes down and its bottom stays in place. With the next alarm hidden, it puts them back.

**Why not stop the mask taking the pointer altogether.** With `raycastTarget = false` on its image, the drawer
would no longer stay open on the way from the time display to the sunrise button.

**Why not move the tools alone.** With the next alarm shown, the time display also covers the first row of the
list of parts, the kerbal's own inventory.

## Checked

Measured on stock, then with this mod as installed, in an install with KSP Community Fixes, on the scene above: Bill,
an engineer, on EVA next to a small capsule on the launch pad, at night, in a 1280 × 720 window, interface at 100 %.

- **The construction tools**: the Move tool clicked, then the top of the Place tool, then the Rotate tool and the
  middle of the Place tool. On stock, both clicks on the Place tool are lost, the first one warping to the morning;
  with this mod, both select it, and time does not warp.

  **→ Full chapter: [Checking the construction tools](checking/tools.md)**

- **The warp-to-morning drawer**: out of construction mode, the pointer rests below the time display, then goes from
  the date to the sunrise button and clicks it. On stock, the drawer opens from below the time display; with this mod,
  only from the time display, and its button still warps to the morning.

  **→ Full chapter: [Checking the warp-to-morning drawer](checking/drawer.md)**

- **The construction mode with the next alarm**: the next alarm shown, the tools clicked and the first header of the
  list hovered, then the next alarm hidden and the tools clicked again. On stock, the time display covers them; with
  this mod, the whole construction mode moves down and back up with it.

  **→ Full chapter: [Checking the construction mode with the next alarm](checking/alarm.md)**

- **Other screen sizes and interface scales**: the three above played again with the interface at 80 % and 150 %,
  then the time display alone at 80 % and 150 %, and in a 1920 × 1080 window, the interface at 100 % and 150 %. On
  stock, the defects show in each, except with the time display alone at 80 %, whose drawer no longer reaches the
  tools; alone at 150 %, it takes the clicks on the Move and Rotate tools too. With this mod, every tool responds.

  **→ Full chapter: [Checking other screen sizes and interface scales](checking/interface-scales.md)**

The saves, the scripts and the `KSP.log` of every session are in
[the runs of Construction Toolbar](../../../ksp-auto-tests/construction/construction-toolbar/README.md).

## Non-regression tests

What works without this fix still works with it. Each test is played in KSP 1.12.5 with Harmony, ModuleManager, KSP
Community Fixes 1.41.1 and this mod, and compared with the game without it.

### Stock

**The tracking station: unchanged.** The tracking station has its own warp-to-morning button, always shown, without a
drawer, and this fix puts nothing there. Clicked with nothing selected, then with the kerbal selected: on both
installs, greyed until a vessel is selected, then warping to the morning.

**→ Full chapter: [Checking the tracking station](non-regression/stock/tracking-station.md)**

## Work in progress

What a player would see if this fix broke something, and how to try it by hand, with the fix and without:

- **Other mods that change the top left of the screen.** A mod that moves or rescales the time display, or the
  construction mode, could change what lies under the tools. With such a mod installed, play the three protocols
  by hand.

## Settings

Its `ConstructionToolbar` node in `GameData/KSPFixNoMoreWorkarounds/PluginData/settings.cfg`, read once, when
KSP starts:

```
// 2 patches, each with its own switch under enabled:
// closedDrawerLetsPointerThrough: Lets the pointer through the warp-to-morning drawer, below the time display,
// while the drawer is closed. On stock, the drawer's mask is an invisible rectangle there that always takes the
// pointer: resting the pointer on the top of the Place tool, in EVA construction mode, slides the drawer down, and
// its sunrise button lands under the pointer, so the click warps to the next morning. Open, the drawer works as on
// stock.
// constructionModeBelowAlarm: Moves the EVA construction mode's tools and list of parts down below the time display
// when the next alarm shows above it (the alarm clock button, left of the time display). On stock, the time display
// then covers the top of the tools and the first row of the list.
// At Debug, one line each time the fix finds the drawer of a time display or the construction mode's block, and one
// each time the block moves.
ConstructionToolbar
{
    enabled = true
    logLevel = Info
    closedDrawerLetsPointerThrough = true
    constructionModeBelowAlarm = true
}
```

- With `closedDrawerLetsPointerThrough = false`, the drawer's mask takes the pointer as on stock.
- With `constructionModeBelowAlarm = false`, the construction mode stays where it is when the next alarm shows.
- At `Debug`, the fix writes one line to `KSP.log` each time it finds the drawer of a time display or the
  construction mode's block, and one each time the block moves.
