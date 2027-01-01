# The seven auxiliary graph cases

This is the second half of the [one-part order proof](ONE_PART.md).
The [checker](check_configurations.py) uses Python 3.9 or later and
no external data. This part takes as input only the seven profiles
listed here.

## 1. Setup

In each remaining multiset $D$ a size $k$ occurs twice.
Take the lines of size $k$ as vertices of a graph $H$. Each point
is one edge joining the two such lines on it. The graph $H$ is
simple, triangle-free and $k$-regular. The other lines, of size $m$,
are induced matchings of $H$. Indeed two edges in one such line
sharing a vertex or joined by another edge would give a four- or
six-cycle in the incidence graph. Conversely the incidence graph
is specified by the stars of $H$ and the list of matchings.

| $D$ | $a=\lvert E(H)\rvert$ | $k$ | $\lvert V(H)\rvert$ | $m$ | matchings per edge |
|---|---:|---:|---:|---:|---:|
| 3,4,4 | 42 | 4 | 21 | 3 | 1 |
| 3,3,4,4 | 42 | 4 | 21 | 3 | 2 |
| 4,4,5 | 50 | 4 | 25 | 5 | 1 |
| 3,4,4 | 54 | 4 | 27 | 3 | 1 |
| 4,5,5 | 60 | 5 | 24 | 4 | 1 |
| 3,3,4 | 36 | 3 | 24 | 4 | 1 |
| 3,3,6 | 54 | 3 | 36 | 6 | 1 |

The point-transitive group acts faithfully on $H$ and transitively
on its edges, preserving the system of matchings. Indeed an edge of
$H$ determines its point, and a line is determined by its points.
With one matching per edge these matchings form a partition. Call its
parts colors. All components of $H$ are isomorphic. The stabilizer of
any component acts transitively on its edges and preserves the partition
restricted to it.

We repeatedly apply the following observations.

* A connected component has at least $2k$ vertices, by disjointness of
  the neighborhoods of adjacent vertices.
* For a transitive action on $p^s$ objects, a Sylow $p$-subgroup is
  transitive. Indeed the stabilizer of a point in the full action has
  index $p^s$, so its intersection with the Sylow subgroup has index
  at least $p^s$ in that subgroup.
* On a regular group orbit identify the objects with the group $Q$
  acting by left multiplication. An invariant partition has blocks
  the left cosets of a subgroup. In fact the block of the identity
  is exactly its setwise stabilizer.

**Group tables.** The only tables used have orders 9, 25 and 27.
At prime-square order the group is abelian by the center argument
and is cyclic or elementary abelian. At order 27 the abelian lists
come from the partitions of three. A nonabelian group has center of
order three and elementary abelian quotient of order nine. If an
element $x$ has order nine, it generates a normal subgroup. A generator
$y$ modulo this subgroup can be chosen to conjugate $x$ to $x^4$,
inverting $y$ if necessary. Since $y^3\in\langle x^3\rangle$ and
$(x^t y)^3=x^{3t}y^3$, one can take $y^3=1$. This gives the indicated
semidirect product. Otherwise take two lifts of a basis of the central
quotient. Their commutator generates the center and all three generators
have order three. Ordering the generators gives the multiplication

$$
(a,b,c)(x,y,z)=(a+x,b+y,c+z+ay)
$$

over the residues modulo three. This accounts for all five tables.

## 2. The quartic graphs

All three orders 21, 25 and 27 are odd, so $H$ is vertex-transitive.
Otherwise the endpoints of any edge would be in distinct orbits, giving
a regular bipartite graph of odd order. Also $H$ is connected.
The component size divides the order and is at least eight, leaving
only a possible size nine to exclude. A triangle-free 4-regular graph
on nine vertices would have a shortest odd cycle of length $s\ge5$.
Each external vertex has at most two neighbors on it, since three or
more would delimit an odd gap of length at most $s-4$, giving a
shorter odd cycle. The cycle has no chord, so counting incidences
with its vertices gives $4s\le18$, impossible.

### 21 vertices

There is an automorphism of order seven by Cauchy's theorem.
It acts freely, since every degree in the incidence graph is smaller.
Label the three vertex orbits of $H$ by residues modulo seven.
Each internal edge orbit uses a shift up to sign in $\{1,2,3\}$.
Let $l_i$ count the internal orbits on the $i$-th vertex orbit,
and sort these counts by relabeling. There are at most two on each.
Between orbits $i,j$ there must be
$2-l_i-l_j+l_h$ matching orbits, with $h$ the remaining index,
by solving the three degree equations. Assign distinct shifts among
the seven residues on each pair. On two nonempty pairs forming a tree,
one shift per pair can be set to zero by changing origins.

