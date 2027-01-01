# Degree-two vertices are separated

**Order consequence.** The [105-vertex construction](README.md) and
Section 5 below now bound the unrestricted minimum between **37 and 105**
for connected simple graphs containing a cycle, of girth at least eight,
with transmission difference one across every edge. No regularity or
symmetry assumption is used in the lower bound.

**Separation theorem.** In a finite connected simple graph with a cycle, girth at
least six and transmission difference one on every edge, any two
distinct vertices of degree two have distance at least three.

The [degree-two lemma](SUBDIVISIONS.md) proves that such vertices are
strict local maxima of transmission and in particular cannot be adjacent.
We rule out a common neighbor. No symmetry or degree regularity is
required.

## 1. Cones and the two ties

Write $N=2a+1$ for the order. The graph is bipartite without bridges,
and the numbers of vertices closer to the two ends of an edge are
$a,a+1$. Suppose a vertex $x$ has several degree-two neighbors
$m_i$, with $u_i$ the other neighbor of $m_i$. Use
$d(y)=d_G(x,y)$ for the layer of $y$ and orient each edge toward
increasing layer. A cone $U_i$ consists of the vertices reached by a
shortest path from $x$ starting with $m_i$. It is closed under
oriented edges and has size $a$, since $T(m_i)=T(x)+1$.

Except for $m_i$, a vertex belongs to $U_i$ exactly when
$d_G(u_i,y)=d(y)-2$. There are precisely two vertices other than $m_i$
equidistant from $x,u_i$, by the [tie count](SUBDIVISIONS.md).
Write $C_i$ for this pair. They lie outside $U_i$. An oriented edge
entering $U_i$ from outside must start at $x$ and end at $m_i$, or
start in $C_i$. This follows directly by comparing distances to
$x,u_i$ across that edge.

For $i\ne j$, put $S=U_i\cap U_j$, $s=|S|$,
$X=U_i\setminus U_j$, $Y=U_j\setminus U_i$ and
$W=V(G)\setminus(U_i\cup U_j)$. Then

$$
|X|=|Y|=a-s,\qquad |W|=s+1.
$$

The degree of $x$ is at least three by the degree-two lemma.
A third neighbor and all its neighbors other than $x$ lie in $W$,
as does $x$, since no two length-two paths from $x$ share an endpoint.
Thus $s\ge2$. A shortest path to any $z\in S$ through $m_j$ must
enter $U_i$ at a step from a member of $C_i\cap U_j$, and conversely
with $i,j$ exchanged. Both intersections are nonempty.

We use the following elementary distance observation. If a set $B$
has size at most $a$ and all paths from its interior to the exterior
pass through specified boundary vertices, then on an internal edge
the distances to those boundary vertices cannot all increase.
Otherwise all exterior vertices and the nearer endpoint would prefer
that endpoint, giving at least $a+2$ votes. We apply this both with
the boundary vertices included in $B$ and with them just outside it.
The reason is that the distance to any exterior vertex is the minimum
over routes via the specified vertices. In particular, when there
are two specified vertices the sum of the distances to them is
constant on each connected component of $B$.

## 2. One tie pair is contained in the other cone

We claim that for each pair $i,j$,

$$
C_i\subseteq U_j\quad\text{or}\quad C_j\subseteq U_i. \tag{1}
$$

Otherwise write $C_i\cap U_j=\{p\}$ and $C_j\cap U_i=\{q\}$.
Every $z\in S$ has a shortest path via $p$ and another via $q$.
A vertex $w$ of minimum layer $D$ in $S$ must be adjacent to both,
so $d(p)=d(q)=D-1$. Such a vertex is unique by absence of four-cycles.
Every vertex of $S$ is reached by an oriented path inside $S$ from
$w$, by following a shortest path through $m_i$ and $q$. In particular
$S$ has an internal edge.

All neighbors outside $S$ lie in $\{p,q\}$ or in $C_i\cap C_j$.
Indeed every edge at the boundary enters $S$, so it must enter one
or both cones. Distances to $p,q$ both increase on each oriented
edge inside $S$. The distance observation forces an additional boundary
vertex $h\in C_i\cap C_j$, unique and in $W$. The distance to $h$
must decrease on every such edge. Put $H=d(h)$. An $S$-neighbor of
$h$ has layer $H+1$, so following an oriented path to it from $w$
gives

