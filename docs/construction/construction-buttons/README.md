# Construction Buttons Fix

[← No More Workarounds: Construction](../../../README.md#construction-eva-construction-and-the-ground-anchor)

> **In EVA construction mode, two buttons do not show the mode in use.** The snap button shows fine moves when the
> mode opens, and again after every pause, while parts move and turn by steps. The coordinate space button reads
> *Absolute*, in English whatever the language of the game, until its first click, even when the Rotate tool turns
> the part in local space.

## Why it matters

In EVA construction mode, an engineer moves and turns the parts of a vessel with the same tools as the editor's.
Two buttons choose how: the snap button, at the bottom left of the construction panel, switches between fine moves
(a circle) and moves by steps (a hexagon); the coordinate space button, under the tools at the top left, switches the
gizmo between the axes of the part (*Local*) and the axes of the world (*Absolute*). Both settle where a part ends
up, and the player reads them before dragging the gizmo.

<img src="imgs/why-it-matters/construction-mode.jpg" width="640" alt="The flight view in EVA construction mode: the construction panel at the left, the tools at its top right, Bill next to a Mk1 pod standing on three small nose cones">

### The snap button

The snap setting is shared with the editor. In the Vehicle Assembly Building, its button shows the hexagon: moves by
steps, the default.

<img src="imgs/why-it-matters/snap-vab.jpg" width="480" alt="Close-up of the bottom left of the Vehicle Assembly Building: the symmetry button and, right of it, the snap button showing a hexagon">

In EVA construction mode, the same setting shows the circle. A first click on the button switches to fine moves,
and the circle stays; a second click switches back to steps, and only then does the hexagon show. After a pause,
the circle is back, while parts still move by steps.

| | Snap button |
|---|---|
| Construction mode opened | <img src="imgs/why-it-matters/snap-open.jpg" width="320" alt="Close-up of the snap button: a circle"> |
| First click | <img src="imgs/why-it-matters/snap-click-1.jpg" width="320" alt="Close-up of the snap button: a circle"> |
| Second click | <img src="imgs/why-it-matters/snap-click-2.jpg" width="320" alt="Close-up of the snap button: a hexagon"> |
| Paused, then resumed | <img src="imgs/why-it-matters/snap-unpaused.jpg" width="320" alt="Close-up of the snap button: a circle"> |

### The coordinate space button

The button only shows with a part selected in the Move or Rotate tool. With the Move tool, it reads *Absolute*,
in English in a French game, and the arrows of the gizmo follow the world's axes:

<img src="imgs/why-it-matters/coord-move.jpg" width="640" alt="The Move tool on a nose cone under the pod: the button reads Absolute, the gizmo's arrows on the cone">

With the Rotate tool, it still reads *Absolute*, but the rings of the gizmo follow the nose cone, turned by 45°
about its own axis. A click on the button switches the gizmo to the world's axes: the rings turn, and the label
reads *Absolu*. A second click switches back: the rings turn back to where they were before the first click, the
label reads *Local*, and the game confirms *Rotation : Locale*.

<img src="imgs/why-it-matters/coord-rotate.jpg" width="640" alt="The Rotate tool on the same nose cone: the button reads Absolute, the rings of the gizmo tilted with the cone">

<img src="imgs/why-it-matters/coord-rotate-click-1.jpg" width="640" alt="After a click on the button: it reads Absolu, the rings of the gizmo turned">

<img src="imgs/why-it-matters/coord-rotate-click-2.jpg" width="640" alt="After a second click: it reads Local, the rings back as before the first click, the message Rotation : Locale over the gizmo">

*KSP 1.12.5 without this fix, with [KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes)
1.41.1, in French, in a 1280 × 720 window, interface at 100 %, west of the space centre, KSP started fresh. The
Vehicle Assembly Building opened from the space centre, then left, and the save below loaded. The construction mode
opened with the Place tool, then the snap button clicked twice, the game paused and resumed. Then the
Move tool picked and the nose cone turned by 45° clicked, the Rotate tool picked, and the coordinate space button
clicked twice. The close-ups of the snap button are cropped from the bottom left of the screen and zoomed three
times; the views of the coordinate space button are cropped from the top left of the screen, gizmo included.*

To play it yourself, unzip
[construction-buttons-snap-button.sfs.zip](../../../ksp-auto-tests/construction/construction-buttons/checking/snap-button/construction-buttons-snap-button.sfs.zip)
into the folder of a sandbox game and load it: Bill, an engineer, is on EVA five metres from a Mk1 pod standing on
three small nose cones, the one facing the camera turned by 45° about its own axis. Start KSP again before each try:
the coordinate space of the gizmos is kept from one part to the next, and from one flight to the next, until KSP
quits.

## The culprits

### The snap icon is never set from the setting

The editor sets the snap icon from the setting when it starts:

```csharp
// EditorLogic.Start (KSP 1.12)
angleSnapSprite.SetState(GameSettings.VAB_USE_ANGLE_SNAP ? 1 : 0);
```

`EVAConstructionModeEditor` only does it in `SnapButton`, after flipping the setting. Until then, the icon, a
`UIStateImage`, keeps the start state of its prefab, `None`: the circle. `GameSettings.VAB_USE_ANGLE_SNAP` is true by
default, so the icon shows fine moves while parts move by steps. The first click flips the setting to fine and sets
the circle again: no change on screen.

### A pause sets every state image to the time warp rate

```csharp
// UIStateImage.onGameUnPause (KSP 1.12)
SetState(TimeWarp.CurrentRateIndex);
```

Every `UIStateImage` listens to the end of a pause and takes the state of the index of the time warp rate, which
suits the time warp buttons it was written for. The snap icon is one too: out of time warp, index 0, the circle,
whatever the setting.

### The coordinate space label is never set before the first click

The editor writes the label of the button when it enters its offset and rotate states, from the gizmo's coordinate
space. `EVAConstructionModeEditor` only writes it in `ChangeCoordSpace`, the button's click: `#autoLOC_6001217`
(*Absolute*) for `Space.World`, `#autoLOC_6001218` (*Local*) for `Space.Self`. Until the first click, the label is
the prefab's text, *Absolute*, never translated.

The coordinate spaces of the gizmos are static fields: `GizmoOffset.coordSpace` starts at `Space.World`, and
`GizmoRotate.coordSpace` at `Space.Self`. So the prefab's *Absolute* is the Move tool's space, and the opposite of
the Rotate tool's.

## The fixes

Two fixes, each with its switch in [Settings](#settings), both on by default. Nothing is saved; turning the fix off
gives
the stock behaviour back at once.

- **`snapIcon`.** When the construction mode opens (`EVAConstructionModeEditor.OnConstructionMode`), and at the end
  of a pause (`UIStateImage.onGameUnPause`, for the snap icon only), the icon is set from the setting, with the same
  states as `SnapButton`. The other state images, the time warp buttons among them, are left as on stock.
- **`coordSpaceLabel`.** Each time the Rotate or Move gizmo is asked for (`EVAConstructionModeEditor.ToggleRotateGizmo`
  and `ToggleOffsetGizmo`), the label is written from that gizmo's coordinate space, with the same translated strings
  as `ChangeCoordSpace`.

A stock method or field that is missing leaves its fix out, with an error in `KSP.log`; the other fix is still
installed.

**Why not read the space from the gizmo the construction mode holds.** When the tool changes, the gizmo of the tool
left is detached in the same frame as the new one is attached, and a detached gizmo is only destroyed at the end of
the frame: until then, the construction mode still holds both. The static space of each kind of gizmo is the one its
next gizmo will use.

**Why not patch `ToggleCoordSpaceButton`, which shows the button.** On a change of tool, it is called before the
construction mode records the new tool: the tool it would read is the one being left.

## Checked

Measured on stock, then with this mod as installed, in an install with KSP Community Fixes, in French, on the scene
above: Bill, an engineer, on EVA next to the Mk1 pod standing on three small nose cones, KSP started fresh for each
page.

- **The snap button**: the construction mode opened with the Place tool, then the game paused and resumed; the button
  clicked, the game paused and resumed, twice. On stock, the icon shows fine moves when the mode opens, and again after
  each pause, while parts move by steps; only a click sets the icon of the setting. With this mod, the icon shows the
  setting at every step.

  **→ Full chapter: [Checking the snap button](checking/snap-button.md)**

- **The coordinate space button**: the turned nose cone selected with the Move tool, then the Rotate tool picked, the
  button clicked, the Move tool picked, the button clicked, the Rotate tool picked. On stock, the label reads
  *Absolute*, in English, with both tools, the Rotate tool's gizmo in local space, and after a change of tool it keeps
  the space of the tool left. With this mod, it reads, translated, the space of the gizmo of the tool in use at every
  step.

  **→ Full chapter: [Checking the coordinate space button](checking/coord-space-button.md)**

The saves, the scripts and the `KSP.log` of every session are in
[the runs of Construction Buttons](../../../ksp-auto-tests/construction/construction-buttons/README.md).

## Work in progress

What a player would see if this fix broke something, or what it should fix but was not checked yet, and how to try
it by hand, with the fix and without:

- **A part that can be neither moved nor turned.** The button still shows, with no gizmo; its label is left as it
  was, and a click does nothing, as on stock. Select such a part with the Move tool, then the Rotate tool.
- **The time warp buttons after a pause.** They should still show the time warp rate. Pause and resume during time
  warp, the construction mode open and closed.
- **The snap setting changed elsewhere in flight.** The `Editor_toggleAngleSnap` key goes through `SnapButton`, which
  sets the icon itself; a mod that changes `GameSettings.VAB_USE_ANGLE_SNAP` directly would leave the icon behind
  until the next opening of the construction mode or the next pause.

## Settings

Its `ConstructionButtons` node in `GameData/KSPFixNoMoreWorkarounds/PluginData/settings.cfg`, read once, when
KSP starts:

```
// 2 patches, each with its own switch under enabled:
// snapIcon: Makes the snap button of the EVA construction mode show the step actually in use. On stock, its icon
// shows "fine" when the mode opens, and again after each pause, while the parts move and turn by steps.
// coordSpaceLabel: Makes the coordinate space button of the EVA construction mode read, translated, the space the
// move or rotate gizmo actually uses. On stock, it reads "Absolute", in English in every language, until the first
// click, even when the rotate gizmo turns the part in Local space.
// At Debug, one line each time the fix sets a button.
ConstructionButtons
{
    enabled = true
    logLevel = Info
    snapIcon = true
    coordSpaceLabel = true
}
```

- With `snapIcon = false`, the snap icon shows the circle when the mode opens and after each pause, as on stock.
- With `coordSpaceLabel = false`, the coordinate space button reads *Absolute* until its first click, as on stock.
- At `Debug`, the fix writes one line each time it sets a button.
