# TODO

What is left to do, and only that.

## The fixes of the ground (Terrain Precision Fix)

Everything already measured is in [the ground's README](docs/ground/README.md) and its pages, one folder per
fixed object (`docs/ground/terrain`, `statics`, `scatter`, `rocs`, `docs/construction/ground-anchor`,
`docs/stock-workarounds/lone-parts`) plus [docs/common](docs/common/README.md), each with its runs under
[ksp-auto-tests/](ksp-auto-tests/) (the performance runs in
[ksp-auto-tests/common/ground/perfs/](ksp-auto-tests/common/ground/perfs)) and in the repositories of the Diags; no
result is recorded here. **The tests still to play are not here either**: they are in the *Work in progress* of
each object's page (`docs/<group>/<object>/README.md`), one sub-chapter per mod (stock first); the cost is in
[Performance](docs/common/performance.md). A new test goes there (a page in
`docs/<group>/<object>/work-in-progress/<mod>/` and its summary in the object's README), not here. Once played, it
moves the same way into *Non-regression tests* (`docs/<group>/<object>/non-regression/<mod>/`) if nothing gets
worse, into *Limits and solutions* (`docs/<group>/<object>/limits/<mod>/`) otherwise. Its data go under
`ksp-auto-tests/<group>/<object>/` and its images under `docs/<group>/<object>/imgs/`, at the same path as its
page. What holds for every object at once goes into `common`.

In no particular order:

- **Does the error differ from one point of the ground to another?** That is what breaks a structure standing on
  several feet (one foot buried, another in the air): without it, the ground goes up or down as a block and the
  structure follows. It should, since each quad rounds its own position, but nothing measures it yet. Diag
  TerrainHeight on a few points several quads apart, six loads, without the fix, on Kerbin. If the measure confirms
  it, a sentence to add to KSP Community Fixes issue #440, where it says that large bases explode: one foot buried,
  another in the air.
- **Telling the origin shift from the unload apart.** In the approach protocol, the vessel is unloaded and the
  origin shifts in the same frame: no measure says yet which of the two moves the ground; the stock code points at
  the shift. ⚠️ Switching vessels (`]`) does **not** shift the origin (`FlightGlobals.setActiveVessel`), and a shift
  without an unload is impossible while the landed witness is loaded (it locks the origin). The test that can be
  played is the reverse: **an unload without a shift**. A save with the rover about 2.15 km from the witness (loaded
  at the start, under 2.25 km): driving away, the witness unloads at 2.5 km while the rover is only about 350 m from
  the origin, under the 500 m threshold; then back under 2.25 km (reload) and closer than 200 m (the witness, loaded,
  locks the origin). Diag LandedVessel and Diag TerrainHeight aim at the witness as in the approach protocol, Diag
  FloatingOrigin must show **Shifts** = 0 from start to end. If the witness's ground does not move, the unload alone
  plays no part: it is the shift. Besides, with the Terrain fix at `logLevel = Debug`, the shift of the approach
  protocol should show as a burst of `origin moved by … mm` lines.
- **Existing saves, what is left** (the case itself is the chapter [Existing saves](docs/common/existing-saves.md)).
  Decide where the warning goes about docked modules standing on landing legs, the configuration that suffers the
  most at the first load (the *Disclaimer* is shared word for word with the READMEs of the Diags); check, in the
  settings of KSP Community Fixes, that a patch can be turned off, before writing that a player can turn it off,
  load, lift a vessel and turn it back on; a migration tool for the `.sfs` only if a real cost shows.
- **Post on KSP Community Fixes issue #435** once sure of what Diag FloatingOrigin shows at loads, as the comment
  there announces.
- **Play every campaign by script, and rebuild the measures and logs from them.** Each published protocol (load per
  body, approach, vessel switch, runway, driving, RSS cases, cases of *Limits and solutions*, non-regression tests)
  gets a KSP-Util-MCPServer script, **next to** its manual procedure, which stays; it is played without the fix and
  with it, then the published series, logs and figures are replaced by those of the scripts. Mostly done: the
  scripts live under `ksp-auto-tests/<group>/<object>/automation/` (the Diags together in the same session). Left:
  go through the published protocols to find those without a script yet, or whose published figures do not come
  from a script yet.
- **Check that the scripts driving the game use introspection as little as possible** (`get_member`, `set_member`,
  `call_method` of KSP-Util-MCPServer). Known cases:
  `ksp-auto-tests/ground/statics/automation/run-rotation-threshold.py` turns on two `CheatOptions`
  (`IgnoreMaxTemperature`, `NoCrashDamage`) with `set_member`, which `set_cheats` does not cover (infinite
  electricity and fuel only); `ksp-auto-tests/ground/statics/automation/run-station-approach.py` reads the cost of the
  CommNet link with `get_member`.
