# Checking other screen sizes and interface scales

Part of [No More Workarounds](../../../../README.md#construction-eva-construction-and-the-ground-anchor),
[Construction Toolbar Fix](../README.md#checked): the three protocols of the fix played again in other window
sizes and interface scales: the interface at 80 % and 150 %, then the time display alone at 80 % and 150 %, in
a 1280 × 720 window; and a 1920 × 1080 window, the interface at 100 % and 150 %. On stock and with this mod as
installed.

Two readings, both from the game, by KSP-Util-MCPServer: at each step, the interface object that lies under the
pointer, the topmost one where the pointer rests, the tool selected after each click and what the game's time did;
and the lines of `KSP.log`.

This mod is built on top of [KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes), the base most
players run, so this campaign is run in an install that has it: KSP 1.12.5 with the Breaking Ground expansion, Harmony,
ModuleManager, KSP Community Fixes 1.41.1, and [KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer),
which plays the protocol. Two installs: *on stock*, without this mod; *with this mod*, as installed. Each page in its
window size and interface scales, the next alarm hidden when the save is loaded.

## The protocol

The scene of the page of the fix: a small capsule on the launch pad of a sandbox game, at night; Bill Kerman, its
engineer, on EVA next to it, the active vessel (only an engineer opens the construction mode).

The steps of [the construction tools](tools.md), [the drawer](drawer.md) and [the next alarm](alarm.md), in this
order.

The save made without this mod,
[`construction-toolbar-tools.sfs.zip`](../../../../ksp-auto-tests/construction/construction-toolbar/checking/tools/construction-toolbar-tools.sfs.zip),
is the starting point: loaded once with this mod, the game saved again once every craft has come to rest, and what this
mod wrote into the save taken out,
[`construction-toolbar-tools-save-again.sfs.zip`](../../../../ksp-auto-tests/construction/construction-toolbar/checking/tools/construction-toolbar-tools-save-again.sfs.zip)
is the save both installs load, in every page. Unzip it into the folder of a sandbox game and load it from that game.

## The pages

Each page plays the three protocols in one session: [the construction tools](tools.md), [the warp-to-morning
drawer](drawer.md) and [the construction mode with the next alarm](alarm.md), as written there, the save
loaded again before each. `setup.py` sets the window size and the scales in KSP's `settings.cfg` before KSP
starts, and the scripts pass the window size to KSP when they start it.

| Page | Lines of `settings.cfg` |
|---|---|
| `interface-80` | `UI_SCALE = 0.8` |
| `interface-150` | `UI_SCALE = 1.5` |
| `time-80` | `UI_SCALE_TIME = 0.8` |
| `time-150` | `UI_SCALE_TIME = 1.5` |
| `window-1080` | `SCREEN_RESOLUTION_WIDTH = 1920`, `SCREEN_RESOLUTION_HEIGHT = 1080` |
| `window-1080-interface-150` | `SCREEN_RESOLUTION_WIDTH = 1920`, `SCREEN_RESOLUTION_HEIGHT = 1080`, `UI_SCALE = 1.5` |

What stock shows, and this mod:

| Page | Window | Interface | Time display | On stock | With this mod |
|---|---|---|---|---|---|
| `interface-80` | 1280 × 720 | 80 % | 100 % | as at 100 %: the drawer under the top of the Place tool, the click there warping to the morning, the middle of the Place tool lost; with the next alarm, the time display over the tools and the header | every claim holds |
| `interface-150` | 1280 × 720 | 150 % | 100 % | as at 100 % | every claim holds |
| `time-80` | 1280 × 720 | 100 % | 80 % | the drawer no longer reaches the tools, and every tool takes its click; but it still opens from below the time display, and with the next alarm shown, the time display still covers the header of the list | every claim holds |
| `time-150` | 1280 × 720 | 100 % | 150 % | the time display itself covers the top of the Place tool, and its drawer's mask the middle of all three tools: no click selects a tool, and none warps; with the next alarm, the time display covers the tools and the header, and once hidden again, its MET button still covers the middle of the Move tool | every claim holds |
| `window-1080` | 1920 × 1080 | 100 % | 100 % | as at 1280 × 720 | every claim holds |
| `window-1080-interface-150` | 1920 × 1080 | 150 % | 100 % | as at 1280 × 720 | every claim holds |

## interface-80: 1280 × 720, interface at 80 %, time display at 100 %

<details>
<summary>On stock</summary>

The construction tools:

| step | point | under the pointer | topmost | tool after | time |
|---|---|---|---|---|---|
| middle of the Move tool | 238, 52 | ToolMove |  | move | normal |
| pointer on the top of the Place tool | 211, 46 | WarpToSunriseButton | WarpToSunriseButton |  |  |
| top of the Place tool | 211, 46 | WarpToSunriseButton |  | move | warps, +1.8 h |
| middle of the Rotate tool | 265, 52 | ToolRotate |  | rotate | normal |
| middle of the Place tool | 211, 52 | WarpToSunriseMask |  | rotate | normal |

The warp-to-morning drawer:

| step | point | under the pointer | topmost | tool after | time |
|---|---|---|---|---|---|
| pointer below the time display | 203, 40 | WarpToSunriseButton | WarpToSunriseButton |  |  |
| pointer on the date | 90, 16 | Warp3 | Warp3 |  |  |
| pointer on the sunrise button, from the date | 203, 40 | WarpToSunriseButton | WarpToSunriseButton |  |  |
| middle of the sunrise button | 203, 40 | WarpToSunriseButton |  |  | warps, +1.8 h |

The construction mode with the next alarm:

| step | point | under the pointer | topmost | tool after | time |
|---|---|---|---|---|---|
| alarm clock button | 15, 12 | alarmButton |  | place | normal |
| middle of the Move tool, the next alarm showing | 238, 52 | ToolMove |  | move | normal |
| top of the Place tool, the next alarm showing | 211, 46 | ControlIcon |  | move | normal |
| pointer on the first header of the list, the next alarm showing | 92, 38 | Warp3 | Warp3 |  |  |
| alarm clock button, again | 15, 37 | alarmButton |  | move | normal |
| middle of the Move tool, the next alarm hidden again | 238, 52 | ToolMove |  | move | normal |
| top of the Place tool, the next alarm hidden again | 211, 46 | WarpToSunriseMask |  | move | normal |

</details>

<details>
<summary>With this mod</summary>

The construction tools:

| step | point | under the pointer | topmost | tool after | time |
|---|---|---|---|---|---|
| middle of the Move tool | 238, 52 | ToolMove |  | move | normal |
| pointer on the top of the Place tool | 211, 46 | ToolPlace | Checkmark |  |  |
| top of the Place tool | 211, 46 | ToolPlace |  | place | normal |
| middle of the Rotate tool | 265, 52 | ToolRotate |  | rotate | normal |
| middle of the Place tool | 211, 52 | ToolPlace |  | place | normal |

The warp-to-morning drawer:

| step | point | under the pointer | topmost | tool after | time |
|---|---|---|---|---|---|
| pointer below the time display | 203, 40 | nothing | nothing |  |  |
| pointer on the date | 90, 16 | Warp3 | Warp3 |  |  |
| pointer on the sunrise button, from the date | 203, 40 | WarpToSunriseButton | WarpToSunriseButton |  |  |
| middle of the sunrise button | 203, 40 | WarpToSunriseButton |  |  | warps, +1.8 h |

The construction mode with the next alarm:

| step | point | under the pointer | topmost | tool after | time |
|---|---|---|---|---|---|
| alarm clock button | 15, 12 | alarmButton |  | place | normal |
| middle of the Move tool, the next alarm showing | 238, 78 | ToolMove |  | move | normal |
| top of the Place tool, the next alarm showing | 211, 72 | ToolPlace |  | place | normal |
| pointer on the first header of the list, the next alarm showing | 92, 64 | Header Image | Header Image |  |  |
| alarm clock button, again | 15, 37 | alarmButton |  | place | normal |
| middle of the Move tool, the next alarm hidden again | 238, 52 | ToolMove |  | move | normal |
| top of the Place tool, the next alarm hidden again | 211, 46 | ToolPlace |  | place | normal |

</details>

## interface-150: 1280 × 720, interface at 150 %, time display at 100 %

<details>
<summary>On stock</summary>

The construction tools:

| step | point | under the pointer | topmost | tool after | time |
|---|---|---|---|---|---|
| middle of the Move tool | 446, 98 | ToolMove |  | move | normal |
| pointer on the top of the Place tool | 395, 86 | WarpToSunriseButton | WarpToSunriseButton |  |  |
| top of the Place tool | 395, 86 | WarpToSunriseButton |  | move | warps, +1.8 h |
| middle of the Rotate tool | 496, 98 | ToolRotate |  | rotate | normal |
| middle of the Place tool | 395, 98 | WarpToSunriseMask |  | rotate | normal |

The warp-to-morning drawer:

| step | point | under the pointer | topmost | tool after | time |
|---|---|---|---|---|---|
| pointer below the time display | 381, 76 | WarpToSunriseButton | WarpToSunriseButton |  |  |
| pointer on the date | 169, 29 | Warp3 | Warp3 |  |  |
| pointer on the sunrise button, from the date | 381, 76 | WarpToSunriseButton | WarpToSunriseButton |  |  |
| middle of the sunrise button | 381, 76 | WarpToSunriseButton |  |  | warps, +1.7 h |

The construction mode with the next alarm:

| step | point | under the pointer | topmost | tool after | time |
|---|---|---|---|---|---|
| alarm clock button | 29, 24 | alarmButton |  | place | normal |
| middle of the Move tool, the next alarm showing | 446, 98 | ToolMove |  | move | normal |
| top of the Place tool, the next alarm showing | 395, 86 | ControlIcon |  | move | normal |
| pointer on the first header of the list, the next alarm showing | 173, 73 | Warp4 | Warp4 |  |  |
| alarm clock button, again | 29, 71 | alarmButton |  | move | normal |
| middle of the Move tool, the next alarm hidden again | 446, 98 | ToolMove |  | move | normal |
| top of the Place tool, the next alarm hidden again | 395, 86 | WarpToSunriseMask |  | move | normal |

</details>

<details>
<summary>With this mod</summary>

The construction tools:

| step | point | under the pointer | topmost | tool after | time |
|---|---|---|---|---|---|
| middle of the Move tool | 446, 98 | ToolMove |  | move | normal |
| pointer on the top of the Place tool | 395, 86 | ToolPlace | Checkmark |  |  |
| top of the Place tool | 395, 86 | ToolPlace |  | place | normal |
| middle of the Rotate tool | 496, 98 | ToolRotate |  | rotate | normal |
| middle of the Place tool | 395, 98 | ToolPlace |  | place | normal |

The warp-to-morning drawer:

| step | point | under the pointer | topmost | tool after | time |
|---|---|---|---|---|---|
| pointer below the time display | 381, 76 | nothing | nothing |  |  |
| pointer on the date | 169, 29 | Warp3 | Warp3 |  |  |
| pointer on the sunrise button, from the date | 381, 76 | WarpToSunriseButton | WarpToSunriseButton |  |  |
| middle of the sunrise button | 381, 76 | WarpToSunriseButton |  |  | warps, +1.7 h |

The construction mode with the next alarm:

| step | point | under the pointer | topmost | tool after | time |
|---|---|---|---|---|---|
| alarm clock button | 29, 24 | alarmButton |  | place | normal |
| middle of the Move tool, the next alarm showing | 446, 146 | ToolMove |  | move | normal |
| top of the Place tool, the next alarm showing | 395, 134 | ToolPlace |  | place | normal |
| pointer on the first header of the list, the next alarm showing | 173, 121 | Header Image | Header Image |  |  |
| alarm clock button, again | 29, 71 | alarmButton |  | place | normal |
| middle of the Move tool, the next alarm hidden again | 446, 98 | ToolMove |  | move | normal |
| top of the Place tool, the next alarm hidden again | 395, 86 | ToolPlace |  | place | normal |

</details>

## time-80: 1280 × 720, interface at 100 %, time display at 80 %

<details>
<summary>On stock</summary>

The construction tools:

| step | point | under the pointer | topmost | tool after | time |
|---|---|---|---|---|---|
| middle of the Move tool | 297, 65 | ToolMove |  | move | normal |
| pointer on the top of the Place tool | 263, 57 | ToolPlace | Checkmark |  |  |
| top of the Place tool | 263, 57 | ToolPlace |  | place | normal |
| middle of the Rotate tool | 331, 65 | ToolRotate |  | rotate | normal |
| middle of the Place tool | 263, 65 | ToolPlace |  | place | normal |

The warp-to-morning drawer:

| step | point | under the pointer | topmost | tool after | time |
|---|---|---|---|---|---|
| pointer below the time display | 203, 46 | WarpToSunriseButton | WarpToSunriseButton |  |  |
| pointer on the date | 90, 22 | Warp3 | Warp3 |  |  |
| pointer on the sunrise button, from the date | 203, 46 | WarpToSunriseButton | WarpToSunriseButton |  |  |
| middle of the sunrise button | 203, 46 | WarpToSunriseButton |  |  | warps, +1.7 h |

The construction mode with the next alarm:

| step | point | under the pointer | topmost | tool after | time |
|---|---|---|---|---|---|
| alarm clock button | 15, 19 | alarmButton |  | place | normal |
| middle of the Move tool, the next alarm showing | 297, 65 | ToolMove |  | move | normal |
| top of the Place tool, the next alarm showing | 263, 57 | ToolPlace |  | place | normal |
| pointer on the first header of the list, the next alarm showing | 115, 48 | Warp5 | Warp5 |  |  |
| alarm clock button, again | 15, 51 | alarmButton |  | place | normal |
| middle of the Move tool, the next alarm hidden again | 297, 65 | ToolMove |  | move | normal |
| top of the Place tool, the next alarm hidden again | 263, 57 | ToolPlace |  | place | normal |

</details>

<details>
<summary>With this mod</summary>

The construction tools:

| step | point | under the pointer | topmost | tool after | time |
|---|---|---|---|---|---|
| middle of the Move tool | 297, 65 | ToolMove |  | move | normal |
| pointer on the top of the Place tool | 263, 57 | ToolPlace | Checkmark |  |  |
| top of the Place tool | 263, 57 | ToolPlace |  | place | normal |
| middle of the Rotate tool | 331, 65 | ToolRotate |  | rotate | normal |
| middle of the Place tool | 263, 65 | ToolPlace |  | place | normal |

The warp-to-morning drawer:

| step | point | under the pointer | topmost | tool after | time |
|---|---|---|---|---|---|
| pointer below the time display | 203, 46 | nothing | nothing |  |  |
| pointer on the date | 90, 25 | Warp3 | Warp3 |  |  |
| pointer on the sunrise button, from the date | 203, 46 | WarpToSunriseButton | WarpToSunriseButton |  |  |
| middle of the sunrise button | 203, 46 | WarpToSunriseButton |  |  | warps, +1.7 h |

The construction mode with the next alarm:

| step | point | under the pointer | topmost | tool after | time |
|---|---|---|---|---|---|
| alarm clock button | 15, 19 | alarmButton |  | place | normal |
| middle of the Move tool, the next alarm showing | 297, 97 | ToolMove |  | move | normal |
| top of the Place tool, the next alarm showing | 263, 89 | ToolPlace |  | place | normal |
| pointer on the first header of the list, the next alarm showing | 115, 80 | Header Image | Header Image |  |  |
| alarm clock button, again | 15, 51 | alarmButton |  | place | normal |
| middle of the Move tool, the next alarm hidden again | 297, 65 | ToolMove |  | move | normal |
| top of the Place tool, the next alarm hidden again | 263, 57 | ToolPlace |  | place | normal |

</details>

## time-150: 1280 × 720, interface at 100 %, time display at 150 %

<details>
<summary>On stock</summary>

The construction tools:

| step | point | under the pointer | topmost | tool after | time |
|---|---|---|---|---|---|
| middle of the Move tool | 297, 65 | WarpToSunriseMask |  | place | normal |
| pointer on the top of the Place tool | 263, 57 | TextTime | TextTime |  |  |
| top of the Place tool | 263, 57 | TextTime |  | place | normal |
| middle of the Rotate tool | 331, 65 | WarpToSunriseMask |  | place | normal |
| middle of the Place tool | 263, 65 | WarpToSunriseMask |  | place | normal |

The warp-to-morning drawer:

| step | point | under the pointer | topmost | tool after | time |
|---|---|---|---|---|---|
| pointer below the time display | 381, 59 | WarpToSunriseButton | WarpToSunriseButton |  |  |
| pointer on the date | 169, 17 | Warp3 | Warp3 |  |  |
| pointer on the sunrise button, from the date | 381, 59 | WarpToSunriseButton | WarpToSunriseButton |  |  |
| middle of the sunrise button | 381, 59 | WarpToSunriseButton |  |  | warps, +1.7 h |

The construction mode with the next alarm:

| step | point | under the pointer | topmost | tool after | time |
|---|---|---|---|---|---|
| alarm clock button | 29, 13 | alarmButton |  | place | normal |
| middle of the Move tool, the next alarm showing | 297, 65 | WarpToSunriseMask |  | place | normal |
| top of the Place tool, the next alarm showing | 263, 57 | Background_Lg |  | place | normal |
| pointer on the first header of the list, the next alarm showing | 115, 48 | Warp1 | Warp1 |  |  |
| alarm clock button, again | 29, 39 | alarmButton |  | place | normal |
| middle of the Move tool, the next alarm hidden again | 297, 65 | METButton |  | place | normal |
| top of the Place tool, the next alarm hidden again | 263, 57 | WarpToSunriseMask |  | place | normal |

</details>

<details>
<summary>With this mod</summary>

The construction tools:

| step | point | under the pointer | topmost | tool after | time |
|---|---|---|---|---|---|
| middle of the Move tool | 297, 65 | ToolMove |  | move | normal |
| pointer on the top of the Place tool | 263, 57 | ToolPlace | Checkmark |  |  |
| top of the Place tool | 263, 57 | ToolPlace |  | place | normal |
| middle of the Rotate tool | 331, 65 | ToolRotate |  | rotate | normal |
| middle of the Place tool | 263, 65 | ToolPlace |  | place | normal |

The warp-to-morning drawer:

| step | point | under the pointer | topmost | tool after | time |
|---|---|---|---|---|---|
| pointer below the time display | 381, 59 | nothing | nothing |  |  |
| pointer on the date | 169, 17 | Warp3 | Warp3 |  |  |
| pointer on the sunrise button, from the date | 381, 59 | WarpToSunriseButton | WarpToSunriseButton |  |  |
| middle of the sunrise button | 381, 59 | WarpToSunriseButton |  |  | warps, +1.7 h |

The construction mode with the next alarm:

| step | point | under the pointer | topmost | tool after | time |
|---|---|---|---|---|---|
| alarm clock button | 29, 13 | alarmButton |  | place | normal |
| middle of the Move tool, the next alarm showing | 297, 97 | ToolMove |  | move | normal |
| top of the Place tool, the next alarm showing | 263, 89 | ToolPlace |  | place | normal |
| pointer on the first header of the list, the next alarm showing | 115, 80 | Header Image | Header Image |  |  |
| alarm clock button, again | 29, 39 | alarmButton |  | place | normal |
| middle of the Move tool, the next alarm hidden again | 297, 65 | ToolMove |  | move | normal |
| top of the Place tool, the next alarm hidden again | 263, 57 | ToolPlace |  | place | normal |

</details>

## window-1080: 1920 × 1080, interface at 100 %, time display at 100 %

<details>
<summary>On stock</summary>

The construction tools:

| step | point | under the pointer | topmost | tool after | time |
|---|---|---|---|---|---|
| middle of the Move tool | 297, 65 | ToolMove |  | move | normal |
| pointer on the top of the Place tool | 263, 57 | WarpToSunriseButton | WarpToSunriseButton |  |  |
| top of the Place tool | 263, 57 | WarpToSunriseButton |  | move | warps, +1.8 h |
| middle of the Rotate tool | 331, 65 | ToolRotate |  | rotate | normal |
| middle of the Place tool | 263, 65 | WarpToSunriseMask |  | rotate | normal |

The warp-to-morning drawer:

| step | point | under the pointer | topmost | tool after | time |
|---|---|---|---|---|---|
| pointer below the time display | 254, 50 | WarpToSunriseButton | WarpToSunriseButton |  |  |
| pointer on the date | 113, 21 | Warp3 | Warp3 |  |  |
| pointer on the sunrise button, from the date | 254, 50 | WarpToSunriseButton | WarpToSunriseButton |  |  |
| middle of the sunrise button | 254, 50 | WarpToSunriseButton |  |  | warps, +1.7 h |

The construction mode with the next alarm:

| step | point | under the pointer | topmost | tool after | time |
|---|---|---|---|---|---|
| alarm clock button | 19, 15 | alarmButton |  | place | normal |
| middle of the Move tool, the next alarm showing | 297, 65 | Background_Lg |  | place | normal |
| top of the Place tool, the next alarm showing | 263, 57 | ControlIcon |  | place | normal |
| pointer on the first header of the list, the next alarm showing | 115, 48 | Warp3 | Warp3 |  |  |
| alarm clock button, again | 19, 47 | alarmButton |  | place | normal |
| middle of the Move tool, the next alarm hidden again | 297, 65 | ToolMove |  | move | normal |
| top of the Place tool, the next alarm hidden again | 263, 57 | WarpToSunriseMask |  | move | normal |

</details>

<details>
<summary>With this mod</summary>

The construction tools:

| step | point | under the pointer | topmost | tool after | time |
|---|---|---|---|---|---|
| middle of the Move tool | 297, 65 | ToolMove |  | move | normal |
| pointer on the top of the Place tool | 263, 57 | ToolPlace | Checkmark |  |  |
| top of the Place tool | 263, 57 | ToolPlace |  | place | normal |
| middle of the Rotate tool | 331, 65 | ToolRotate |  | rotate | normal |
| middle of the Place tool | 263, 65 | ToolPlace |  | place | normal |

The warp-to-morning drawer:

| step | point | under the pointer | topmost | tool after | time |
|---|---|---|---|---|---|
| pointer below the time display | 254, 50 | nothing | nothing |  |  |
| pointer on the date | 113, 21 | Warp3 | Warp3 |  |  |
| pointer on the sunrise button, from the date | 254, 50 | WarpToSunriseButton | WarpToSunriseButton |  |  |
| middle of the sunrise button | 254, 50 | WarpToSunriseButton |  |  | warps, +1.7 h |

The construction mode with the next alarm:

| step | point | under the pointer | topmost | tool after | time |
|---|---|---|---|---|---|
| alarm clock button | 19, 15 | alarmButton |  | place | normal |
| middle of the Move tool, the next alarm showing | 297, 97 | ToolMove |  | move | normal |
| top of the Place tool, the next alarm showing | 263, 89 | ToolPlace |  | place | normal |
| pointer on the first header of the list, the next alarm showing | 115, 80 | Header Image | Header Image |  |  |
| alarm clock button, again | 19, 47 | alarmButton |  | place | normal |
| middle of the Move tool, the next alarm hidden again | 297, 65 | ToolMove |  | move | normal |
| top of the Place tool, the next alarm hidden again | 263, 57 | ToolPlace |  | place | normal |

</details>

## window-1080-interface-150: 1920 × 1080, interface at 150 %, time display at 100 %

<details>
<summary>On stock</summary>

The construction tools:

| step | point | under the pointer | topmost | tool after | time |
|---|---|---|---|---|---|
| middle of the Move tool | 446, 98 | ToolMove |  | move | normal |
| pointer on the top of the Place tool | 395, 86 | WarpToSunriseButton | WarpToSunriseButton |  |  |
| top of the Place tool | 395, 86 | WarpToSunriseButton |  | move | warps, +1.8 h |
| middle of the Rotate tool | 496, 98 | ToolRotate |  | rotate | normal |
| middle of the Place tool | 395, 98 | WarpToSunriseMask |  | rotate | normal |

The warp-to-morning drawer:

| step | point | under the pointer | topmost | tool after | time |
|---|---|---|---|---|---|
| pointer below the time display | 381, 76 | WarpToSunriseButton | WarpToSunriseButton |  |  |
| pointer on the date | 169, 29 | Warp3 | Warp3 |  |  |
| pointer on the sunrise button, from the date | 381, 76 | WarpToSunriseButton | WarpToSunriseButton |  |  |
| middle of the sunrise button | 381, 76 | WarpToSunriseButton |  |  | warps, +1.7 h |

The construction mode with the next alarm:

| step | point | under the pointer | topmost | tool after | time |
|---|---|---|---|---|---|
| alarm clock button | 29, 23 | alarmButton |  | place | normal |
| middle of the Move tool, the next alarm showing | 446, 98 | Background_Lg |  | place | normal |
| top of the Place tool, the next alarm showing | 395, 86 | ControlIcon |  | place | normal |
| pointer on the first header of the list, the next alarm showing | 173, 73 | Warp4 | Warp4 |  |  |
| alarm clock button, again | 29, 71 | alarmButton |  | place | normal |
| middle of the Move tool, the next alarm hidden again | 446, 98 | ToolMove |  | move | normal |
| top of the Place tool, the next alarm hidden again | 395, 86 | WarpToSunriseMask |  | move | normal |

</details>

<details>
<summary>With this mod</summary>

The construction tools:

| step | point | under the pointer | topmost | tool after | time |
|---|---|---|---|---|---|
| middle of the Move tool | 446, 98 | ToolMove |  | move | normal |
| pointer on the top of the Place tool | 395, 86 | ToolPlace | Checkmark |  |  |
| top of the Place tool | 395, 86 | ToolPlace |  | place | normal |
| middle of the Rotate tool | 496, 98 | ToolRotate |  | rotate | normal |
| middle of the Place tool | 395, 98 | ToolPlace |  | place | normal |

The warp-to-morning drawer:

| step | point | under the pointer | topmost | tool after | time |
|---|---|---|---|---|---|
| pointer below the time display | 381, 76 | nothing | nothing |  |  |
| pointer on the date | 169, 32 | Warp3 | Warp3 |  |  |
| pointer on the sunrise button, from the date | 381, 76 | WarpToSunriseButton | WarpToSunriseButton |  |  |
| middle of the sunrise button | 381, 76 | WarpToSunriseButton |  |  | warps, +1.7 h |

The construction mode with the next alarm:

| step | point | under the pointer | topmost | tool after | time |
|---|---|---|---|---|---|
| alarm clock button | 29, 23 | alarmButton |  | place | normal |
| middle of the Move tool, the next alarm showing | 446, 146 | ToolMove |  | move | normal |
| top of the Place tool, the next alarm showing | 395, 134 | ToolPlace |  | place | normal |
| pointer on the first header of the list, the next alarm showing | 173, 121 | Header Image | Header Image |  |  |
| alarm clock button, again | 29, 71 | alarmButton |  | place | normal |
| middle of the Move tool, the next alarm hidden again | 446, 98 | ToolMove |  | move | normal |
| top of the Place tool, the next alarm hidden again | 395, 86 | ToolPlace |  | place | normal |

</details>

## What the measurements say

**On stock, the defects show in every window size and interface scale played, except with the time display alone at
80 %, where its drawer no longer reaches the tools: there, only the drawer opening from below the time display and
the header of the list covered with the next alarm shown remain. With the time display alone at 150 %, it covers more:
the middle of all three tools, and the top of the Place tool with the time display itself. With this mod as
installed, every tool takes its clicks in each, time never warps by mistake, and the construction mode moves down
and back with the next alarm.** The window does not change the positions on screen of the time display and the
tools, in pixels: KSP sizes its interface in pixels, times the interface scale.

## Played by a script

The protocol is played by scripts, through KSP-Util-MCPServer: no AI, nothing but Python 3 and the command line of
[CKAN](https://github.com/KSP-CKAN/CKAN), which installs the mods. They change the KSP install the environment variable
`KSPDIR` points at (its mods, its `settings.cfg`, a game under `saves/`), and ask first: a clean stock install, kept for
the tests, is best. They start KSP and quit it themselves, and move the mouse pointer: nobody may use the mouse
meanwhile. In
[`ksp-auto-tests/construction/construction-toolbar/automation/`](../../../../ksp-auto-tests/construction/construction-toolbar/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox game `construction-toolbar`, and the save made without this mod put into it | `_setup` | `python setup.py --step 1` |
| The save saved again with this mod | `_setup` | `python setup.py --step 2` |
| The install: on stock, or with this mod | `interface-80` (or another page) | `python setup.py --install stock` (or `fix`) |
| The protocol, on the same install | `interface-80` | `python run.py --install stock --log interface-80-stock.log.gz > interface-80-stock.txt` |

`setup.py` sets `ALARM_ROW_DISPLAYED_FLIGHT = False` in KSP's `settings.cfg`, for the next alarm to be hidden when the
save is loaded, and the window size and scales of the page; with this mod, `logLevel = Debug` in its
`ConstructionToolbar` node, for `KSP.log` to tell each drawer it filters and each move of the construction mode. The
script finds what it points at by moving the pointer over the screen and reading the interface objects that lie under
it, so that the same script plays any window size and interface scale: each tool as the rectangle over which it lies
under the pointer, whatever lies over it, its top a quarter of the way down; the alarm clock button as the rectangle
over which it is the topmost object; the date of the time display and the sunrise button of its drawer while time warps
at 5×, which holds the drawer open. Between two steps, the pointer rests in the middle of the screen for two seconds,
long enough for the drawer to close. `run.py` opens the construction mode as its button in the toolbar does, and reads
the tool selected with `construction_tool`; it clicks and moves the pointer with `mouse_click` and `mouse_move`. It
prints a raw log: a section per protocol, one line per reading of the game. From it and the `KSP.log` of the session,
`extract.py` writes the tables of this page, and `validate.py --install stock` (or `fix`) checks what this page says of
them, one PASS or FAIL per claim: on both, the window as large as the page says, Bill standing idle once the save is
loaded and the next alarm hidden; with this mod, `KSP.log` telling this mod on, its two patches installed, the drawer
filtered at each load, the construction mode moved down once and back once; then those of [the construction
tools](tools.md), [the drawer](drawer.md) and [the next alarm](alarm.md), on stock as each page shows them: with the
time display at 80 %, only the drawer opening from below and the header covered; at 150 %, the Move and Rotate tools
lost too, the click on the top of the Place tool neither selecting it nor warping, and the Move tool lost the next alarm
hidden again. Each script tells how to run it.

Step 2 of `_setup` makes the save this page loads: it installs this mod, loads the save made without it, waits until
every craft lies still, reads the craft and Bill, saves the game and takes out of the save what this mod wrote. It
checks what it made, one PASS or FAIL per claim: this mod running, every craft at rest, the capsule with its 2 parts,
Bill standing idle with nothing in hand, the save holding them as the save it started from, and nothing of this mod
left in it.

The raw logs and the `KSP.log` of the runs on this page, one folder per page, `interface-80` to
`window-1080-interface-150`; the first one, in
[`ksp-auto-tests/construction/construction-toolbar/checking/interface-80/`](../../../../ksp-auto-tests/construction/construction-toolbar/checking/interface-80/):

- on stock:
  [`interface-80-stock.txt`](../../../../ksp-auto-tests/construction/construction-toolbar/checking/interface-80/interface-80-stock.txt),
  [`interface-80-stock.log.gz`](../../../../ksp-auto-tests/construction/construction-toolbar/checking/interface-80/interface-80-stock.log.gz);
- this mod as installed:
  [`interface-80-fix.txt`](../../../../ksp-auto-tests/construction/construction-toolbar/checking/interface-80/interface-80-fix.txt),
  [`interface-80-fix.log.gz`](../../../../ksp-auto-tests/construction/construction-toolbar/checking/interface-80/interface-80-fix.log.gz).

The saves, and the run that made the second one (step 2 of `_setup`), in
[`ksp-auto-tests/construction/construction-toolbar/checking/tools/`](../../../../ksp-auto-tests/construction/construction-toolbar/checking/tools/):
[`construction-toolbar-tools.sfs.zip`](../../../../ksp-auto-tests/construction/construction-toolbar/checking/tools/construction-toolbar-tools.sfs.zip),
[`construction-toolbar-tools-save-again.sfs.zip`](../../../../ksp-auto-tests/construction/construction-toolbar/checking/tools/construction-toolbar-tools-save-again.sfs.zip),
[`save-again.txt`](../../../../ksp-auto-tests/construction/construction-toolbar/checking/tools/save-again.txt),
[`save-again.log.gz`](../../../../ksp-auto-tests/construction/construction-toolbar/checking/tools/save-again.log.gz).
