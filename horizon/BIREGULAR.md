# A sharp bound without prescribed degrees

**Theorem.** Suppose $G$ is a finite connected simple bipartite graph of
girth at least eight, with a cycle, and the transmissions of the endpoints
of every edge differ by one. Suppose the degree is constant on each part
and the automorphism group acts transitively on at least one of the parts.
Then $|V(G)|\ge105$. Equality occurs.

This extends the [$(4,3)$-biregular result](SYMMETRY.md) by removing the
prescribed degrees. The spectral and finite checks in
[the order bound](LOWER_BOUND.md) and [the symmetry argument](SYMMETRY.md)
are needed only for degrees four and three. Here we exclude the other
degree pairs. We retain the symmetry and biregularity assumptions.

## 1. Both degrees at least three

Since the distances to the endpoints of an edge differ by one at each
vertex, the graph has odd order. Write $d\ge e$ for the two degrees and
$P,L$ for the parts of degrees $d,e$ respectively. The degrees differ,
as equal degrees would give parts of equal size. Neither degree is one
because a cycle is present.

Without collisions up through distance three, the number of vertices
at distances one and three from a root in $P$ is
$d(1+(d-1)(e-1))$. Counting also from $L$ gives

$$
|V(G)|\ \ge\ (d+e)(1+(d-1)(e-1)).
$$

For $e\ge4$ this is at least 117. For $e=3,d\ge7$ it is at least 130.
The pair $(5,3)$ gives even order by edge counting. For $(6,3)$,
$|L|=2|P|$, and the lower bound is 99. The only smaller candidate
than 105 is 99, an odd multiple of three. At equality every opposite-part
vertex lies at distance one or three, so every same-part vertex is within
distance four. The shell sizes, starting at zero, are

$$
(1,6,12,60,20),\qquad (1,3,15,30,50).
$$

They give transmissions 290 and 323, a difference of 33.
Only $(4,3)$ remains, as treated in [the symmetry argument](SYMMETRY.md).

## 2. Connectivity facts for the remaining case

Suppose $e=2$. Suppress the vertices of degree two, obtaining a connected
$d$-regular graph $H$ with $d\ge3$. It is simple and triangle-free because
a parallel pair or a triangle would give a four- or six-cycle in $G$.
The original graph is the subdivision of every edge of $H$ once.
Transitivity on a part gives vertex transitivity or edge transitivity of
$H$. We first record two elementary cut facts.

**Edge cuts.** In either case the smallest edge cut in $H$ has size $d$.
To see this, take a smallest shore $U$ among the nonempty proper vertex sets
minimizing the number of boundary edges. Its size is at most half the
order. Two distinct automorphic images of $U$ cannot meet. Otherwise their
union is proper and their intersection nonempty. By submodularity of edge
boundary size, the intersection would also minimize the boundary,
contradicting the choice of $U$.

If $H$ is edge-transitive and $U$ contains an edge, then every edge lies
inside some such image. This is impossible for edges leaving $U$. If $U$
has no internal edge its boundary has size $d|U|$, proving the assertion.
In the vertex-transitive case the images partition the vertices and each
induces a regular graph of some degree $b$. Indeed an automorphism taking
one vertex of $U$ to another preserves $U$ setwise. The edge boundary has
size $|U|(d-b)\ge(b+1)(d-b)\ge d$.

**Vertex cuts.** A connected triangle-free vertex-transitive graph of degree
$d\ge4$ cannot be disconnected by deleting at most three vertices. Here is
a proof in the form we need. Suppose the minimum size of a vertex cut is
$k\le3$. For a set $X$ let $\partial X$ consist of vertices outside it
adjacent to $X$, and put $X^*=V(H)\setminus(X\cup\partial X)$.
Choose $X$ of smallest size with $X,X^*$ nonempty and $|\partial X|=k$.
Then $|X|\le|X^*|$, since the opposite side has the same boundary by
minimality of $k$.

Again distinct images are disjoint. Let $Y$ be an image meeting $X$.
If $X^*$ and $Y^*$ meet, apply submodularity to
$|\partial X|=|N[X]|-|X|$, where $N[X]$ is the closed neighborhood.
The intersection and union both have nonempty exterior, so the intersection
is a minimizer and $X=Y$. If the two exteriors are disjoint, then

$$
|Y^*\cap\partial X|=|Y^*|-|Y^*\cap X|
  \ \ge\ |X|-|Y^*\cap X|\ >\ |X\cap\partial Y|.
$$