For every edge-transitive graph in this finite list the automorphism
group has order 84 and exactly two elements of order three. The
checker lists all automorphisms by assigning vertex images in sequence,
requiring distinct images and preserving adjacency and nonadjacency
to all vertices assigned so far. It tests the orbit of one edge and
verifies both group counts.

The subgroup giving point transitivity has order 42 or 84. For any
orbit of three-point lines every point is on one or two lines of
that orbit, so its size is 14 or 28. Its line stabilizer therefore
has order divisible by three. The unique subgroup of order three of
$\operatorname{Aut}(H)$ fixes every such line setwise. It acts freely
on the edges since the full edge stabilizer has order two.
The lines must consequently be its edge orbits.
This forbids two three-point lines through one point. In the
one-line case the checker tests this unique partition directly.

### 25 and 27 vertices

Let $n=p^s$ be the order, for $p=5,3$ respectively. A Sylow
$p$-subgroup $Q$ is transitive on vertices. Each of its edge orbits
has size divisible by $n$, since its incidences are uniform at the
$n$ vertices and $n$ is odd. Thus there are two edge orbits of size
$n$, each with two incidences per vertex. The stabilizer of a vertex
in $Q$ fixes both pairs of incident edges pointwise, as $p$ is odd.
By connectivity it is trivial, so $|Q|=n$.

The edges are therefore $\{g,gx\}$ and $\{g,gy\}$ for all $g\in Q$,
where $x,y$ represent distinct inverse pairs of nonidentity elements.
The checker runs through all such choices using the tables above.
Each color has $p$ edges. There are $2n/p<n$ colors, so the stabilizer
in $Q$ of any color has order at least $p$. It is free on edges, hence
has order exactly $p$ and is transitive on that color. Thus each
color lies in just one of the two edge orbits. Within each orbit the
colors are left cosets of a subgroup of order $p$. All subgroups are
tried independently on the two orbits.

## 3. Quintic graphs on 24 vertices

Take an automorphism of order five by Cauchy's theorem. It fixes no
point of the incidence graph. A fixed point would force its three
lines fixed and then all their points fixed, since each line has at
most four other points. Connectivity propagates this to the whole
graph. In particular there is no fixed edge of $H$ and no fixed color,
as a color has only four edges.

We use a simple observation about twins, vertices with identical
neighborhoods. In a connected edge-transitive regular graph of prime
degree $k$, twins would force a component $K_{k,k}$. Indeed all
vertices in the orbit of one twin have equal-sized twin classes.
In a vertex-transitive graph each neighborhood is a union of such
classes. With two vertex orbits take the neighborhood of a vertex of
the opposite orbit to obtain the same conclusion. The class size
therefore divides $k$ and equals $k$ if nontrivial. This already
accounts for all neighbors on both sides. In our case ten does not
divide 24.

The fixed vertices of $H$ have disjoint neighborhoods, since each
neighborhood is one free five-element orbit and there are no twins.
They are independent as no edge is fixed. Their count is congruent
to four modulo five and at most $24/6$, so there are four, and the
remaining vertices form their four disjoint neighborhoods. No edge
is internal to a neighborhood by triangle-freeness.

Between neighborhoods all edges are constant-shift matchings on
five residues. The six multiplicities have equal values on opposite
pairs of a four-element set, since all four sums are four. Thus the
three values may be sorted as $a'\ge b'\ge c'\ge0$ with sum four.
The checker takes all sets of distinct shifts, putting one zero on
each pair of a spanning forest by changing the origins.

The sixty edges form twelve free orbits. A color cannot contain
two edges in one orbit, since then two of its distinct translates
would overlap. List induced four-edge matchings on distinct orbits,
normalizing the edge in the first occupied orbit to position zero.
Select representatives covering each of the twelve orbits exactly
once, and include all five translates of each.

## 4. Cubic graphs on 24 or 36 vertices

Let $v$ be the order of a connected component. It is even, at least
six, and divides the order of $H$. The possible values are
$6,8,12,18,24,36$. Edge transitivity implies all nonempty intersections
of colors with components have the same size. Each such intersection
is itself an induced matching.

### Components of order six

