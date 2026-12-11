# The culprit: the scatter density

Part of [No More Workarounds](../../../README.md#ground), [Scatter Density](README.md#the-culprit): how stock decides
how much scatter a terrain quad grows, and why a quad pays for the quads built before it.

Not a rounding, unlike the other fixes of the ground: a running total that stock forgets to set back to zero. It has
nothing to do with where the scatter is drawn ([Scatter](../scatter/README.md)), and it is the same with that fix or
without it.

## How stock counts the scatter of a quad

The rocks, the grass and the trees of a body grow on its terrain quads of the most detailed level only, and stock
decides how many of each kind a quad grows while it builds the quad's vertices, in the body's `PQSLandControl`:

- **For every vertex**, for every land class that covers it by more than 5 %, and for every kind of scatter that land
  class lists, `PQSLandControl.OnVertexBuild` adds the kind's density there, times the land class's share of the
  vertex, divided by the number of vertices of a quad, to one running total per kind of scatter.
- **Once the quad is built**, `PQSLandControl.OnQuadBuilt` gives it a holder of each kind whose total is positive, its
  number of objects worked out from that total and from the quad's area
  (`PQSLandControl.LandClassScatter.AddScatterMeshController`), and sets that total back to zero, ready for the next
  quad.

## A density below zero

A land class can list a kind of scatter at a negative density, to keep it off: on Kerbin, the land class
`BaseBeach` lists the trees (`Tree00`) and the grass (`Grass00`) at −1. A vertex of beach takes trees and grass off the
totals, and a quad on the shore grows fewer of them, or none.

The beaches are not alone. Read in the land classes of the stock bodies, as the game holds them:

| body | land classes with a negative density | kinds of scatter |
|---|---|---|
| Kerbin | beaches, snow, tundra, desert ground, ice caps, ocean bottom, savannah | trees, grass, pines, cacti |
| Eve | sea | rocks |
| Duna | ice caps | rocks |
| Laythe | beaches, sea floor, mud, snow, ice caps | rocks |

The other bodies with a land control, Gilly, the Mun, Minmus, Ike, Vall, Tylo, Bop, Pol and Eeloo, list none.

## The total that is never set back

`PQSLandControl.OnQuadBuilt` sets back to zero only the totals it used: the positive ones. A total left below zero
stays as it is, and the next quad built starts from it. Its trees and its grass pay back what the beach left, and it
grows none of that kind until the debt is paid, then the quads after it, wherever they are: usually where the craft
goes next, far from any beach.

The totals are made once per scene, by `PQSLandControl.OnSetup`, at zero: loading the game clears the debt, and
nothing else does. Each body has its own.

## What it does in game

- **The debt grows with every quad of beach built**, and a quad on a small island, beach on every side, adds to it
  more than most. It is paid by the next quads that grow trees or grass, one after the other, each giving up its own:
  a single stay by the sea can cost the trees and the grass of many quads.
- **The order the quads are built in decides who pays.** When a game is loaded, the quads around the craft are built
  first, while the totals are still clear, and its own trees and grass are there; the quads built later, further out,
  pay for the shore. A craft that moves on and comes back has its terrain built again after the shore, and pays for
  it: the grass and the trees around it are gone, until the game is loaded again.
- **The kinds of scatter without a negative density are never touched**: Kerbin's rocks always grow.

Measured in [Checking the scatter density: back from a beach](checking/back-from-a-beach.md).
