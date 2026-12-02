# The ocean

Part of [No More Workarounds](../../../../../README.md#ground), [Terrain](../../README.md#work-in-progress): one
point of the work in progress, on stock.

**Status: planned.** Read in the logs of Earth in Real Solar System, this fix corrected terrain quads
only, never the ocean, which fits its check on `surfaceRelativeQuads`; the value of that flag on the
ocean sphere has not been read.

*To test:* a craft splashing down near a coast, with this fix at `logLevel = Debug`. The log should show
no quad of the ocean corrected, and the craft should float as in stock. If this fix touched the ocean, a
floating craft would bob or sink differently from one load to the next.
