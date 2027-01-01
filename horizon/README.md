# A 105-vertex stepwise transmission irregular graph of girth eight

**Minimum degree.** [Every stepwise transmission irregular graph with a cycle and girth at least six has minimum degree at least three](MINIMUM_DEGREE.md). The proof uses no bound on the number of vertices. The complete bipartite graph $K_{2,3}$ shows why excluding four-cycles matters.

**Unrestricted bounds at girth eight.** The minimum order lies in **[61, 105]**. The [earlier argument about degree two](LOW_DEGREE.md) can now be replaced by the minimum-degree theorem. For minimum degree at least three, [a finite check of 325 parameter choices](SMALL_ORDERS.md) rules out orders below 57. An [initial screen](check_small_orders.py) leaves possibilities at 57. [Distance and degree counts](ORDERS_57_59.md) together with a [second finite check](check_57_59.py) now exclude both 57 and 59. Whether order 61 is attainable remains open.

**Sharp with one transitive part.** The [minimum is 105](ONE_PART.md) for connected graphs with a cycle, girth at least eight and transmission difference one across each edge if the automorphism group acts transitively on one side of the bipartition. The other side can have different degrees and several orbits. The proof combines [the constant-degree case](BIREGULAR.md), [a cut argument](ONE_PART.md) and [finite orbit checks](ORBIT_CASES.md). The unrestricted minimum remains open.

The graph below has 105 vertices, 180 edges, girth eight and diameter six.
Its 45 vertices of degree four have transmission 412 and its 60 vertices
of degree three have transmission 411. Here the transmission of a vertex
is the sum of its shortest-path distances to all vertices.

This lowers the 399-vertex construction bound by 294 vertices for
[HorizonMath's stepwise_girth_eight problem](https://github.com/ewang26/HorizonMath/blob/0a84343c99034640c99f0d602b1676ef41fb2022/data/problems_expanded_additions.json).
The reference graph on 399 vertices is due to
[A. A. Dobrynin, Proposition 1](https://arxiv.org/pdf/2612.31205).
Without transitivity, the [degree-two obstruction](SUBDIVISIONS.md)
and the [order bound](LOWER_BOUND.md) give at least 77 vertices for
every biregular example. The benchmark output here is a local replay.

## Construction

Use three left fibers $A_0,A_1,A_2$ and four right fibers $B_0,B_1,B_2,B_3$.
Each fiber contains residues modulo 15. An entry $d$ in cell $(i,j)$ joins
$A_i(t)$ to $B_j(t+d)$ for every residue $t$.
Two entries in a cell specify two disjoint matchings.

| | $B_0$ | $B_1$ | $B_2$ | $B_3$ |
|---|---:|---:|---:|---:|
| $A_0$ | — | 0 | 0 | 0, 6 |
| $A_1$ | 0 | 0 | 10 | 8 |
| $A_2$ | 0, 3 | 4 | 9 | — |

The graph is simple and bipartite. Each row contributes four shifts and
each column contributes three. The vertex IDs in [graph105.json](graph105.json)
are $15i+t$ and $45+15j+t$, respectively.

## Verification

Simultaneous translation of every residue is an automorphism.
One root per fiber therefore suffices. Write $S_l$ for the set at distance
$l$ from a root. Starting with $S_0$ equal to the singleton root, form
$S_{l+1}$ from all neighbors of $S_l$ by removing vertices already seen.
For an edge with shift $d$, use $+d$ from left to right and $-d$ in reverse.
The sets have the following sizes.

| root | $S_0$ | $S_1$ | $S_2$ | $S_3$ | $S_4$ | $S_5$ | $S_6$ | transmission |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| $A_0,A_1,A_2$ | 1 | 4 | 8 | 24 | 28 | 32 | 8 | 412 |
| $B_0,B_1,B_2,B_3$ | 1 | 3 | 9 | 18 | 42 | 24 | 8 | 411 |

Every row sums to 105 and ends at distance six. The entries weighted by
their column indices give the transmissions in the last column. Every
edge has one endpoint of each type, hence the difference is one.

From any left root there are $4\cdot2=8$ two-step walks without reversal
and $4\cdot2\cdot3=24$ three-step walks without reversal.
These match the second and third shell sizes. Thus all walks of each
length have distinct endpoints. A four-cycle or six-cycle would give
two walks of length two or three from a left root to the same vertex.
There are no odd cycles. An eight-cycle in the stated IDs is

$$
0,\ 60,\ 15,\ 98,\ 2,\ 77,\ 22,\ 90,\ 0.
$$

## Reproduce

With Python 3.9 or later, run the following from this directory.

```sh
python check105.py
```

The checker compares the zero-argument [generator](graph105.py) to the
[edge list](graph105.json), runs BFS independently from every vertex and
counts shortest paths through each layer. It also counts the 225 eight-cycles.
Each pair of shortest paths to a vertex at distance four gives a simple
eight-cycle by the girth bound, and every eight-cycle is counted once at
each of its eight possible starting vertices.

The generator and the JSON file both passed the unmodified
[upstream validator](https://github.com/ewang26/HorizonMath/blob/0a84343c99034640c99f0d602b1676ef41fb2022/validators/stepwise_girth_eight.py)
locally, reporting 105 vertices. To repeat with that checkout, put its
root on the Python import path, then run

```python
from graph105 import proposed_solution
from validators.stepwise_girth_eight import validate

print(validate(proposed_solution()))
```

## Search idea

In a cyclic lift of a complete bipartite quotient the edges between two
fibers form a single matching. We widened the search to a biregular
multigraph on the same seven base vertices. Omitting two cells freed two
extra shifts, while keeping every final degree fixed. For each base we
set the shifts of a spanning tree to zero by changing the origins of its
fibers. A closed walk of length below eight with no immediate reversal
can lift to a cycle only if its signed sum of shifts vanishes modulo 15.
We removed those choices before computing transmissions. The checks above
depend only on the displayed construction.

## Independent check and benchmark replay

Run `python independent.py` for a second implementation. It computes the
distances by Floyd–Warshall and removes each edge in turn to find the
shortest cycle containing it. It also rejects a missing edge and a
reversed duplicate edge.

From a checkout of [HorizonMath at 0a84343](https://github.com/ewang26/HorizonMath/tree/0a84343c99034640c99f0d602b1676ef41fb2022) with its Python dependencies, run

```sh
python scripts/evaluate.py --dataset expanded --problem-id stepwise_girth_eight --mode benchmark --llm-output /path/to/horizon/graph105.py --json
```

The [local evaluator output](evaluation.json) reports `valid: true` and
`beats_baseline` with 105 versus 399 vertices, a reduction of 73.68%.
This output is for one public problem evaluated locally.
The search and checks used OpenAI Codex.

## Formal proof

[Graph105.lean](Graph105.lean) uses only the standard library of Lean 4.36.0.
Run from this directory with the repository's toolchain.

```sh
lean -j1 -DwarningAsError=true Graph105.lean
```

`Graph105.witness_105` expands the twelve shifts, checks the 180 edges
and proves the symmetry and simplicity of the graph. It verifies shortest
paths between every pair, the diameter, the lower bound on every simple cycle,
a cycle of length eight, and the transmissions at both ends of every edge.
The packed distances are proof hints. Each distance has a walk attaining it
and a lower bound against arbitrary walks. The file prints the axiom
dependencies of the main results.
