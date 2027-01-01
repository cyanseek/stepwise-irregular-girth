# A degree-two vertex forces at least 61 vertices

**Further result.** A [general obstruction](MINIMUM_DEGREE.md) now excludes all degree-two vertices under these assumptions, even at girth six. The independent cut argument below is included for its intermediate inequalities.

**Theorem.** Let $G$ be a finite connected simple graph with a cycle,
girth at least eight and transmission difference one on every edge.
If any vertex has degree two then $|V(G)|\ge61$. This includes all
subcubic examples, since a cubic bipartite graph has even order.

The key is a three-edge cut in the graph obtained by suppressing
vertices of degree two. Even when the other vertices have unrestricted
degrees, each suppressed edge lies in such a cut or in a cut of size
two. The cut almost bisects a fixed weight.

## 1. A cut from a pair of ties

Write $N=|V(G)|$. By the [basic facts](ONE_PART.md), $G$ is bipartite
and bridgeless, and $N$ is odd. By [separation](SEPARATION.md), the
vertices of degree two are at pairwise distance at least three.
Suppress them to obtain a connected bridgeless simple graph $H$ of
minimum degree at least three. The edges arising from suppression
form a nonempty matching $M$. A cycle of length $j$ in $H$ corresponds
to a cycle in $G$ of length at most $j+\lfloor j/2\rfloor$. Thus
$H$ has girth at least six. Removing $M$ leaves a bipartite graph of
girth at least eight, as it is a subgraph of $G$.

Give each vertex of $H$ weight one plus another half if incident to
$M$. The total weight is $N$. We claim that **every** $e\in M$ lies
in a cut of $H$ of size two or three with both shores of weight at
least $N/2-2$ and each containing at least two vertices.

Let $m$ be the midpoint of $e=uv$ in $G$. By the
[degree-two lemma](SUBDIVISIONS.md), the vertices equidistant from
$u,v$ are precisely $m$ and two others $p,q$. The strict sides
$A,B$ preferring $u,v$ respectively each have size $s=(N-3)/2$.
There are no edges between $A$ and $B$, since the difference of the
two distances would jump from $-2$ to $2$.

### At least one strict side has at most three edges leaving it

Suppose $p$ has two neighbors $y,y'$ in $A$. Write
$h=d(p,u)=d(p,v)$. Every neighbor of $p$ in $A$ has distances
$h-1,h+1$ to $u,v$. Here $h\ge2$ since a second common neighbor of
$u,v$ is impossible.

On the edge $py$, both $y'$ and its next vertex toward $u$ prefer
$p$. Indeed that next vertex has distance two from $p$ and cannot
be adjacent to $y$ by girth. These are two lost votes in $A$.
Even including $m,q$, the number of votes for $y$ from outside $B$
is at most $s$. Since at least $s+1$ vertices must prefer $y$,
some $z\in B$ has a shortest path from $p$ starting through $y$.

Such a path cannot use $m$. Its length via $m$ would be at least
$h+2+d(v,z)$, whereas the route via $v$ takes $h+d(v,z)$. It must
therefore pass through $q$ to enter $B$. In particular $p,q$ are
nonadjacent, $y$ is one step closer to $q$ than $p$ is, and some
neighbor of $q$ in $B$ is one step farther from $p$ than $q$ is.

The same reasoning works for every choice of $y$ and with the
roles of the ties or of the strict sides exchanged. Thus $q$ can
have only one neighbor in $B$, since two would both have to be
closer to $p$. Moreover $p$ cannot have two neighbors in $B$
as well. Otherwise $q$ would also have just one neighbor in $A$,
farther from $p$, leaving $q$ no neighbor toward $p$.
Here $q$ is not adjacent to $m$, which has only neighbors $u,v$.

Consequently whenever either tie has two neighbors in one strict
side, both ties have at most one neighbor each in the other. If no
such pair of neighbors exists, either strict side works. We may
take $B$ to have at most three edges leaving it, including $vm$.

### Suppression and weights

Use $B\cap V(H)$ and its complement as the shores in $H$.
Each crossing edge corresponds to a path in $G$ using an edge
leaving $B$, and these paths are edge-disjoint. The cut contains
$e$ and has size two or three by bridgelessness. Both shores contain
at least three vertices, since the two endpoints of $e$ each have
at least two further neighbors in their strict side, of degree at
least three by separation.

For the weight bound, each suppressed midpoint gives half its mass
to each endpoint in $H$. The midpoint $m$ contributes one half to
each shore. A strict midpoint has both endpoints in its own strict
side or one there and one tied. Indeed edges do not join opposite
strict sides and two tied endpoints give a tied midpoint. There
are at most two strict midpoints incident to a tied vertex because
$M$ is a matching. The weight of each shore is therefore at least
$s+1/2-2/2=N/2-2$, as claimed.

## 2. Counting with missing incidences

Let $K$ have $n$ vertices, $m'$ edges and degrees $d_v$. Put
$b=\sum_v(3-d_v)_+$, $t=\sum_v(d_v-3)_+$, so $2m'=3n-b+t$.
If $K$ is induced by a shore of an edge cut of $H$, then $b$ is
at most the size of that cut. Put

$$
P=2\sum_{uv\in E(K)}(d_u-1)(d_v-1).
$$

