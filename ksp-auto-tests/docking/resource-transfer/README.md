# Measurement files

Part of [No More Workarounds](../../../README.md#docking),
[Resource Transfer Fix](../../../docs/docking/resource-transfer/README.md): what the protocols use and produce (their
saves, the script that plays them, and what each series wrote).

## The protocols

Described in [Checking the culprit: filling a tank](../../../docs/docking/resource-transfer/checking-the-culprit-filling.md),
[Checking the culprit: a tank of liquid fuel only](../../../docs/docking/resource-transfer/checking-the-culprit-fuel-only.md) and
[Checking several tanks](../../../docs/docking/resource-transfer/checking-several-tanks.md), on one rocket, and
[Checking other resources](../../../docs/docking/resource-transfer/checking-other-resources.md) and
[Checking transfers that obey crossfeed](../../../docs/docking/resource-transfer/checking-crossfeed.md), on another, and
[Checking vessels docked in flight](../../../docs/docking/resource-transfer/checking-docking.md), on two rovers, and
[Checking a tank's contents switched in flight](../../../docs/docking/resource-transfer/checking-in-flight-switch.md), on the first rocket
with B9PartSwitch. One script plays them all.

- [transfer-kerbin.sfs](transfer-kerbin.sfs): the save of every protocol but *several tanks to one*, and
  [transfer-kerbin-two-full.sfs](transfer-kerbin-two-full.sfs), the same with the fuselage full, for that
  one. Copy them into the folder of a sandbox game, and load the one the protocol names.
- [transfer-resources-kerbin.sfs](transfer-resources-kerbin.sfs): the save of *other resources*, with its
  own rocket, and [transfer-crossfeed-kerbin.sfs](transfer-crossfeed-kerbin.sfs), the same rocket in a game
  whose transfers obey crossfeed, for *crossfeed*.
- [transfer-docking-kerbin.sfs](transfer-docking-kerbin.sfs): the save of *docking*, two rovers docked on
  the runway.
- [in-flight-switch/ResourceTransferB9Test/](in-flight-switch/ResourceTransferB9Test/): the test patch
  for ModuleManager that *in-flight switch* needs, with B9PartSwitch, to copy into `GameData` as it is.
- [automation/run-transfers.py](automation/run-transfers.py): the script that plays them through
  [KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer). Python 3 only, nothing to install.
- `stock/` and `fix/`: for each series, on stock and with this fix, `runs.json` (what the script printed)
  and `KSP.log`, which also holds the reading of
  [KSP Diag - Resource Transfer](https://github.com/lhervier/KSP-Diag-ResourceTransfer), installed in both.
  The protocols of the first three pages were played in one session per series. The screenshots are in
  [../imgs/checking-the-culprit-filling/](../../../docs/docking/resource-transfer/imgs/checking-the-culprit-filling/),
  [../imgs/checking-the-culprit-fuel-only/](../../../docs/docking/resource-transfer/imgs/checking-the-culprit-fuel-only/) and
  [../imgs/checking-several-tanks/](../../../docs/docking/resource-transfer/imgs/checking-several-tanks/).
- `other-resources/stock/` and `other-resources/fix/`, `crossfeed/stock/` and `crossfeed/fix/`,
  `docking/stock/` and `docking/fix/`, `in-flight-switch/stock/` and `in-flight-switch/fix/`: the same for
  *other resources*, *crossfeed*, *docking* and *in-flight switch*, each played in sessions of its own;
  their screenshots are in [../imgs/checking-other-resources/](../../../docs/docking/resource-transfer/imgs/checking-other-resources/),
  [../imgs/checking-crossfeed/](../../../docs/docking/resource-transfer/imgs/checking-crossfeed/),
  [../imgs/checking-docking/](../../../docs/docking/resource-transfer/imgs/checking-docking/) and
  [../imgs/checking-in-flight-switch/](../../../docs/docking/resource-transfer/imgs/checking-in-flight-switch/).
