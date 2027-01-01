# Stepwise transmission irregular graphs

**Girth eight.** The [105-vertex graph](horizon/) improves the
399-vertex reference in HorizonMath. The construction, [edge list](horizon/graph105.json),
[Lean proof](horizon/Graph105.lean), two checkers and the local benchmark output are available.

**Minimum degree.** [Every stepwise transmission irregular graph with a cycle and girth at least six has minimum degree at least three](horizon/MINIMUM_DEGREE.md). The proof uses no bound on the number of vertices. The complete bipartite graph $K_{2,3}$ shows why excluding four-cycles matters.

**Unrestricted bounds at girth eight.** The minimum order lies in **[61, 105]**. The [earlier argument about degree two](horizon/LOW_DEGREE.md) can now be replaced by the minimum-degree theorem. For minimum degree at least three, [a finite check of 325 parameter choices](horizon/SMALL_ORDERS.md) rules out orders below 57. An [initial screen](horizon/check_small_orders.py) leaves possibilities at 57. [Distance and degree counts](horizon/ORDERS_57_59.md) together with a [second finite check](horizon/check_57_59.py) now exclude both 57 and 59. Whether order 61 is attainable remains open.

**Sharp with one transitive part.** The [minimum is 105](horizon/ONE_PART.md) for connected graphs with a cycle, girth at least eight and transmission difference one across each edge if the automorphism group acts transitively on one side of the bipartition. The other side can have different degrees and several orbits. The proof combines [the constant-degree case](horizon/BIREGULAR.md), [a cut argument](horizon/ONE_PART.md) and [finite orbit checks](horizon/ORBIT_CASES.md). The unrestricted minimum remains open.

**Without symmetry.** The [degree-two obstruction](horizon/SUBDIVISIONS.md)
excludes all full subdivisions. Every biregular example of girth at
least eight has order at least 77. Below 105 only degrees four and
three with orders 77 and 91 remain in this class. A [separate block construction](blocks/) gives a cut criterion
for generators of many larger examples and counts isomorphism classes.

## STI graphs of girth six and unbounded diameter

For every odd $k\ge5$, two explicit graphs on $671k$ vertices have girth
six and diameter $\max(k,6)$. At the ends of every edge, the sums of
distances to all vertices differ by one. The two graphs have identical
distance distributions at corresponding vertices and different adjacency
spectra.

Read the [proof and construction](PAPER.md). The starting point is
[Dobrynin's two graphs of order 399](https://arxiv.org/abs/2612.31205),
which already disprove the girth-four conjecture. Here the diameter grows
without bound and there are just two transmission values.

## Reproduce the checks

[verify.py](verify.py) uses Python 3.9 or later with no dependencies.

```sh
python verify.py
python verify.py --all-roots --k 5 6 7
python verify.py --k 5 --twist 9 --edges twisted-5.txt
```

The default run computes the local distance table, checks eight starts in
each finite graph (including vertices next to the seam), counts forward
walks and tests changes to the parameters. The second command runs BFS
from all 24,156 vertices across six graphs. The last command writes each
undirected edge once as two space-separated 0-based vertex IDs. It requires
a new output file. IDs run by layer, then middle coordinate, then field
element, all in increasing order. Use twist 1 for the untwisted graph.

| $k$ | vertices per graph | $T_{12}$ | $T_{10}$ | STI |
|---:|---:|---:|---:|:---:|
| 5 | 3,355 | 13,350 | 13,349 | yes |
| 6 | 4,026 | 17,010 | 17,070 | no |
| 7 | 4,697 | 21,402 | 21,401 | yes |

## Lean verification

[Strip.lean](Strip.lean) uses only Lean 4.36.0 and its standard library.
Run from this directory with the toolchain in [lean-toolchain](lean-toolchain).

```sh
lean -j1 -DwarningAsError=true Strip.lean
```

* `exact_walk` proves that the computed masks encode the strip walk
  relation. `saturation_certificate` checks both roots by kernel reduction.
* `shortest_strip` and `shortest_quotient` prove exact minimal lengths at both
  normalized roots. Competing lifts can have arbitrary label and field
  coordinates on layers differing by a nonzero multiple of $2k$.
* `all_transmissions` sums the resulting lengths for all $k\ge5$.
  `stepwise_iff` proves that these two transmissions differ by one exactly
  for odd $k$.

The file prints axiom dependencies. The strip symmetries, interpretation
by graph coverings, girth and spectral argument are given in the written
proof. The Lean file focuses on distances and transmissions in the two
normalized coordinate systems.

## Status

This is a computational research note. The construction, proofs and checks
were developed with OpenAI Codex. No external review is claimed.
