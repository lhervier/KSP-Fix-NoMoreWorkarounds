# The runs: what the wheel fixes share

Part of [No More Workarounds](../../../README.md#wheels), [Wheels](../../../docs/wheels/README.md): the saves that the
pages of two wheel fixes load, and the helpers their scripts share. The scripts of a fix read their own folder and
this one, never another fix's.

## The saves

Each made without this mod, in its folder. A fix whose pages load one made again with this mod makes it in its own
`_setup`, under a name of its own, and keeps the one of its published runs in its own folder.

- [`landing-leg/`](landing-leg): [`wheels-landing-leg.sfs.zip`](landing-leg/wheels-landing-leg.sfs.zip), Bill Kerman
  on EVA by a lander on LT-1 legs, on Kerbin. Made again for
  [A landing leg placed alone](../../../docs/wheels/damper-bounce/non-regression/stock/landing-leg.md) (Damper
  Bounce), [A leg put back in EVA construction](../../../docs/wheels/fixed-tuning/features/eva-leg.md) and
  [Legs off the ground](../../../docs/wheels/fixed-tuning/features/off-ground.md) (Fixed Tuning).
- [`light-rover-eve/`](light-rover-eve): [`wheels-light-rover-eve.sfs.zip`](light-rover-eve/wheels-light-rover-eve.sfs.zip),
  a rover of a quarter of a ton on four RoveMax S2 wheels at rest on Eve. Made again for
  [A light rover on Eve](../../../docs/wheels/damper-bounce/checking/light-rover.md) (Damper Bounce) and by the
  Features pages of Fixed Tuning that start from the light rover.
- [`tank-graze/`](tank-graze): [`wheels-tank-graze.sfs.zip`](tank-graze/wheels-tank-graze.sfs.zip), an FL-T400 tank
  standing on the runway, docked by a pair of Clamp-O-Tron Jr. ports to a probe of about 400 kg with an F-12 rotation
  servo and an LT-2 landing leg on it (it needs Breaking Ground), loaded as made: the game docks the two again as the
  save loads, and a save made again would hold one vessel where this one holds two. Loaded by
  [A landing leg swung against a fuel tank](../../../docs/wheels/damper-bounce/checking/tank-graze.md) (Damper
  Bounce) and [Who carries whom](../../../docs/wheels/fixed-tuning/features/links.md) (Fixed Tuning).

The `_setup` of each fix puts into its own game the saves of this folder its pages start from.

## The helpers

[`wheels.py`](wheels.py): the names of these saves and what is known of their vessels (names, parts, legs and wheels
by persistent id); vectors and numbers; the Undock of a docked port; and what `construction.py` asks of a group whose
save is made again with this mod (the modules Fixed Tuning writes into a save taken out, the setting of every
suspension compared). Each fix's module imports it from its `automation/` folder.
