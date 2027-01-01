# Why 105 appears, and a sharp bound with symmetry

**Theorem.** Among connected simple $(4,3)$-biregular graphs of girth at
least eight with unit transmission differences on edges and a transitive
automorphism action on at least one degree class, the minimum order is
**105**. The [example](README.md) is transitive on vertices of degree four.
Its automorphism group is $S_3\times S_5$.

The construction below explains the upper bound by hand. The lower bound
uses the [order restriction](LOWER_BOUND.md) and a finite enumeration.
A smaller graph without the symmetry assumption remains possible.

## Three Petersen graphs and five arrays

Take sets $I$ and $J$ of sizes three and five. For each $j\in J$, let
$\Pi_j$ be the three ways to divide $J\setminus\{j\}$ into two unordered
pairs. Make 45 points $(i,j,\pi)$ where $i\in I$ and $\pi\in\Pi_j$.
Use two kinds of lines.

* A **horizontal** line $(i,S)$, where $S$ is a two-element subset of
  $J$, consists of the points in row $i$ whose partition contains $S$.
* A **vertical** line $(j,\sigma)$, where $\sigma:I\to\Pi_j$ is a
  bijection, consists of $(i,j,\sigma(i))$ for all $i\in I$.

There are 30 lines of each kind, all of size three. Every point lies on
two lines of each kind. Take the bipartite incidence graph. The natural
action of $S_I\times S_J$ is transitive on points and on lines of each
kind separately.

For the exact relabeling of the [cyclic construction](graph105.py), set
$I=\mathbb Z/3$, $J=\mathbb Z/5$ and call the three partitions of the
four nonzero residues

$$
\pi_0=13|24,\qquad \pi_1=14|23,\qquad \pi_2=12|34.
$$

Here $ab$ denotes the pair $\{a,b\}$. A vertex $A_r(t)$ goes to the point
$(i,j,j+\pi_r)$ using the row and column in the following table.

| fiber | $i$ | $j$ |
|---|---|---|
| $A_0$ | $t+1$ | $t$ |
| $A_1$ | $t$ | $t$ |
| $A_2$ | $t$ | $t+4$ |

$B_0(t)$ and $B_3(t)$ are the horizontal lines
$(t,\{t+2,t+3\})$ and $(t+1,\{t+1,t+3\})$.
$B_1(t)$ and $B_2(t)$ are vertical lines in column $t$. The rows at
which their bijections take the partitions $t+\pi_0,t+\pi_1,t+\pi_2$,
in that order, are $(t+1,t,t-1)$ and $(t+1,t-1,t)$ respectively.
The [relabeling check](petersen105.py) compares all 180 incidences.

## Counting distances

Call distinct points collinear if they lie on a common line. Within one
row the points are precisely the 15 edges of the Petersen graph, viewed
as the graph on two-element subsets of $J$ with adjacency by disjointness.
The column of an edge is its omitted element. Two points in a row are
collinear precisely when the edges share an endpoint. In one column the
points form a three-by-three array with coordinates $i,\pi$. They are
collinear precisely when both coordinates differ.

No pair of points belongs to more than one line. Any triple of pairwise
collinear points lies on one line. Indeed, it must occupy a single row or
a single column. Three pairwise incident edges in the Petersen graph have
a common endpoint because it has no triangle. In a column a triple with
all three rows and all three partitions distinct is a bijection. This
excludes four- and six-cycles.

Fix a point $x=(i,c,e)$ and view $e$ as a Petersen edge.
For each $d\ne c$ there is exactly one edge in column $d$ sharing an
endpoint with $e$. Denote it by $f_d(e)$. Exactly one endpoint of $e$
avoids $d$, and that pair extends uniquely to a partition in $\Pi_d$.
This rule gives a bijection from $\Pi_c$ to $\Pi_d$.

In row $i$ all points are within two collinearity steps of $x$.

* In its own column, a different partition can be reached via a different
  row and the third partition.
* In the other columns, the four edges incident with $e$ are at one step
  and the other eight at two. To check the count, the four incident edges
  each have two continuations at their far endpoints. No two continuations
  coincide, since the Petersen graph has no triangle or four-cycle.
  No continuation can have the same omitted element as $e$, since two
  different pairings of the same four elements form an induced matching
  in the Petersen graph.

In any other row $k$ the three points of column $c$ are again within
two steps. For each $d\ne c$, the only point in row $k$, column $d$
that needs more than two steps is $(k,d,f_d(e))$. A two-step route would
have to use one horizontal and one vertical move, and the bijection
above excludes either order for this one partition. All other partitions
in that cell can be reached by first moving to $f_d(e)$ in row $i$.
The exceptional point takes three steps, since two vertical moves can
keep the partition and change the row.

Thus there are eight points at incidence distance six from $x$.
Every line is within distance five. A vertical line includes a point
of row $i$. A horizontal line cannot consist solely of the exceptional
points, because the four Petersen edges incident with $e$, excluding
$e$ itself, contain no full three-edge star.

