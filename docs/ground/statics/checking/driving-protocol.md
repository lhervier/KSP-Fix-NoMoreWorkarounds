# The protocol: on the runway, while the world moves

Part of [No More Workarounds](../../../../README.md#ground), [Statics](../README.md#checked), for
[Checking the statics: driving on while the world moves](driving.md): how the deck of the runway of the KSC is read
under a rover by [KSP Diag - Terrain Height](https://github.com/lhervier/KSP-Diag-TerrainHeight), on the same spot,
just before and just after the game moves its whole world. Nothing is loaded here: from the first line to the last, it
is one single flight. The columns it fills are in
[its window](https://github.com/lhervier/KSP-Diag-TerrainHeight/blob/main/docs/the-window.md). The protocol is the same
without this fix and with it.

It is [the driving protocol of the ground](../../terrain/checking/driving.md#the-protocol), played on the deck of the
runway instead of the grass: every 500 m the craft you fly travels, KSP moves the floating origin back onto it, and
with it the terrain sphere, which carries the runway of the KSC too. Does the deck move when the world moves?

It needs a single craft: while another landed craft is loaded, the game does not move the world at all
(`Krakensbane.SafeToEngage`, and
[Diag FloatingOrigin, a rover near a parked craft](https://github.com/lhervier/KSP-Diag-FloatingOrigin/blob/main/docs/the-measurements-parked-craft.md)).

## The rover

[`Diag2-Rover`](../../../../ksp-auto-tests/ground/statics/checking/driving/Diag2-Rover.craft), launched from the
Spaceplane Hangar onto the runway, in a sandbox game: it starts at the western end of the deck, facing east, along the
runway. No save is needed, and none is loaded: the game places a craft launched onto the runway itself, on stock as
with this fix. Turn on Infinite Electricity (cheats): the rover drives about 2 km.

## The protocol

Launch the rover and **do not change scene again**: no save, no load, no trip back to the space centre. Every record
is taken in both windows, Diag TerrainHeight's and Diag FloatingOrigin's, without moving in between. Then, for each
move of the world:

1. **Drive east along the deck** until **Origin distance** in Diag FloatingOrigin reads just under 500 m, the last
   metres slowly. Stop, brakes on, on the deck. Wait for the digits of Diag TerrainHeight to stop moving, and record:
   **line 1**.
2. **Creep on** until **Origin distance** drops back near zero: the world has moved. Stop.
3. **Drive back onto the spot of line 1**, to within a few centimetres. Wait for the digits, and record: **line 2**.
   Diag FloatingOrigin reads 1 move on this line.

Then drive on to the next move and do it again: three moves, about 1.5 km of deck.

⚠️ **Do not save while the series is running.** The readings are only comparable if they are all taken in the one
flight.

## What the lines are worth

Line 1 and line 2 are read on the same spot of the deck, a move of the world apart. **Ground under craft** is the deck
itself, the first surface the ray meets: its change from line 1 to line 2 is how much the deck moved under the rover.
**Ground KSP computes** is the height the game computes for the ground at that spot, several metres below the deck:
it should not move, and **Difference**, the first minus the second, reads thousands of millimetres, which tells you
the ray met the deck. Compare the change of the deck with the step of a float at that distance from the centre of
Kerbin, 62.5 mm: a deck placed in float by the game moves by anything up to that step.

The spot has to be found again exactly: a few metres along the deck change the reading more than the move does.
That is why the protocol is played by a script, which parks the rover on the same spot to within 5 cm. One move says
nothing on its own: it is the series that is worth reading.

## Played by a script

See [Checking the statics: driving on while the world moves, played by a script](driving.md#played-by-a-script).