This counts oriented paths of length three in the girths used below.
Writing $r_v=(3-d_v)_+$ and $t_v=(d_v-3)_+$, expand
$d_v-1=(2-r_v)+t_v$ on the edges. The products of the first terms
give at least $8m'-4\sum_v d_v r_v\ge8m'-8b$ in $P$.
The mixed terms give at least $(16-2b)t$, since at each vertex of
degree at least four the neighboring first terms sum to at least
$8-b$. The remaining terms are nonnegative. Thus

$$
P\ge 8m'-8b+(16-2b)t,\qquad
\sum_v d_v^2\ge9n-5b+7t.
$$

For girth at least six, the two ends of each edge and the vertices
reached by up to two further steps on their respective sides are
distinct. Summing these edge-rooted tree counts gives
$m'n\ge\sum_v d_v^2+P$. The endpoints and their other neighbors
contribute $d_u+d_v$ for edge $uv$. The second steps give $P$ after
summation, by counting paths of length three according to their
central edge. For $b\le3$ this implies

$$
3n^2-(42+b)n+34b+(n-22)t\ge0,
$$

where we dropped the nonnegative mixed term before rearranging.
A shore of a two-edge cut in $H$ has at least 13 vertices. A shore
of a three-edge cut has either one or at least 13 vertices.
Indeed the inequality excludes $3\le n\le12$, two vertices have
boundary at least four, and a singleton has boundary at least three.

If $K$ is bipartite of girth at least eight, count ordered
opposite-part pairs at distances one and three. This gives

$$
n^2/2\ge 2m'+P\ge15n-13b+(21-2b)t.
$$

Here are the small ranges we need, using $b-t\equiv n\bmod 2$.

| Deficiency | Impossible orders | Further restriction |
|---|---|---|
| $b\le2$ | $11$ through $29$ | |
| $b\le3$ | $11$ through $28$ | at $29$ one must have $t=0$ |
| $b\le4$ | $11$ through $27$ | |

For example $b\le4$ rules out $11\le n<26$ immediately. At $27$,
$t\ge1$ is impossible and $t=0$ forces $b\le3$, also impossible.
At $26$, equality requires $b=4$, $t=0$, equal parts of size
thirteen, and every opposite pair at distance at most three.
But a vertex of degree at most two can see only
$2+2\cdot2\cdot2=10$ opposite vertices within three steps.
The other rows follow by substitution and parity.

## 3. Minimum cut three

Suppose now that $N\le59$. By Section 1 the edge connectivity of
$H$ is two or three. First suppose it is three. Two cuts of size
three cannot cross, that is, form four nonempty intersections of
their shores. Otherwise the four boundaries would sum to at most
twelve and each would be at least three. Hence each would equal
three. But a shore made by uniting two of these intersections would
have even boundary.

Take a smallest shore $U$ among three-edge cuts with both shores
of size at least two. Such a cut exists by Section 1. We have

$$
13\le |U|\le |V(H)|/2\le29.
$$

No edge of $M$ can be internal to $U$. Its cut from Section 1
would split $U$ without splitting the complement, yielding a
smaller nontrivial shore. Thus $H[U]$ is bipartite of girth at
least eight. The table forces $|U|=29$, and hence $N=59$,
$|M|=1$ and both shores have size 29. Neither has an internal
edge of $M$.

By the table both induced graphs have maximum degree at most
three. On each shore the larger part in the bipartition inherited
from $G$ therefore has deficiency at least three, by comparing
the two degree sums. All three edges leaving that shore must
start in its larger part. But now the three crossing edges must
all join the same pair of colors. The unique edge in $M$ joins
like colors and the other two join opposite colors. This is
impossible.

## 4. Minimum cut two

Choose a minimum-weight shore $U$ among cuts of size two.
It has weight at most $N/2$ and hence

$$
13\le n=|U|\le29.
$$

Consider any edge of $M$ internal to $U$ and its cut $D$ from
Section 1. The cut splits $U$.

* If $D$ does not split the complement, a shore $V$ of $D$ is
  strictly contained in $U$. The difference $U\setminus V$ has
  weight at most two, yet contains an endpoint of the given edge,
  of weight $3/2$. Hence it is a singleton $\{x\}$. Let $r$ be
  the number of edges from $x$ to the complement of $U$. Then
  $2+\deg_H(x)-2r\le3$, the size bound on the cut of $V$.
  Thus $r\ge1$ and $x$ has at most $1+r$ neighbors in $U$.
* Otherwise the two nonempty intersections inside $U$ have
  boundary at least three each by minimality of its weight.
  The outer two have boundary at least two each. The sum is at
  most $2(2+3)=10$, so these four lower bounds are exact. Each
  outer intersection therefore has weight at least that of $U$.
  Thus $n\le N/3<20$. Each inner intersection is a singleton
  or has size at least thirteen by Section 2. One is therefore
  a singleton $\{x\}$. There are $(3+3-2)/2=2$ edges between
  the inner intersections, so $x$ has two neighbors in $U$ and
  one outside. It is incident to the given edge.

For each internal edge of $M$ select such an endpoint. Let $R$
be the set of selected vertices, $k=|R|$. They all meet the
two-edge boundary of $U$, so $k\le2$. Deleting them leaves
$K=H[U\setminus R]$ with no edges of $M$, hence bipartite of girth
at least eight. Its boundary in $H$ has size at most $2+k$,
since each selected vertex with $r$ external edges has at most
$1+r$ internal neighbors. Its order lies between $11$ and $29-k$.
For $k=0,1,2$ respectively the three rows of the table exclude
exactly the ranges needed. This finishes the proof.