$$
d_G(w,h)=H+2-D.
$$

Consider the edge $wq$. An edge leaving $X$ can go only to $x,h,w$.
In fact the other tie $p$ of $i$ lies in $U_j$, so no oriented edge
from $p$ can enter $X$. Entrance into $S$ from $X$ must be from $q$
and at layer $D$, hence at $w$. There are no edges between $X,Y$.

A shortest path from $w$ through $q$ cannot reach $h$. Its first
edge decreases the layer by one, so the displayed distance would
require all further steps to increase the layer. This is impossible
from $q\in U_i$ to $h\notin U_i$. Consequently any vertex outside
$X$ closer to $q$ than $w$ must have a shortest path from $w$ via
$x$, giving distance $D+d(y)$. It must lie in $W$, since $w$ has
shortest paths from $x$ through both $m_i,m_j$. Concatenating one
in reverse with a path starting with the same neighbor cannot be
shortest.

But $D\ge3$ by absence of four-cycles. Neither $h$ nor its predecessor
on a shortest path from $x$ has distance $D+d(y)$ from $w$, by the
displayed formula and the triangle inequality. Both lie in $W$.
At most $|X|+|W|-2=a-1$ vertices prefer $q$, a contradiction.
This proves (1).

## 3. At most two degree-two neighbors

If there are at least three, take a vertex of minimum layer reached
from two of their cones $U_i,U_j$. Every predecessor belongs to at
most one such cone by minimality. Thus one member of $C_i$ belongs
only to $U_j$ among the cones, and one member of $C_j$ only to $U_i$.

Take a third index $k$. Each of $C_i,C_j$ must meet $U_k$, so the
other tie in each pair belongs to $U_k$. By (1) both members of
$C_k$ lie in $U_i\cap U_j$. It follows that $U_i\cap U_k\subseteq U_j$,
since a shortest path via $m_i$ must enter $U_k$ via a member of
$C_k$. Similarly $U_j\cap U_k\subseteq U_i$.

The second tie in $C_i$ belongs to $U_k$ but cannot belong to $U_j$,
since it is outside $U_i$. Similarly the second tie in $C_j$ cannot
belong to $U_i$. This contradicts (1).

## 4. The case of two neighbors

Suppose there are precisely two, using the same letters as before.
The bound strengthens to $s\ge3$, since a third neighbor has degree
at least three. We cannot have both containments in (1). Indeed the
cone of a third neighbor has size at least $a$ and intersects $U_i$
since their union misses both $x$ and $m_j$. On a shortest path
through this third neighbor, the first step entering either of the
two cones would have to start in the other cone.

After swapping indices we therefore have

$$
C_i=\{p_1,p_2\}\subset U_j,\qquad
C_j=\{q,h\},\qquad q\in X,\quad h\in W.
$$

Write $D=d(q)$ and $H=d(h)$. Both are at least two by girth.
Every vertex of $S$ has a shortest path from $x$ via $m_i,q$.
In particular distances to $q$ increase on oriented edges of $S$.
The only external neighbors of $S$ are among $q,p_1,p_2$.

There are two more consequences of the entrance rule.

* The only edges out of $X$ go to $x$ via $m_i$, or from $q$ into $S$.
* The only ways out of $W$ are through $x$ or $h$.

Both $X\cup\{x\}$ and $W$ are connected, by taking shortest paths from
$x$. They each have size at most $a$, since $s\ge3$ and $X$ contains
at least $m_i,u_i$. Apply the two-boundary distance observation
with $x,q$ and $x,h$ respectively. We obtain

$$
d_G(z,q)=D-d(z)\quad(z\in X),\qquad
d_G(z,h)=H-d(z)\quad(z\in W). \tag{2}
$$

### Inward neighbors of the two ties

There is exactly one neighbor $b$ of $q$ inside $X$.
Indeed any such neighbor is one layer lower by (2). A vertex outside
$X$ preferring $b$ to $q$ must be reached from $q$ through $x$,
so has distance $D+d(z)$ from $q$. This excludes all of
$U_j\setminus\{m_j\}$, since $q$ is tied for $x,u_j$ and the route
via $u_j$ saves at least two. Thus the number preferring $b$ is
at most

$$
(|X|-1)+|W|+1=a+1.
$$