To count distances between lines, a line is at distance at most four
from another exactly when they meet or some point on one is collinear
with some point on the other. Otherwise the distance is six.

* Horizontal lines of the same row are within distance four, by the
  diameter-two property of the Petersen graph. Across different rows,
  lines indexed by $S,T$ are at distance six if $S=T$ or $S\cap T$ is
  empty. In the first case their partitions coincide in all common
  columns. In the second there is just one common column and their
  partitions there coincide. When $|S\cap T|=1$, a common column gives
  different partitions. This leaves four distant lines per other row.
* Every horizontal and vertical pair is within distance four. If the
  horizontal line has a point in the specified column, a vertical
  bijection either includes that point or contains a collinear point in
  another row. Otherwise, for horizontal line $(i,S)$ and column $j\in S$,
  the other endpoints of the three Petersen edges through $S$ are the
  three pairs in $J\setminus S$. These pairs belong to three distinct
  partitions in $\Pi_j$. One of the three edges therefore shares an
  endpoint with the point of the vertical line in row $i$.
* Two vertical lines in the same column meet or contain collinear points.
  For distinct columns $c,d$, transport the first bijection by $f_d$.
  The second line is distant precisely when the second bijection differs
  from this transported one at every row. There are two derangements on
  three symbols, giving two distant lines per other column.

Every line therefore has eight lines at distance six. Together with the
first three shells from the girth bound this gives the two shell sequences

$$
(1,4,8,24,28,32,8),\qquad (1,3,9,18,42,24,8).
$$

The transmissions are 412 and 411. The diameter is six and the explicit
[eight-cycle](README.md) gives the girth.

## Automorphisms

Horizontal and vertical lines are distinguishable by the number of
eight-cycles through them, respectively 12 and 18. These counts can be
verified by taking all nonreversing length-four walks from a line and
counting pairs with the same endpoint. By girth eight each pair gives
one eight-cycle. [petersen105.py](petersen105.py) performs the count.

Join lines of the same kind when they share a point. On horizontal lines
the three components are Petersen graphs, recovering the rows. On
vertical lines the five components are copies of $K_{3,3}$, recovering
the columns. An automorphism fixing all eight components setwise fixes
every horizontal line since its index $S$ is precisely the two columns
it misses. Each point is the unique intersection of its two horizontal
lines, and each vertical line is determined by its points.
Thus the indicated $S_3\times S_5$ action is the full group.

## Excluding smaller orders with one transitive degree class

By the [lower bound](LOWER_BOUND.md), only orders $7q$ for $q=11,13$
remain to be tested. The two degree classes have sizes $3q$ and $4q$.
If either is transitive, orbit-stabilizer and Cauchy's theorem give an
automorphism of prime order $q$. Such an automorphism acts freely.
Fixing any vertex would fix all its neighbors because the degree is below
$q$, and hence all vertices by connectivity.

The orbits form three point fibers and four line fibers. Index each
fiber by $\mathbb Z/q$ so that the automorphism adds one. Every edge orbit
then specifies one matching with a constant shift, as in the cyclic
construction. The quotient need not be simple. Its multiplicity matrix
has three rows of sum four and four columns of sum three.

The following finite check excludes even the existence of this one
automorphism. Run `python check_prime_lifts.py` with Python 3.9 or later.

1. Generate the matrices by taking multisets of three rows of sum four,
   checking column sums, and reducing under all column permutations
   and row sorting. This gives nine matrices.
2. Choose a spanning tree of the quotient and shift the origins of fibers
   so that all six tree shifts vanish. This leaves six shifts.
   The first remaining edge closes a fundamental cycle of length at most
   six, since the tree has seven vertices and the endpoints lie in
   opposite parts. Its shift is nonzero. A length-two cycle here would
   mean a duplicate edge if its shift were zero. Multiplying all residues
   by a unit lets us set the first shift to one.
3. List every closed quotient walk of length two, four or six with no
   immediate edge reversal, including at the join. A zero signed shift
   sum would lift to a closed nonreversing walk, giving a cycle of length
   at most six or a repeated edge. Conversely any short simple cycle
   projects to such a walk by the matching property. To enumerate all
   remaining shifts, rule out the value making each linear form zero as
   soon as its last variable is assigned.
4. Evaluate transmissions by BFS for one representative per fiber,
   stopping at the first failing incidence. The normalized unit shift
   and the spanning tree ensure connectivity.

The following counts are assignments after the short-cycle test, before
the transmission test. They count labeled choices of shifts after the
stated normalizations. They may include isomorphic graphs.

| quotient index in [the checker](check_prime_lifts.py) | $q=11$ | $q=13$ |
|---|---:|---:|
| 0 through 3 | 0 | 0 |
| 4 | 0 | 1,200 |
| 5 | 320 | 3,272 |
| 6 | 348 | 3,000 |
| 7 | 180 | 1,296 |
| 8 | 468 | 4,050 |
| total | 1,316 | 12,818 |
| passing the transmission test | 0 | 0 |

This proves the stated minimum with transitivity on at least one degree
class. At either smaller order any example would have to have more than
one orbit on each degree class.
