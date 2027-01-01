# Lost Undock Button

[← No More Workarounds: Docking](../../../README.md#docking)

> **Two vessels are docked by two pairs of ports. You undock the first pair, and nothing offers to undock the other.** The
> vessels are still held together, by two ports whose windows have no **Undock** button, and a save and a load do not bring
> it back.

<img src="imgs/undock-stock.gif" width="640" alt="On stock, in orbit: two fuel tanks side by side, docked by two pairs of docking ports; Undock is pressed in the window of a port of the first pair; the windows of the two ports of the other pair are then opened, and neither has an Undock button">

*KSP 1.12.5 with KSP Community Fixes 1.41.1, without this fix: [the protocol of the Checked page](checking/undocking.md#the-protocol),
played on the save
[`lost-undock-button-active-lighter.sfs.zip`](../../../ksp-auto-tests/docking/lost-undock-button/checking/undocking/lost-undock-button-active-lighter.sfs.zip).
The game is in French: « Désamarrer » is Undock, « Faire un nœud d'amarrage primaire » is Make Primary Docking Node. Circled in red: the
button, then what stands in its place.*

## Why it matters

Modules of a base or a station are often joined by several ports, to make them stiffer. To take them apart, the player
undocks one pair, then the other. When the button goes missing, the two vessels are one for good: the way out is to mend the save
outside the game, with [KML](https://github.com/my-th-os/KML) for instance.

Without this fix, undock the pair the vessels first docked by last: the other pairs have an **Undock** button of their own, on
one of their two ports, and it works.

## The culprit

The game joins two vessels by one pair of ports only. In that pair, one port is the *docker*, whose window has the
**Undock** button, and the other one the *dockee*. In every other pair, one port holds a joint of its own
(`Docked (same vessel)`), and the other one is a dockee as well.

When the first pair is undocked, the port that held the joint of the second pair docks the two vessels again through it. It
takes its role from `Vessel.GetDominantVessel` (the type of the two vessels, then their mass), and asks the other port to take
the opposite one:

```csharp
// ModuleDockingNode.SetupFSM (KSP 1.12): the port that held the joint becomes the dockee
DestroySameVesselJoint();
otherNode.DockToVessel(this);
otherNode.fsm.RunEvent(otherNode.on_capture_docker);
```

But the other port is a dockee already, and the state *Docked (dockee)* does not list that event:

```csharp
fsm.AddEvent(on_capture_docker, st_acquire);
fsm.AddEvent(on_capture_docker, st_docker_sameVessel);
fsm.AddEvent(on_capture_docker, st_ready);
```

`KerbalFSM.RunEvent` drops an event its state does not list. Both ports end as dockees: no button, and a save that says so.

If the game was saved and loaded while the vessels were docked, it goes wrong another way. The load puts that other port back to
*Ready*, a state that forgets its partner at every physics step. It does become the docker, but of no port: its window has
the button, pressing it throws an exception and undocks nothing, and the game throws another one at every frame.

Two modules of different masses lose their button every time. Between two modules of the same type and mass, the game picks
at random.

## The fix

Right after the game docks the two vessels again through the second pair, the fix gives the other port its partner back, and
the role the game is about to ask it for, through the game's own event. From there, everything is the game's own: the
button, the undocking, what is saved.

It acts at that moment only. Neither a first docking nor a load is changed, and **two ports that have already lost their button in a save
are left as they are**: [KML](https://github.com/my-th-os/KML) mends them.

The code is in [PairHandOver.cs](../../../Src/Docking/LostUndockButton/PairHandOver.cs).

## Checked

Measured on stock, and with this mod as installed, in an install with
[KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes), by a script.

- **The undocking of several pairs**: two modules docked by two pairs of ports in orbit, undocked pair by pair, the arriving
  one lighter, then heavier, with a save and a load before or after the first undocking. On stock, they never come apart. With
  this mod, they do every time.

  | Without this fix | With this mod |
  |---|---|
  | <img src="imgs/undock-stock.gif" width="400" alt="Without this fix: once the first pair is undocked, neither port of the other pair has an Undock button"> | <img src="imgs/undock-modded.gif" width="400" alt="With this mod: once the first pair is undocked, a port of the other pair has its Undock button; it is pressed, and the two tanks come apart"> |

  **→ Full chapter: [Checking Lost Undock Button: the undocking of several pairs](checking/undocking.md)**

The saves, the scripts and the readings of every session are in
[the runs of Lost Undock Button](../../../ksp-auto-tests/docking/lost-undock-button/README.md).

## Settings

Its `LostUndockButton` node in `GameData/KSPFixNoMoreWorkarounds/PluginData/settings.cfg`, read once, when KSP starts:

```
// Keeps the Undock button of two vessels docked by several pairs of ports, once the first pair is undocked. On stock, the
// pair left holds the vessels, but both its ports end as the one that is docked to: no window offers Undock any more, and
// a save and a load do not bring it back.
// At Info, one line each time a pair of ports takes over from another and the game would have lost or broken the button.
LostUndockButton
{
    enabled = true
    logLevel = Info
}
```