If there were another such neighbor, it and its predecessor on a
shortest path from $x$ would both prefer $q$ and reduce this bound
by two. The predecessor cannot be adjacent to $b$ by absence of
four-cycles. This also applies if the predecessor is $x$, which is
included in the bound. Hence $b$ is unique, and it exists by a
shortest path to $q$.

Likewise $h$ has exactly one neighbor in $W$. On the edge to such a
neighbor, a vertex outside $W$ preferring that neighbor must be reached
through $x$, again excluding $U_j\setminus\{m_j\}$. The bound is
$(|W|-1)+|X|+1=a+1$, and a second such neighbor would cause the
same loss of two.

### The first layer of the intersection

The vertices of $S$ at layer $D+1$ are exactly the neighbors of
$q$ in $S$. Each is also adjacent to a member of $\{p_1,p_2\}$ at
layer $D$, since a shortest path via $m_j$ enters $S$ from such a
member. Two of these vertices cannot use the same member, by girth.

Suppose there are two, $w_1,w_2$, matched to $p_1,p_2$ respectively.
They have no further successor in $S$. Indeed on an edge from $w_1$
to such a successor, distances to $q,p_1$ both increase. The distance
to $p_2$ must decrease by the distance observation. It starts at
three via $q,w_2$, so it becomes two. This gives a shortest path
from $x$ via $p_2$ to the successor. Its intermediate vertex after
$p_2$ is in layer $D+1$ and must be in $S$, since every external
neighbor of $S$ is in layer $D$. It must be $w_2$, making a
four-cycle with $q$. The argument for $w_2$ is identical.
Every vertex of $S$ is reached from $q$ by an oriented path, so this
would give $s=2$, impossible.

Thus $q$ has exactly one neighbor $w$ in $S$ and has degree two.
Relabel so $p_1$ is adjacent to $w$. Every $S$-vertex has a shortest
path via $q,w$ and there is an oriented edge from $w$ to some
$t\in S$, since $s\ge3$.

### The final edge count

By the degree-two lemma $T(q)=T(w)+1=T(b)+1$. Thus the bound
$a+1$ above for vertices preferring $b$ on $qb$ must be attained.
In particular $h$ has a shortest path from $q$ via $x$, so
$d_G(q,h)=D+H$.

Exactly $a$ vertices prefer $q$ on $wq$. Outside $X$, their shortest
paths from $w$ through $q$ must leave $X$ via $x$. Only vertices of
$W$ qualify, as $w$ has shortest paths through both $m_i,m_j$.
Moreover $h$ cannot qualify, since the route from $w$ via $u_j$
has length $D+H-1$. The bound $|X|+|W|-1=a$ must be attained, giving

$$
d_G(w,z)=D+1+d(z)\quad(z\in W\setminus\{h\}).
$$

Now count vertices closer to $w$ than to $t$ on the edge $wt$.

* All of $X$ qualify. By (2) their distances from $w$ are exactly
  $D+1-d(z)$ via $q$, and the layer difference from $t$ is one more.
* Every $z\in W$ with $d_G(h,z)\ge2$ qualifies. Any path from $t$
  to $z$ goes via $x$ or $h$. Via $x$ its length is at least
  $D+2+d(z)$. Via $h$ the lower bound is
  $D+H-2+d_G(h,z)$ by $d_G(q,h)=D+H$, and this too is at least
  $D+2+d(z)$ by (2). There are $|W|-2$ such vertices since $h$
  has a unique neighbor in $W$.
* The three further vertices $w,p_1,m_j$ qualify. For $p_1$ use
  adjacency to $w$, and for $m_j$ use $w,t\in U_j$ and their layers.

This gives at least $|X|+|W|-2+3=a+2$ vertices on one side of an edge,
the final contradiction.

## 5. Two consequences for girth at least eight

**Degree bound.** Every degree $d\ge3$ satisfies $N\ge12d-11$.
Indeed at a root of degree $d$ omit its degree-two neighbor if one
exists and otherwise any neighbor. Each of the remaining $d-1$
branches has at least six vertices within three steps. Its first
neighbor has degree at least three and at most one of the two or
more next neighbors can have degree two. These branches contribute
at least $1+2+3$ vertices each. By girth they are disjoint and all
their vertices are closer to the root than to the omitted neighbor.
Thus $1+6(d-1)\le (N+1)/2$.

