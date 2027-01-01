# The degree-two obstruction without symmetry

A graph is **stepwise** here if adjacent vertices have transmissions
differing by one, where transmission is the sum of distances from the
vertex. We prove two facts.

1. In a finite connected simple stepwise graph with a cycle and girth at
   least six, every vertex of degree two has transmission one **above**
   both its neighbors. In particular no two such vertices are adjacent.
2. In such a graph **neither part** can consist entirely of vertices
   of degree two. Equivalently, subdividing every edge of any connected
   simple graph with a cycle once cannot give a stepwise graph.
   The degrees in the original graph can vary.

**Corollary.** Every finite connected simple biregular stepwise graph
with a cycle and girth at least eight has order at least **77**.
If its order is below 105 then its degrees must be four and three and
its order must be 77 or 91. No transitivity assumption is needed.
Indeed the degree-two case is ruled out here, and the count in
[Section 1 of the biregular argument](BIREGULAR.md) and the
[order bound for degrees four and three](LOWER_BOUND.md) handle the
others. The [105-vertex graph](README.md) is still an upper bound.

## 1. A degree-two vertex is a strict local maximum

Let $G$ be as in the first claim. Its order $N$ is odd, and it is
bipartite and has no bridges, by the argument in
[the basic facts](ONE_PART.md), which applies equally at girth six.
At any edge the two numbers of vertices closer to its two ends are
$(N\pm1)/2$.

Let $m$ have neighbors $u,v$ and let $Z$ be the vertices at equal
distance from $u,v$. The distances to $u,v$ differ by zero or two.
The distance to $m$ from any vertex other than $m$ is one plus the
smaller of those distances. Therefore

$$
T(m)-\frac{T(u)+T(v)}2=|Z|-2.
$$

A path from $u$ to $v$ avoiding $m$ contains a tied vertex, since
the difference of distances changes by at most two at each step.
Thus $2\le |Z|\le3$. It suffices to exclude $Z=\{m,t\}$.

Suppose so and let $A,B$ be the sets closer to $u,v$ respectively.
The sets are connected, since shortest paths to the preferred endpoint
remain on the same side. No edge goes from $A$ to $B$, as this would
change the distance difference by four. The sizes of $A,B$ are
$(N-1)/2$ and $(N-3)/2$ in some order. In fact $T(u),T(v)$ differ
by two and their difference is twice the signed difference in sizes.

Write $r=d(m,t)$. On any edge inside $A$ the distances to $m$ and $t$
must change in opposite directions. Otherwise every vertex outside
$A$ would prefer the same endpoint, since all paths to the exterior
pass through $m$ or $t$. Including that endpoint itself gives at least
$(N+3)/2$ vertices on one side of an edge, a contradiction. By
bipartiteness the two changes are thus $+1,-1$ in some order.
The same holds inside $B$. Since $t$ is tied, both $u,v$ have distance
$r-1$ from it. Connectivity on each side now gives

$$
d(x,m)+d(x,t)=r\qquad\text{for every }x.
$$

Call $d(x,m)$ its layer. Choose shortest $m,t$ paths
$x_0,\ldots,x_r$ and $y_0,\ldots,y_r$ through $A$ and $B$
respectively. For an interior vertex $z$ of $A$ at layer $j$,

$$
d(z,x_i)\ge |j-i|,\qquad d(z,y_{r-i})=r-|j-i|.
$$

The second equality follows by routing through $m$ or $t$.
The reversed roles give the same sum bound for $B$, and $m,t$ give
equality. Hence

$$
T(x_i)+T(y_{r-i})\ge Nr.
$$

Equality holds whenever layer $i$ on $A$ and layer $r-i$ on $B$
are both singletons. Indeed each interior vertex lies on a shortest
$m,t$ path, which must pass through the respective singleton.
Equality also holds for $i=0$.