A component is $K_{3,3}$, whose induced matchings have size at most
one. Thus there are $m=4$ or $6$ components, called rows, and each
of the nine colors occurs once per row. A point is specified by
its row and color and a line is either a star in its row or a color.

Fix a color $c$. In each row exactly four other colors are adjacent
to it, meaning that their edges share an endpoint with its edge.
Let $U$ be the union of these sets of four. The color line $c$ has
every star within distance four, because in $K_{3,3}$ every edge
is incident with a star or adjacent to one of its edges. Every
point is within five. All other colors are within six, and the ones
at distance six are precisely those outside $U$ and different from
$c$. Put $Y=8-|U|\le4$.

As in [the shell computation](ONE_PART.md), first count all distances
beyond the third shell as four or five according to parity. Write
$2Q\ge0$ for the correction at a point and $2Y$ for the correction
at its color. The base difference is 7 for $m=4$ and 21 for $m=6$.
The latter is impossible since $Y\le4$. For $m=4$ we need
$Y\ge3+Q$, so $|U|\le5$ and $Q\le1$.

Yet from the given point in color $c$, every other row has at least
three points at distance at least six. Indeed reaching a different
color in a different row in two steps of the point graph requires
one color move and one move in a row, so the color must lie in $U$.
Each such distant point adds at least two to the transmission
correction. This contradicts $Q\le1$.

### Components of order eight

There must be three components. Each color has size four, so it must
use two points in each of two components. Use of four in one component
would disconnect the incidence graph, since this intersection size
is constant.

A component is a cube. Here is a short verification. For an edge
$uv$ the two other neighbors of $u$ and those of $v$ form disjoint
pairs $A,B$. Let $t$ count edges between $A,B$, the number of
four-cycles through $uv$. The last two vertices are adjacent or
not, indicated by $\epsilon$. Counting edges from $A\cup B$ to these
last two vertices gives $8-2t=6-2\epsilon$, so $t=1+\epsilon$.
It is constant by edge transitivity and cannot be one, since three
edges at a vertex together count each square there twice. Thus
$t=2$. Each pair of edges at a vertex lies in exactly one square,
by solving the three sums of two pair counts. At a fixed vertex the
three opposite corners of these squares are distinct, since a
coincidence would give twins, excluded as in Section 3. Any two
of them share a neighbor and cannot be adjacent. The last vertex
must be joined to all three, giving the cube.

In a cube an edge has a unique partner in an induced two-edge
matching, the antipodal edge. Identifying antipodal vertex pairs
gives $K_4$ with these six pairs as its six edges. Each component
shares three colors with each other component, by the three equations
saying that the two shared counts sum to six. The component stabilizer
would therefore act transitively on the edges of $K_4$ preserving
a split into two triples, possibly interchanging the triples.
The split is either a star and a triangle, which cannot be
interchanged, or two paths of length three, whose middle edges
are distinguished. Neither action is transitive.

### The other four component orders

Take the stabilizer of one component in the group acting on the
incidence graph, and its image on the component. In this image the
stabilizer of an edge has order a power of two. An element of odd
prime order fixing the edge would fix its endpoints and then both
remaining neighbors of each, propagating by connectivity. A Sylow
3-subgroup $Q$ of the image thus acts freely on edges. Its order
$n$ is the 3-part of the number of edges, and each edge orbit has
size $n$. Vertex stabilizers have order one or three, by their
action on the three incident edges and the trivial edge stabilizers
in $Q$.

Call a vertex orbit regular if its size is $n$, and short if its
size is $n/3$. A short orbit uses all incidences on one side of a
single edge orbit, by transitivity of its vertex stabilizers on
incident edges. Two short orbits joined to one another would form
an entire connected component with a single edge orbit. An edge
orbit cannot lie inside one short orbit, by the incidence count.

| $v$ | $n$ | edge orbits | regular vertex orbits | short vertex orbits |
|---:|---:|---:|---:|---:|
| 12 | 9 | 2 | 1 | 1 |
| 18 | 27 | 1 | 0 | 2 |
| 24 | 9 | 4 | 2 | 2 |
| 36 | 27 | 2 | 1 | 1 |

These counts follow by writing $v$ as a sum of the two orbit sizes,
with at most one short orbit per edge orbit when there are at least
two edge orbits.

The following list specifies all the component constructions in the
checker. A regular orbit is indexed by $g\in Q$. A short orbit
attached to a regular one receives edges $g\sim gK$ for a subgroup
$K$ of order three, since the endpoint map is equivariant. Between
two regular orbits an edge orbit is $g\sim gs$, with the option
$s=1$ for one join by choosing origins. An internal edge orbit is
also $g\sim gs$, now with $s\ne1$ and both endpoints in the same
orbit. Each formula uses the full group under left multiplication.