**Order bound.** Every such graph of girth at least eight has
$N\ge37$, with no assumption on the automorphism group or on its
degree distribution. Here is the proof.

Assume $N\le35$. The degree bound forces degrees two and three.
Use the following vertex types.

* $L$ has degree two.
* $M$ has degree three with one neighbor of degree two.
* $U$ has degree three with no neighbor of degree two.

Call the parts $A,B$ with sizes $a<b$ for the rest of this section,
and put $w=b-a$. By edge counting, if $A$ has $k$ vertices of type
$L$, then $B$ has $k+3w$. The numbers of type $M$ are $2(k+3w)$
and $2k$ respectively. Thus $a\ge 3k+6w$. As $w$ is odd and
$2a+w\le35$, we have $w=1$, $a\le17$, $b\le18$ and $k\le3$.

### Distance counts

For a root on a side of size $p$, write $q$ for the other side's
size, and let $j$ count its neighbors of type $U$. The first three
shells and the transmission counted initially at distances at most
four or five according to parity are as follows. Write
$B_0=4(p-1)+5q$.

| root | distance 1 | distance 2 | distance 3 | initial transmission |
|---|---:|---:|---:|---:|
| $L$ | 2 | 4 | 8 | $B_0-32$ |
| $M$ | 3 | 5 | $8+j$ | $B_0-38-2j$ |
| $U$ | 3 | 6 | $9+j$ | $B_0-42-2j$ |

These are tree counts by girth. In particular each neighbor of a
degree-three root contributes two, three or four vertices to the
third shell according as its type is $L,M,U$. For an $L$ root each
of its two $M$ neighbors has two other neighbors of degree three.

Every vertex sees at least ten opposite vertices within three steps,
and $a,b\le18$. Thus same-side distances are at most six and all
distances at most seven. Write $F$ for the number of opposite vertices
beyond distance three, $K$ for the number of same-side vertices at
distance six, and $z$ for the number at distance seven. The full
transmission is the initial value plus $2(K+z)$.

We use the small bounds

| $F$ at most | 3 | 4 | 5 |
|---|---:|---:|---:|
| $K+z$ at most | 1 | 2 | 3 |

Indeed all $K$ far vertices have their neighborhoods in the $F$
opposite vertices. The neighborhoods of two far degree-two vertices
are disjoint. Two far vertices of degree three together need at least
five neighbors, and one of each degree needs at least four. Each
vertex at distance seven requires at least two of the far vertices
to have degree three, by the separation theorem.

For $F\le5$, if there is at most one far vertex of degree three, then
$z=0$ and the bounds follow at once. If there are two, they must share
one neighbor and use all five. A third far vertex could not meet two
members of the same neighborhood by absence of four-cycles. Meeting
one exclusive member of each would make a six-cycle through the
shared neighbor. Therefore $K=2$ and at most the shared neighbor can
lie at distance seven.

### Comparing the vertex types

Each $M$ root has transmission one less than that of its $L$ neighbor.
Using the lower bound for the latter in the table gives

$$
F=q-11-j,\qquad K+z\ge j+(5+p-q)/2.
$$

For an $M$ in $B$, if $j\ge1$ then $F\le5$ while $K+z\ge4$,
impossible. All such vertices therefore have both degree-three
neighbors of type $M$. For an $M$ in $A$, if $j=2$ then again
$F\le5$ while $K+z\ge4$. Thus these have $j\le1$.

There are $4k$ edges between the two sets of type $M$. The number
from $M$ in $A$ to $U$ in $B$ is therefore $4(k+3)-4k=12$.
Since each $M$ in $A$ contributes at most one, we need $2(k+3)\ge12$.
Consequently $k=3$. Also $a\ge16$, since an $M$ in $B$ now needs
$K+z\ge3$, impossible for $F=a-11\le4$.

Thus $A$ contains $a-15\ge1$ vertices of type $U$, all of whose
neighbors have type $U$. At such a vertex $j=3$, $F=b-15\le3$,
so its transmission is at most $4(a-1)+5b-46$. But an $M$ in $A$
has transmission at least $4(b-1)+5a-33=4(a-1)+5b-34$, from its
$L$ neighbor. The difference is at least twelve, impossible at
same-side distance at most six when each edge changes the
transmission by one. This proves the order bound.
