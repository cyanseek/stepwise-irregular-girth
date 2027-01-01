# A cut criterion for the subdivided block construction

[A. A. Dobrynin, Section 2](https://arxiv.org/pdf/2612.31205) built a
399-vertex graph of girth eight by joining subdivided copies of $K_{3,3}$
along a cubic base graph. We analyze what happens when the base and all
the edge identifications are allowed to vary.

The criterion is a condition on cuts of the base. It produces, in particular,
at least **3,565,708,382,592,473,514,513 pairwise nonisomorphic** stepwise
transmission irregular graphs on 651 vertices, all of girth eight and
diameter 14. The count is a lower bound from a group action. The smaller
[105-vertex example](../horizon/README.md) uses a different construction.

## Construction

Let $H$ be a connected simple cubic bipartite graph of girth at least six on
$2n$ vertices. Place a copy of $K_{3,3}$ at each base vertex $v$.
Label its two sides $L_i,R_i$ for $i\in\mathbb Z/3$. Color the edge
$L_i R_{i+c}$ by $c$. Assign the three incident base edges at $v$ bijectively
to these three colors. The assignments at different vertices are independent.

Subdivide each block edge once. For a base edge $e=uv$, identify the three
new vertices in its matching at $u$ with the three in its matching at $v$
using any bijection. Call the resulting graph $P$. Its vertices are

* $12n$ original vertices of degree three, in fibers of size six over
  $V(H)$, and
* $9n$ midpoint vertices of degree four, in fibers of size three over
  $E(H)$.

Thus $P$ is a connected simple bipartite graph with $21n$ vertices and
$36n$ edges. The connectivity follows since each subdivided block is
connected and paired blocks meet.

Write $t(v)=\sum_{w\in V(H)}d_H(v,w)$. For $e=uv$ put

$$
W_u(e)=\{w:d_H(u,w)<d_H(v,w)\},\qquad
M_e=|\delta_H(W_u(e))|.
$$

Here $\delta_H(W)$ is the set of edges with exactly one endpoint in $W$.
Bipartiteness precludes ties between $u$ and $v$ at any vertex of $H$.

## The criterion

**Theorem.** For every choice of the bijections, $P$ has girth eight and
diameter $2\operatorname{diam}(H)$. An original vertex above $v$ has
transmission $21t(v)+86$. A midpoint above $e=uv$ has transmission

$$
\frac{21}{2}(t(u)+t(v))+3M_e+42 .
$$

Consequently the transmissions at the ends of every edge of $P$ differ
by one exactly when $H$ is transmission-regular and $M_e=15$ for every
base edge.

**Proof.** First consider the graph on the original vertices formed by
joining two whenever they have a common midpoint. Such a midpoint is
unique. In one block it comes from an edge of $K_{3,3}$, and across
blocks each original vertex meets only one midpoint of the matching
for the given base edge. This excludes a four-cycle in $P$.
A six-cycle would use three distinct originals and three distinct
midpoints. All three originals cannot be in one block, since $K_{3,3}$
has no triangle. With two in one block and one in another, the latter
would use the same midpoint twice. Three distinct blocks would make
a triangle in the base. This excludes a six-cycle. A subdivided four-cycle
in any one block is an eight-cycle.

For distances, project $P$ onto the graph $S$ obtained by subdividing
each base edge once. The projection to $S$ gives a lower bound for
distances. Traversing a block from one matching to a different matching
gives two choices of output midpoint for each input midpoint. Each
output can likewise be reached from two inputs, by following the two
ends of its block edge. Thus **two successive such passages allow every
output**. Indeed the two reachable labels and the two labels leading to the
desired output must intersect, since both pairs are subsets of the same
three-element set. An intervening permutation does not change this argument.

The table lists every correction to the projected lower bound.
The distance in the first column is measured in $S$. A missed target
is one vertex of the indicated fiber that cannot be reached at that distance.
Each such vertex costs two extra steps except in the two same-fiber rows,
where the costs are displayed separately.

| root and target | projected distance | target fibers | missed per fiber | extra distance in total |
|---|---:|---:|---:|---:|
| original to own block | 0 | 1 | 5 | $3\cdot2+2\cdot4=14$ |
| original to original | 2 | 3 | 4 | 24 |
| original to original | 4 | 6 | 2 | 24 |
| original to midpoint | 1 | 3 | 2 | 12 |
| original to midpoint | 3 | 6 | 1 | 12 |
| midpoint to own fiber | 0 | 1 | 2 | $2\cdot4=8$ |
| midpoint to original | 1 | 2 | 4 | 16 |
| midpoint to original | 3 | 4 | 2 | 16 |
| midpoint to midpoint | 2 | 4 | 1 | 8 |

To see the entries, the route in $S$ is unique at each listed positive
distance since $S$ has girth at least twelve. Starting at an original
fixes the first midpoint. Each intermediate passage has the two choices
just described, and each reached midpoint has two distinct original
endpoints in the target block. At an original target, a missed vertex
can be reached by two more steps from the reachable endpoint of the
opposite side. At a midpoint target, a missed label can be reached by
using one extra block edge between the entering vertex and the opposite
endpoint of the desired matching edge. Distinct midpoints of the same
fiber have no common original, and a length-four path joins them inside
one block. All longer projected routes include two successive passages,
so they need no correction. The corrections sum to 86 for original roots
and 48 for midpoint roots.

Let $F(z)$ be the sum of distances in $S$ from $z$ with weight six on
base vertices and three on base edges. For a base vertex $v$,
the distance in $S$ to edge $xy$ equals $d_H(v,x)+d_H(v,y)$ since the
two distances differ by one. Summing over the three incidences at each
base vertex gives

$$
F(v)=12t(v)+9t(v)=21t(v).
$$

For the midpoint $e$ of $uv$ in $S$, distances to all base vertices
equal the averages of the distances from $u,v$. At another edge $f=xy$
the average still applies unless $d_S(u,f)=d_S(v,f)$, in which case add
one. This equality holds precisely when $x$ and $y$ are on different sides
of the cut, by the distance formula above for vertex-to-edge distances.
The edge $e$ itself also crosses the cut, but needs a correction of minus
one in place of plus one. It follows that

$$
F(e)=\frac{F(u)+F(v)}2+3M_e-6.
$$

Adding the local corrections proves the transmission formulas.
An edge of $H$ joins blocks whose original transmissions must be within
two of each other if $P$ is stepwise transmission irregular, since a midpoint
is adjacent to originals in both. Their difference is a multiple of 21,
so $t$ is constant by connectivity. The midpoint transmission minus the
original transmission is now $3M_e-44$. Its absolute value is one exactly
when $M_e=15$.

Finally the maximum distance in $S$ is $2\operatorname{diam}(H)$.
In particular for two distinct edges one can choose endpoints at base
distance at most $\operatorname{diam}(H)-1$ by bipartiteness. All corrected
distances in the table are at most six and $\operatorname{diam}(H)\ge3$.
A pair of blocks over diametral base vertices attains the bound. This
completes the proof.

## Recovering the blocks

An isomorphism of two such graphs must preserve the original and midpoint
classes by their degrees. Consider two neighbors $a,b$ of a midpoint $m$.
The number of eight-cycles passing through $a,m,b$ is **eight** if $a,b$
belong to the same block and **two** otherwise.

To count these cycles, complete the two-edge path with a simple six-edge
path avoiding $m$. The completion passes through three further midpoints.
Each midpoint either stays within a block or crosses a base edge.

* If $a,b$ are in the same block, staying inside gives four completions,
  since the block edge $ab$ lies in four four-cycles. A completion leaving
  the block must cross out and back on the same base edge. The two
  crossings cannot be consecutive, since an original vertex meets only one
  midpoint for that base edge. Thus the first and last midpoints cross.
  Either of the two other base edges at the block works. For each one,
  the two crossing labels are distinct and the corresponding matching
  edges in the neighboring block have exactly two cross edges between their
  endpoints. This gives four more completions.
* If $a,b$ belong to different blocks, one or three crossings are possible
  by parity. Three would give a four-cycle in $H$ or an immediate
  reversal, both excluded. With one crossing, only the middle midpoint
  can cross, since either end would otherwise reuse $m$. Either of the
  two remaining labels on the same base edge works. Each leaves a unique
  path of length three to $a$ in one block and to $b$ in the other.

One can therefore reconstruct each block by joining just the original
pairs with count eight. Their connected components are the copies of
$K_{3,3}$. One then recovers the base by the pairs of components incident
to each midpoint.

Fix the base and local assignments. There are $6^{3n}$ choices of the
bijections, one permutation per base edge. An isomorphism induces an
automorphism of $H$. Once it is fixed, at most six maps remain for each
block because its permutation of matching colors is prescribed.
In fact, a color-preserving block automorphism preserving the sides has
form $L_i\mapsto L_{i+b}, R_i\mapsto R_{i+b}$. Exchanging sides instead
gives $L_i\mapsto R_{b-i}, R_i\mapsto L_{b-i}$. These follow directly by
preserving all differences $j-i$. For any prescribed color permutation
the count is at most the size of this kernel.
The block maps determine all images of the paired matching edges and
hence all target bijections. Thus the number of isomorphism classes is at least

$$
\left\lceil\frac{6^n}{|\operatorname{Aut}(H)|}\right\rceil.
$$

## Two bases and a control

Use parts $X_i,Y_i$ indexed by $\mathbb Z/n$ and join $X_i$ to
$Y_i,Y_{i+1},Y_{i+a}$. Translations and the map exchanging $X_i$ with
$Y_{-i}$ give vertex transitivity. Direct distance checks give these values.

| $n$ | $a$ | $t$ | $M_e$ on all edges | order of $P$ | diameter | original, midpoint |
|---:|---:|---:|---:|---:|---:|---:|
| 19 | 12 | 125 | 15 | 399 | 10 | 2711, 2712 |
| 31 | 6 | 265 | 15 | 651 | 14 | 5651, 5652 |
| 13 | 4 | 71 | 9 | 273 | 10 | 1577, 1560 |

In the first two cases an automorphism fixing $X_0$ and its three
neighbors fixes the entire base. To check this, label each vertex by its
four distances to these four marked vertices in fixed order. Twice replace
every label by its previous value together with the multiset of neighboring
labels. For $n=19$ the numbers of distinct labels are $20,32,38$. For
$n=31$ they are $33,59,62$. All vertices have become distinct, so
$|\operatorname{Aut}(H)|\le 2n\cdot 6$.
This proves lower bounds of 2,672,630,438,643 and
3,565,708,382,592,473,514,513 classes at orders 399 and 651, respectively.

Run `python check_blocks.py` with Python 3.9 or later. The [checker](check_blocks.py)
computes the cuts and stabilizer bounds, checks distances from every root,
and counts cycles through every indicated pair for both the identity and
a varying choice of permutations at orders 399 and 651. The 273-vertex
case checks that a base with cut size nine fails the criterion.

A further [check with unequal transmissions](check_asymmetric.py) switches two edges of the second base and permutes the local colors separately at each vertex. Run `python check_asymmetric.py` in this directory. On that 651-vertex graph the base transmissions range from 255 to 275 and the cut sizes from 11 to 21. Both formulas agree at every vertex, but some edges have transmission difference 133.
