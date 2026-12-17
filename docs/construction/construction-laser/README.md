# Construction Laser Fix

[← No More Workarounds: Construction](../../../README.md#construction-eva-construction-and-the-ground-anchor)

> **In a game that is not in English, an engineer never welds in EVA construction mode.** When it attaches a part
> to a vessel, the part is attached, but the engineer does not turn to it, does not lower its visor and does not
> weld it with its laser, and `KSP.log` reads `Kerbal is not an engineer!` at each attach.

<img src="imgs/laser.gif" width="100%" alt="Side by side, on stock: in a French game, Bill attaches a nose cone to the side of a Mk1 pod and stands still; in an English game, the same gesture, and Bill turns to the cone and welds it with his laser">

*On stock, KSP 1.12.5 with [KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes) 1.41.1,
west of the space centre: the construction mode open, the Place tool, a nose cone picked from the stand, then
attached to the side of the pod. Left, in French: Bill stands still, and `KSP.log` reads `Kerbal is not an
engineer!`. Right, in English: Bill welds the cone.*

## Why it matters

Welding is the reward of EVA construction: the engineer turns to the part it just attached, lowers its visor, and a
laser joins the part to the vessel in a shower of sparks. Every player who runs KSP in any of its languages but
English misses it, on every attach, and the only trace is an error in `KSP.log`.

To play it yourself, unzip
[construction-laser-weld.sfs.zip](../../../ksp-auto-tests/construction/construction-laser/checking/weld/construction-laser-weld.sfs.zip)
into the folder of a sandbox game and load it: Bill is on EVA five metres from a Mk1 pod standing on three small nose
cones.

## The culprit

`KerbalEVA.Weld`, called by `EVAConstructionModeEditor` right after a part is attached to another, only welds when
there is an engineer aboard, which it asks `VesselUtilities.VesselCrewWithTraitCount`:

```csharp
// KerbalEVA.Weld (KSP 1.12)
if (VesselUtilities.VesselCrewWithTraitCount("Engineer") <= 0)
{
    Debug.LogError("Kerbal is not an engineer!");
    return;
}
```

- **The count compares the trait's `TypeName` to `"Engineer"`.** `VesselCrewWithTraitCount` counts the crew whose
  `experienceTrait.TypeName == trait`.
- **`TypeName` is translated.** For a trait of the class `ExperienceTrait` itself, which every stock trait is,
  `TypeName` returns `Config.Title`, the title shown to the player: `"Ingénieur"` in a French game, while the
  internal name, `Config.Name`, is `"Engineer"` in every language, as is `ProtoCrewMember.trait`.
- **So the count is 0 in every language but English,** and `Weld` stops on its error. The part is already attached
  when `Weld` is called: only the welding is lost.

Three other stock methods compare `TypeName` the same way: `VesselUtilities.VesselCrewWithTrait`,
`VesselUtilities.CrewTraitMissionAvailability` (the crew requests of contracts) and `KerbalRoster.SetExperienceTrait`
(its early exit when the kerbal already has the trait asked for). `VesselCrewWithTraitCount` is also how
`EVAConstructionModeEditor` counts the engineers that help lift a heavy part when non-engineers may not, and how
contracts look for a trait aboard.

## The fix

One transpiler, with its switch in [Settings](#settings), on by default. Nothing is saved; turning the fix off gives the
stock behaviour back at once.

- **`ConstructionLaser`.** In the four stock methods above, each read of `ExperienceTrait.TypeName` is replaced
  with a call that returns the same value, except for a trait of the class `ExperienceTrait` itself: its internal
  name, `Config.Name`, instead of its translated title. The comparisons then work in every language. A trait of a
  subclass, which only mods define, keeps its class name, as on stock. In an English game, nothing changes: the
  title and the name are the same.

A method that is missing, or that does not read `TypeName` as often as expected, is left as on stock, with a warning
in `KSP.log`.

**Why not change `TypeName` itself.** The crew portrait in flight and the mission summary show it to the player,
and must stay translated.

**Why not patch `KerbalEVA.Weld` only.** It would weld again, but the engineers that help lift a part and the
contracts that ask for a trait would still miss them: the comparison is the defect, not the welding.

## Checked

Measured on stock, then with this mod as installed, in a French install with KSP Community Fixes, on the stand of the
save above: a nose cone picked in EVA construction mode with the Place tool, then attached to the side of the pod.

- **An engineer attaching a part, in French**: on stock, the cone is attached, but Bill stays idle and `KSP.log` reads
  `Kerbal is not an engineer!`. With this mod, Bill turns to the cone and welds it for 2.4 seconds; no error.

  **→ Full chapter: [Checking an engineer attaching a part, in French](checking/weld.md)**

## Work in progress

What a player would see if this fix broke something, or what it should fix but was not checked yet, and how to try
it by hand, with the fix and without:

- **Engineers who help lift a heavy part.** With `EVA_CONSTRUCTION_COMBINE_NONENGINEERS = False` in `settings.cfg`
  (it is `True` by default), only engineers near the part add to the mass the construction mode can move. In a
  translated game, on stock, none should count. Put two engineers next to a part too heavy for one, and read the
  count of assisting kerbals in the construction panel.
- **Contracts that ask for a trait aboard.** A contract that wants a scientist, a pilot or an engineer aboard should
  never complete in a translated game on stock, and complete with the fix.
- **Mods that add traits.** A trait defined by a mod as a subclass of `ExperienceTrait` keeps its class name, as on
  stock. A mod trait declared in a `.cfg` only, without a class of its own, is now compared by its name instead of
  its title: a mod that asks for it by name finds it, even when its title differs.
- **Mods that read `TypeName` themselves** are not changed: they still get the translated title.

## Settings

Its `ConstructionLaser` node in `GameData/KSPFixNoMoreWorkarounds/PluginData/settings.cfg`, read once, when
KSP starts:

```
// Makes the game recognise a kerbal's trait in every language. On stock, in a game that is not in English, an
// engineer is not recognised as one: the parts it attaches in EVA construction mode are not welded (no turn to the
// part, no visor, no laser), and KSP.log reads "Kerbal is not an engineer!" at each one.
// At Debug, one line per stock method patched, when KSP starts.
ConstructionLaser
{
    enabled = true
    logLevel = Info
}
```

- With `enabled = false`, traits are compared by their translated title, as on stock.
- At `Debug`, the fix writes one line per stock method it patched, when KSP starts.
