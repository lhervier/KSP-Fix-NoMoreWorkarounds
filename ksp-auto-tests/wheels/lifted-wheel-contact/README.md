# The runs: Lifted Wheel Contact

Part of [No More Workarounds](../../../README.md#wheels),
[Lifted Wheel Contact](../../../docs/wheels/lifted-wheel-contact/README.md): the script, its output and the `KSP.log` of
every session ([filtered](../../common/ground/README.md)), on stock, with this mod and this fix turned off, and with
this mod as installed. The script is in [`automation/`](automation).

KSP 1.12.5 on Windows, played in French, `GameData` holding Harmony, ModuleManager, KSP Community Fixes 1.41.1,
KSP-Util-MCPServer, and this mod or not. Each configuration is a single session of KSP.

## A lone wheel resting on the Mun

The save of parts lying alone on the Mun, [`lone-parts-mun.sfs.zip`](checked/lone-wheel-mun/lone-parts-mun.sfs.zip), played
three times per configuration by [`run-lone-wheel-situation.py`](automation/run-lone-wheel-situation.py). Read in
[A lone wheel resting on the Mun](../../../docs/wheels/lifted-wheel-contact/checked/a-lone-wheel-resting-on-the-mun.md).

- on stock: [`stock.log.gz`](checked/lone-wheel-mun/stock.log.gz),
  [`stock-script.txt`](checked/lone-wheel-mun/stock-script.txt);
- with `enabled = false` in the `LiftedWheelContact` node:
  [`no-lifted-wheel-contact.log.gz`](checked/lone-wheel-mun/no-lifted-wheel-contact.log.gz),
  [`no-lifted-wheel-contact-script.txt`](checked/lone-wheel-mun/no-lifted-wheel-contact-script.txt);
- as installed: [`fix.log.gz`](checked/lone-wheel-mun/fix.log.gz),
  [`fix-script.txt`](checked/lone-wheel-mun/fix-script.txt).