Take the first $i$ from 1 through $r-1$ where either layer has
more than one vertex. The preceding equality and stepwise property
give $T(x_i)+T(y_{r-i})\le Nr+2$. Suppose the split occurs on $A$,
the other case following by reversing the paths and interchanging
the sides. Let $z\ne x_i$ be in layer $i$ of $A$. It shares the
predecessor $x_{i-1}$ with $x_i$, so its distance to $x_i$ is two
instead of zero. Its successor on a shortest path to $t$ cannot
be adjacent to $x_i$, since that would give a four-cycle with their
common predecessor. In particular the successor is different from
$t$. Its distance to $x_i$ is at least three instead of one. These
two vertices alone give a combined excess of at least four over $Nr$,
which is impossible.

Every layer on both sides must therefore be a singleton. This gives
$N=2r$, a contradiction. We conclude $|Z|=3$ and
$T(m)=T(u)+1=T(v)+1$.

## 2. Consequences for a full subdivision

If one part consists entirely of vertices of degree two, suppress
those vertices to obtain a graph $H$. It is simple, since there are no
four-cycles in $G$. Conversely subdividing every edge of a simple graph
once gives girth at least six whenever a cycle is present.
By Section 1 and absence of bridges, $H$ has minimum degree at least
three. It has no bridges. All original vertices have a common
transmission in $G$, since the two endpoints of each original edge
have equal transmission there.

Fix an edge $e=uv$ of $H$. In this section use distances in $H$
when comparing original vertices. Subdivision doubles them, so
comparisons are unchanged. Write $C_e$ for the originals equidistant
from $u,v$. The tied vertices in $G$ number exactly three, including
the midpoint of $e$. In particular $|C_e|\le2$.

The midpoint of an edge whose endpoints strictly prefer different
ends of $e$ is tied, since the two distances of its endpoints exchange
values differing by one. A midpoint internal to a strict side prefers
that side. If $z\in C_e$ has distances $(h,h)$, a neighbor $x$ of $z$
cannot also be tied, for then $z,x$ and their midpoint would give three
ties in addition to the midpoint of $e$. Thus $x$ has distances
$(h-1,h)$ or $(h,h+1)$, or the reversed pairs. Call the first case
**inward** and the second **outward**, allowing the reversals. The
midpoint of $zx$ is tied precisely in the outward case.

## 3. Ruling out odd cycles in the original graph

Suppose $H$ has a shortest odd cycle of length $g=2h+1$. Use cyclic
indices modulo $g$ and write its vertices as $v_i$. Each arc of
length at most $h$ is a shortest path. A shorter path, together with
one of the two arcs joining its endpoints, would give a shorter odd
closed walk and hence a shorter odd cycle. In particular the cycle
has no chord. Write

$$
e_i=v_{i+h}v_{i+h+1},\qquad t_i=|C_{e_i}|\in\{1,2\}.
$$

Here $v_i$ is opposite $e_i$ and is one of its tied original vertices.

Mark an index $i$ if $e_i$ lies on an even cycle of length less
than $g$. Then $t_i=1$, and all neighbors of $v_i$ are inward for
$e_i$. Indeed on this even cycle there cannot be a tied vertex. Its
equal distances to the ends of $e_i$ would be at most half the even
length minus one, giving a shorter odd closed walk via $e_i$.
Going around the other way between the ends gives another edge
crossing the strict sides. Its tied midpoint, that of $e_i$ and
$v_i$ exhaust all three ties. In particular an outward midpoint at
$v_i$ is impossible.

We now relate adjacent indices. Fix any $i$ and choose a neighbor $x$
of $v_i$ outside the cycle, possible by minimum degree three. First
suppose $x$ prefers $u=v_{i+h}$ to $v_{i+h+1}$. This is the positive
direction around the cycle from $v_i$ to $u$ in $h$ steps.

* If $x$ is inward, then a shortest path from $v_i$ to $u$ can
  start with $x$. Replace the positive arc to $u$ by that path and
  keep the rest of the cycle. This gives an odd closed walk of
  length $g$, necessarily a simple shortest odd cycle. Now $x$ is
  opposite $e_{i+1}$, so $t_{i+1}=2$. Also the replaced and replacing
  arcs start differently and first meet again at the same distance
  $j$ from $v_i$, where $2\le j\le h$. Their initial segments form
  an even cycle of length $2j<g$ containing the first two edges of
  the replaced arc. Thus $i+h+1$ and $i+h+2$ are marked.