* For $v=12,36$ there is one attachment and one internal edge orbit.
  No connected simple triangle-free instance passes the necessary
  edge invariants in Section 5.
* For $v=24$ the two attachments go either to different regular
  orbits or to the same one. In the first case there are two joins
  between the regular orbits. In the second there is one join and
  one internal edge orbit on the regular orbit with no attachment.
  These follow from degree three and connectivity.

  There are nine colors of size four. A color stabilizer in $Q$
  is trivial, since it acts freely on its four edges. Thus the
  nine colors form one orbit and a representative uses one edge
  from each of the four regular edge orbits. Normalize the first
  edge to the identity and try the $9^3$ choices for the others.
  Keep induced matchings and take all translates.
* For $v=18$ there is a single edge orbit. Label edges by $g\in Q$.
  The endpoints are $gK,gL$ in two separate sets of cosets for
  distinct order-three subgroups. Equal subgroups would give
  parallel edges. Swapping the two sets permits unordered pairs.

  There are two components. Each color contains three edges of
  each, since equal nonzero intersection sizes and connectivity
  exclude colors supported in only one component. The nine local
  triples on each component form an invariant partition of a
  regular orbit. Try all order-three subgroups for this coset
  partition and test the induced matching condition.

### Matching the two 18-vertex components

We give the alignment argument explicitly, since the two projections
of a subgroup acting on the components need not act faithfully on
the nine colors.

Let $B$ be the subgroup preserving both components, of index two in
the given group, and $S$ a Sylow 3-subgroup of $B$. Its projection
to either component is a Sylow 3-subgroup of the corresponding image
of $B$, by taking indices under the quotient map. Hence both
projections act regularly on their 27 edges. There is an element
swapping components and normalizing $S$. In fact any swap conjugates
$S$ to a Sylow subgroup of $B$ and one can compose it with a member
of $B$ to bring that subgroup back.

Using such a swap to identify the two components makes their edge
actions and their local partitions identical as sets. Let $P_0$ be
the resulting permutation group induced on the nine local triples
by either projection of $S$. The alignment $p$ joining triples on
the two components into colors must normalize $P_0$. Indeed an
element of $S$ inducing permutations $\sigma,\tau$ on the two
partitions satisfies $p\sigma=\tau p$, and both images equal $P_0$.
One can compose the identification with a translation to assume
$p(0)=0$ since $P_0$ is transitive.

The checker finds two elements of $P_0$ acting transitively together,
then tries every ordered pair of elements of $P_0$ as their conjugates.
From $p(0)=0$ and the two conjugation equations, propagation determines
at most one permutation. The checker stops with an error if the
initial pair cannot be found. It tests every resulting bijection,
which suffices even if the pair generates a proper transitive subgroup.

## 5. Counts and checks

The checker first filters for a simple triangle-free graph and requires
connectivity in cases where it has been proved. To test necessary
edge invariants, root $H$ at the two endpoints of an edge and compute
distances to the nearer endpoint in its component. Compare the multiset
of vertex distances, the multiset of unordered distance pairs on edges,
and the number of four-cycles through the root edge. All must be
independent of the root edge.

The entries count labeled choices with the normalizations above.
Isomorphic choices are allowed. The middle count includes the necessary
edge invariants. The final column counts complete incidence systems
tested by BFS, except for the first row where it counts the
edge-transitive graphs subjected to the unique-subgroup test.

| degree | component or graph order | lists generated | after filters | final tests |
|---:|---:|---:|---:|---:|
| 4 | 21 | 1,584 | 30 | 12 |
| 4 | 25 | 132 | 65 | 245 |
| 4 | 27 | 390 | 72 | 495 |
| 5 | 24 | 1,716 | 32 | 18,672 |
| 3 | 12 | 40 | 0 | 0 |
| 3 | 18 | 168 | 54 | 14,256 |
| 3 | 24 | 272 | 48 | 1,488 |
| 3 | 36 | 910 | 0 | 0 |

For each incidence system the checker runs breadth-first searches
and requires connectivity, a common point transmission and a
difference of one in absolute value at every line from this common
value. It stops at the first failed requirement or raises an error
on a surviving graph. There are no survivors. This disposes of all
seven profiles and finishes the [one-part theorem](ONE_PART.md).