The strict inequality follows from $X\cap Y\ne\varnothing$.
Every external neighbor of $X\cap Y$ belongs to
$(\partial X\setminus Y^*)\cup(X\cap\partial Y)$, which has size less
than $k$, a contradiction.

The images partition the graph, each with internal degree $b$.
There are $|X|(d-b)$ edges leaving $X$, and each of the $k$ boundary
vertices can receive at most $d-b$ of them since it belongs to another
image. Thus $|X|\le k\le3$. Minimality makes $X$ connected, since a
component would have boundary contained in $\partial X$. A singleton
has boundary $d$. An adjacent pair has boundary $2(d-1)$ since the graph
is triangle-free. A connected regular graph on three vertices is a triangle.
This exhausts the cases.

## 3. Why no transitive subdivision works

Let $F(u)$ be the transmission in $G$ of a vertex $u$ of $H$.
These values are constant if $H$ is vertex-transitive.
If $H$ is edge-transitive but fails to be vertex-transitive, it is bipartite.
Indeed the endpoints of a fixed edge have different orbits, and every
edge joins those two orbits. For bipartite $H$,

$$
F(u)=(d+2)\sum_{v\in V(H)} d_H(u,v).
$$

The original vertices contribute twice the sum. Each midpoint contributes
the sum of the distances in $H$ to its two endpoints since these differ
by one. Thus $F(u)$ is a multiple of $d+2$. Along an edge of $H$ its
change is at most two by the two-step path in $G$. Hence $F$ is constant
in this case too.

Fix an edge $uv$ of $H$ and its midpoint $m$ in $G$.
Let $Z$ be the set of vertices of $G$ equidistant from $u,v$.
The two distances differ by zero or two. Except at $m$ the distance
from $m$ is one plus the smaller of the two. Consequently

$$
T_G(m)-\frac{F(u)+F(v)}2=|Z|-2.
$$

The left side is $1$ or $-1$. The set $Z$ contains $m$ and at least
one other vertex since there is a path from $u$ to $v$ avoiding $m$
by the edge-cut fact. The distance difference on that path changes by
at most two per step and goes from $-2$ to $2$. We conclude $|Z|=3$.

Partition $V(H)$ into $A,B,C$ according as its vertices are closer to
$u$, closer to $v$, or tied. All of $C$ and the midpoint of every edge
between $A$ and $B$ belong to $Z$. For the latter assertion, across
such an edge the two endpoint distances to $u,v$ in $H$ must exchange
values differing by one. Also the midpoint $m$ is included.

In the bipartite case $C$ is empty and the tied midpoints correspond
exactly to the edges between $A,B$. The edge-cut fact forces $d\le3$.
In the remaining case $H$ is vertex-transitive. If $d\ge4$, remove $C$
and the endpoint in $A$ of each edge between $A$ and $B$. This uses at most
three vertices. At least one vertex remains on each side since $A$ contains
$u$ and all its $d-1$ neighbors other than $v$, by triangle-freeness.
The resulting disconnection violates the vertex-cut fact.

It remains to exclude $d=3$. Put $|V(H)|=2s$, so $|V(G)|=5s$ and
$s$ is odd. The transmissions within $H$ itself are constant, either by
vertex transitivity or by the bipartite formula for $F$. Hence
$|A|=|B|$. Since $|Z|=3$ and $m\in Z$, the even number $|C|$ is zero
or two.

* If $C$ is empty the edges between $A,B$ give a cut of size three
  with equal shores, containing $uv$.
* If $|C|=2$, the only tied midpoint is $m$. Thus $uv$ is the only edge
  between $A$ and $B$ and the two tied vertices are nonadjacent. Each has
  a neighbor on each side, by following shortest paths to $u,v$.
  The number of edges from $A$ to $C$ is odd since $|A|=s-1$ is even
  and exactly one edge goes from $A$ to $B$. It is between two and four,
  so it is three. Assign each tied vertex to the side with two of its
  neighbors. This assigns them to opposite sides, again producing a cut
  of size three with equal shores containing $uv$.

Every edge would therefore lie in a balanced minimum cut of size three.
Two different such cuts would have four nonempty intersections of shores.
Each intersection has edge boundary at least three. The sum of the four
boundary sizes is at most twelve, since every edge between distinct
intersections belongs to at least one of the two cuts. Thus all four
boundaries have size three. A shore of one original cut is the disjoint
union of two of the intersections, so its edge boundary has even size,
a contradiction. There can be only one such cut, which cannot contain
every edge of a simple cubic graph. This proves the claim.

The [105-vertex example](README.md) has the required transitive action
by its [Petersen graph description](SYMMETRY.md), completing the proof.
