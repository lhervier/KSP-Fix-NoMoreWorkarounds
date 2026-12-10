# The protocol: the scatter, load after load

Part of [No More Workarounds](../../../../README.md#ground), [Scatter](../README.md#checked), for
[Checking the scatter: loading the same save](loading.md): how the scatter around a landed craft is read by
[KSP Diag - Scatter](https://github.com/lhervier/KSP-Diag-Scatter), load after load: the object of scatter nearest
to the craft, read at its root point, where the origin of its model is drawn. What that reading is, is in
[its page](https://github.com/lhervier/KSP-Diag-Scatter/blob/main/docs/what-it-measures.md#the-root-point-of-an-object). The protocol is the same on
stock and with this mod.

## The saves

Two saves of a sandbox game of KSP 1.12.5. Unzip one into the folder of a sandbox game and load it from
that game.

- [`scatter-loading-kerbin.sfs.zip`](../../../../ksp-auto-tests/ground/scatter/checking/loading/scatter-loading-kerbin.sfs.zip): a
  single Mk1 command pod landed on Kerbin, about 8 km north-west of the KSC (latitude 0.2696°, longitude
  −75.2783°), where the scatter is grass and trees.
- [`scatter-loading-mun.sfs.zip`](../../../../ksp-auto-tests/ground/scatter/checking/loading/scatter-loading-mun.sfs.zip): a single
  Mk1 command pod landed on the Mun (latitude −12.4124°, longitude 91.7314°), where the scatter is rocks.

To make your own: launch any craft, move it with `Alt+F12 → Cheats → Set Position` onto ground with
scatter around it — scatter only exists on the most detailed terrain — and save.

## The protocol

1. **Terrain scatter must be on**: *Settings → Graphics → Terrain Scatters*.
2. **Load the save, and open the window of Diag Scatter** (`Alt+F6` shows or hides it). It lists the objects of
   scatter nearest to the craft, the nearest first. The scatter is built over a few frames after the load: wait
   until the first line names the same object, at the same *Root*, for a couple of seconds.
3. **Press *Pin* on the first line, then *Record***: the line of that object goes into the table.
4. **Load the same save again, and play step 3 once more.** The same save puts the same object first: its name,
   its quad, its kind of scatter and its rank on that quad, is the same at every load. Twelve loads.

## Played by a script

See [Checking the scatter: loading the same save, played by a script](loading.md#played-by-a-script).

## Reading the table

Every line names the same object. *Root* is how far its root point is from the centre of the body; *Ground under
root*, the same for the ground right under it; *Above ground*, the difference. If *Root* and *Ground under root*
change from one load to the next by the same amount, the object comes back elsewhere, but with its ground; if
*Above ground* changes, the object comes back elsewhere against the ground under it.