* If $x$ is outward, its distance to $u$ is $h$. Join $v_i$ to $x$,
  take a shortest path from $x$ to $u$, and return on the original
  length-$h$ arc. Again this is a shortest odd cycle. Now $x$ is
  opposite $e_{i-1}=v_{i+h-1}v_{i+h}$, so $t_{i-1}=2$.

For the negative direction the inward case gives $t_{i-1}=2$
and marks $i+h$ and $i+h-1$. The outward case gives $t_{i+1}=2$.

Consequently **every** index has a neighboring index with value two.
In particular two indices at cyclic separation two cannot both have
value one. Also any index of value two can have only inward neighbors
at its opposite vertex, since its two tied original vertices and its
midpoint exhaust the ties. Thus some inward case must occur and
there must be two consecutive marked indices.

Call them $i,i+1$. Both have value one and force inward cases.
At $i$ the positive direction would imply $t_{i+1}=2$, so the
negative direction applies and marks $i+h$. At $i+1$ the positive
direction is forced and marks $i+h+2$. These two marked indices
have separation two, a contradiction. Hence $H$ is bipartite.

## 4. Equal-weight cuts

For every edge $e=uv$ of the bipartite graph $H$ there are no tied
originals. The three tied midpoints correspond exactly to three edges
crossing between the two strict sides, including $e$. The two strict
sides in $G$ have the same size, by equal transmissions of $u,v$
and the fact that every nonzero distance difference in $G$ is two
in absolute value. Each side counts the vertices of the shore in $H$
and its internal edges. Thus each of these cuts balances the positive
vertex weights

$$
w(x)=2+\deg_H(x).
$$

Indeed the weight of a shore is twice that count plus three.
Every edge lies in a cut of size three balancing the same weights.

The minimum cut is two or three, since $H$ is bridgeless.
For minimum three, any two distinct balanced cuts of size three
cross, giving four nonempty corners with total boundary size at most twelve.
Each corner must then have boundary three. A shore is the union of
two adjacent corners and would have even boundary, a contradiction.
One cut cannot contain every edge.

Suppose the minimum is two. Choose a shore $U$ of least weight
among cuts of size two. It has at most half the total weight,
contains at least two vertices and contains an edge by minimum
degree three. For any edge internal to $U$, take a balanced cut
of size three containing it. This splits both $U$ and its complement.
The two corners inside $U$ have boundary at least three by minimality
of $U$. The other two have boundary at least two. The sum is at
most $2(2+3)=10$, so these lower bounds are exact. Moreover no edge
crosses both cuts, since such an edge would be counted twice in
the upper bound.

There are consequently $(3+3-2)/2=2$ edges of the chosen cut inside
$U$, with one original boundary edge leaving each of its two corners.
In particular the two boundary edges of $U$ have distinct endpoints
$s,t$ in $U$, and **every** internal edge lies in a two-edge cut of
$H[U]$ separating $s$ and $t$. There is no smaller such cut. A
partition separating them with at most one internal crossing edge
would give a smaller shore of boundary at most two in $H$.

By the edge form of Menger's theorem there are two edge-disjoint
$s,t$ paths inside $U$. Take them simple and orient them from $s$
to $t$. They use every edge of $H[U]$, since every edge lies in
a separating cut of size two and each path must cross that cut once.
Every vertex other than $s,t$ has degree at least three inside $U$,
so it must lie on both paths.

The two paths must visit these vertices in the same order. If one
visits $x$ before $y$ and the other $y$ before $x$, take any edge
of the first path from $x$ to $y$. Its separating cut of size two
places $x$ on the $s$ side and $y$ on the $t$ side. The other path
would have to cross more than once. Hence the paths traverse exactly
the same vertex sequence, impossible for edge-disjoint paths in a
simple graph. This proves the second claim.

## Why the girth restriction matters

For even $n ≥ 6$, add a vertex adjacent to vertices 0 and 2 of a cycle
of order $n$ in cyclic order. The added vertex is a twin of vertex 1.
Each old transmission increases by the distance to vertex 1, except
at vertex 1 itself, where it increases by two. Along the cycle these
increments differ by one at every edge, and the new vertex has the
same transmission as vertex 1. Yet vertex 3 has degree two and lower
transmission than vertex 4. The new graph has girth four.
