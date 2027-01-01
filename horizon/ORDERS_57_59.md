# Excluding orders 57 and 59

**Theorem.** A finite connected simple graph containing a cycle, of
girth at least eight with adjacent transmissions differing by exactly
one, has at least **61** vertices. Together with the
[105-vertex example](README.md), this puts the unrestricted minimum
in **[61, 105]**.

The [small-order argument](SMALL_ORDERS.md) already gives 57.
The order is odd, so it remains to exclude 57 and 59. The
[degree-two bound](LOW_DEGREE.md) shows that the minimum degree
is at least three in either case. We give the local counts first,
then the finite check and the arguments for the remaining cases.

## 1. Initial reduction

Write $N=2A+1$. A branch at the root of the breadth-first tree
contains at least seven vertices through layer three. Omitting
one branch therefore gives $7(d-1)\le A$ at a root of degree $d$.
Hence the maximum degree is at most five. A vertex of degree five
has only cubic neighbors. Otherwise one branch has size at least
ten, and omitting another leaves at least $10+3\cdot7>A$.

Let $a<b$ be the part sizes. Since $5a\ge3b$, we start at
$a=\lceil3N/8\rceil$. As before $a<30$, so the diameter is at
most eight. On a side of size $p$ with opposite size $q$ use the
following data for a root.

| Symbol | Meaning |
|---|---|
| $d,w,s$ | layer sizes at distances one, two and three |
| $B$ | $d+w+s$ |
| $F$ | number of opposite vertices beyond layer three |
| $K$ | number of same-side vertices beyond layer four |
| $z$ | size of layer seven |
| $E$ | $K+z+$ size of layer eight |

Sets and their sizes use the same letters. The transmission is

$$
T=4(p-1)+5q-2(B+d)+2E.
$$

The initial type of a vertex gives its degree and its counts of
neighbors of degrees four and five. A branch via type $(r,i,j)$
has size $1+3r+i+2j-d$ in the first three layers. The check first
uses the edge votes and the incidence bound from
[Sections 2–5](SMALL_ORDERS.md), allowing column sizes through five.
Specifically, for the column counts $b_i$ of neighbors in $K$ at
vertices of $F$, put $L=\sum b_i$. Then

$$
L+2\sum_i b_i(b_i-1)\le KF,\qquad
3K\le L,\qquad z\le|\{i:b_i\ge3\}|.
$$

A nonempty eighth layer requires $F\ge15$. Thus using
$\lfloor L/3\rfloor$ for the upper bound on $K$ gives an upper
bound on $E$ for each multiset of column counts. For each incident
branch of size $c$ with neighbor transmission $T'$ impose

$$
|T-T'|=1,\qquad B-c+\mathbf1_{T>T'}\le A.
$$

Delete stars for which any required neighbor has no supporting
reverse edge, to stability. No type of degree five remains in any
of the fourteen part splits tested. This is the first check in
[the program](check_57_59.py).

## 2. Refining the stars

From now on **high** means degree four, with all other degrees three.
Let $u,v$ count the high vertices on sides $a,b$ respectively.
Then $u=v+3(b-a)$. At any root use $h$ high vertices on its own
side of size $p$, and $g$ opposite on the side of size $q$.

Label the root by $(d,k,m,T)$, with $k$ high neighbors and $m$ high
vertices at distance two. For a star the labels of its neighbors
determine the number $Y$ of high vertices at distance three.
In fact, writing $k_i,m_i$ for the neighbor data,

$$
m=\sum_i k_i-d\,\mathbf1_{d=4},\qquad
Y=\sum_i m_i-(d-1)k.
$$

For the second identity, each high neighbor of the root is counted
via each of the other neighbors. Every other counted vertex is in
layer three and occurs once, by girth. We have

$$
w=2d+k,\quad s=4d+2k+m,\quad B+d=8d+3k+m.
$$

There are $R=g-k-Y$ high vertices in $F$, and
$S=h-\mathbf1_{d=4}-m$ high vertices beyond layer two on the
root's side. Check these against the available spaces.

For each vertex count how many distinct first edges can begin a
shortest path to it from the root. The first three layers contribute
$B$ and layer four contributes exactly $2s+Y$. The total over
layers five and beyond is therefore

$$
D=dA+|\{i:T_i<T\}|-B-2s-Y.
$$

Indeed a neighbor with smaller transmission gets $A+1$ votes
against the root. Thus $D\le d(F+E)$. For $F\ge15$ the check stops
the local distance counts here.

### The far incidence graph for $F<15$

There is no eighth layer, so $E=K+z$ and $K$ is layer six.
Write $W$ for the number of high vertices in $K$ and $H$ for
the number of high vertices in layer seven. Then $L=3K+W$.
A column in $F$ has as many neighbors in $K$ as its degree exactly
when it lies in layer seven. Hence all columns of size four are
high and in layer seven. Columns of size three are either cubic
in layer seven or high in layer five. Enumerating the high counts
among columns of sizes zero, one and two now suffices to recover
the remaining data. We require $3z+H\le L-K$, since every vertex
in layer six has at least one neighbor in layer five.

We use two small girth observations.

* One, two or three distinct columns of size at least three need
  at least three, five or seven rows respectively. Two can share
  at most one. Three pairwise intersections in distinct rows would
  make a six-cycle.
* Two columns of size at least three require $F\ge11$. If they
  share a row, choose that row and two others from each column.
  The shared row needs one further column and each of the other
  four rows needs two further columns. These nine are distinct
  by absence of four- and six-cycles. If they are disjoint, take
  three rows from each column. Within each group the six further
  incidences need distinct columns. A row of one group can meet
  at most one further column used by the other group. Two such
  meetings would give a four- or six-cycle. Thus the two groups
  need at least $6+6-3=9$ additional columns.

Finally, if a cubic vertex lies in layer seven then it has at most
$W$ high neighbors and at most $R$ high vertices at distance two.
Its own correction is at least $d+1$ since it sees the root at
distance seven and all $d$ neighbors of the root at distance six.
Since transmissions are 1-Lipschitz, this gives

$$
T+7\ge4(q-1)+5p-2(24+3W+R)+2(d+1).
$$

### First-edge counts from layer four to layer five

Write $a_4=S-W$ and $b_4=p-1-w-K-a_4$ for the high and cubic
counts in layer four. The edge count from layer four to layer five is
$J=3F+R-3K-W$. A vertex of degree $r$ in layer four with $f$ edges
forward can contribute at most $(r-f)f$ to the first-edge counts
in layer five. This is at most $2f+\mathbf1_{r=4}$ and also at
most two for $r=3$ or four for $r=4$. Hence

$$
F+K\le D\le d(K+z)+\min\{2J+a_4,\ 2b_4+4a_4\}.
$$

For a second upper bound let $I$ be the number of layer-five
vertices with a single predecessor in layer four, and $I_h$ the
high ones among them. These counts follow from the column sizes.
Each such vertex contributes at most two unless its predecessor is
high with just one forward edge. Each such predecessor can give
the extra one only once. Consequently

$$
D\le d(F+K)-(d-2)I+\min(I,a_4).
$$

### Part totals

Again delete unsupported stars, now using the full endpoint labels
$(d,k,m,T)$. Each required degree must occur, and the sum of $k$
on the root's side must be $4g$. Check this using the minimum and
maximum values of $k$ for each degree. If at most $q'$ opposite
vertices can have $k>0$ in the remaining types, then for $h>0$,

$$
h\max_{\mathrm{high}} m\ge\sum_{\mathrm{opposite}} k(k-1)
\ge2(4h-q').
$$

The program takes $q'$ to be the sum of the prescribed counts
of degrees for which any opposite label permits $k>0$.

## 3. The finite check

Run the following in this directory, using Python 3.10 or later
with only its standard library.

```sh
python check_57_59.py
```

The 62 parameter choices for order 57 and 66 choices for order 59
leave just the following rows. In all five, high vertices form an
independent set. The last two columns give upper bounds on $m$ at
high vertices on the two sides. Use zero if there are none.

| $a$ | $b$ | $u$ | $v$ | left | right |
|---:|---:|---:|---:|---:|---:|
| 28 | 31 | 9 | 0 | 2 | 0 |
| 29 | 30 | 4 | 1 | 0 | 0 |
| 29 | 30 | 5 | 2 | 0 | 0 |
| 29 | 30 | 6 | 3 | 1 | 0 |
| 29 | 30 | 7 | 4 | 1 | 0 |

The program records one more fact about the first row. At any
high root with $m=2$ we have $(K,W,z,H)=(5,0,0,0)$.

### Refinement for $a=29$ and $1\le v\le3$

Apply the following extra conditions, using independence of high
vertices and the bounds just verified. For $F<15$, the preceding
single-predecessor bound can replace $\min(I,a_4)$ by
$\min(I-I_h,a_4)$, since a high vertex cannot have a high predecessor.

Let $\sigma$ count edges from high columns of $F$ to $K$. The
remaining $4R-\sigma$ edges from high columns go to layer four.
Only cubic vertices can receive them. If $\lambda$ bounds $m$
at opposite high vertices, double counting ordered pairs of these
$R$ high vertices sharing a neighbor gives

$$
2(\sigma-K+W)_++2(4R-\sigma-b_4)_+\le R\lambda.
$$

For a high root with a nonempty seventh layer, each neighbor has
correction at least $z$, since all $z$ vertices have distance six
from that neighbor. If all these vertices are cubic, require also
an available opposite cubic label with $k\le W$, $m\le R$,
correction at least five and transmission within seven of the root.
Delete unsupported choices to stability.

The second row is eliminated. In each of the third and fourth
rows every high root on the right has $(K,W,z,H)=(4,0,1,1)$ and
$Y\in\{4,5\}$. In the fourth row any high vertex on the left with
$m=1$ must have $Y\le1$.

This finishes the computational part. All eliminations preserve
any actual graph. Its true rooted labels supply the reverse edges,
and the actual incidence columns and distances supply witnesses to
every local count. None of the surviving rows is an existence claim.

## 4. The split $(28,31)$

All nine high vertices lie on the left. Since $m\le2$ there,
every right vertex has $k\le3$. The sum of $k$ on the right
is 36, so

$$
\sum_{\mathrm{high}}m=\sum_{\mathrm{right}}k(k-1)
\ge2(36-31)=10.
$$

Choose a high root $x$ with $m=2$. It has $T=205$, since
$E=5$ by the check. A right neighbor with $k=1$ has $T=206+2E$
and therefore has correction zero.

The root has $B=30$, $s=18$, $F=9$, $K=5$ and $z=0$.
Layer four has six high and eight cubic vertices, and $J=12$.
Thus

$$
D\ge 4\cdot29-30-36=50,\qquad
D\le2\cdot12+6+4\cdot5=50.
$$

Equality forces each high vertex in layer four to have one forward
edge and each cubic vertex there to have at most one, by equality
in $(r-f)f\le2f+\mathbf1_{r=4}$. There is no overcount in adding
these contributions to layer five.

Each high vertex in layer four contributes three to its successor.
No other predecessor can contribute to that successor, since it
would add at least two and the maximum is four. Thus six distinct
vertices of layer five each have a unique predecessor, high, and
two further neighbors in layer six, cubic since $W=0$. Each of
these six has $k=1$ and positive correction. Indeed only three
branches reach it by a shortest path, so its distance from the
remaining neighbor of $x$ is six.

Consequently no high vertex in layer four can have $m=2$, by the
zero-correction requirement at its neighbor with $k=1$. Only $x$
and its two high vertices at distance two can have $m=2$, giving
$\sum_{\mathrm{high}}m\le12$. But the three other vertices of layer
five have $k=0$. Counting the sum of $k$ on just 28 remaining
right vertices gives $\sum_{\mathrm{high}}m\ge2(36-28)=16$,
a contradiction.

## 5. The split $(29,30)$

High vertices on the right have $m=0$, so every left vertex has
at most one high neighbor. At any high right root the second
layer contains eight cubic vertices.

### Four high vertices on the right

Every such root needs at least one vertex with $k=0$ in its
second layer. Otherwise there would be at least eight high vertices
in its third layer, exceeding $u=7$. Each vertex with $k=0$ on
the right can serve at most three roots, one through each neighbor.

But there are only 26 cubic right vertices. Their $k$ sum to 28.
Each has $k\le2$ since $m\le1$ at high left vertices. At most
three have $k=2$, since such pairs of high neighbors are disjoint
by girth and the same bound on $m$. Thus at most one has $k=0$,
which cannot serve four roots.

### Two or three high vertices on the right

Write $x_i$ for the high right vertices. Each has a unique vertex
$y_i$ at distance seven, high on the left. It has nine opposite
vertices beyond distance three. Those nine are $y_i$ and the
eight vertices at distance two from $y_i$, by the triangle
inequality and independence of high vertices.

The $y_i$ are distinct. Indeed each left high vertex has at most
ten opposite vertices beyond distance three. If it were paired
to two $x_i$, the two balls on the right consisting of each $x_i$
and its eight vertices at distance two would both have to fit
there. The centers are not at distance two. The two sets can
share at most four vertices, since they would give paths of
length four between the centers and any two such paths must use
different first edges by girth.

Each $x_i$ has $T=207$ since $E=5$. Its four neighbors $v'$ on
the left are cubic with $k=1$ and have positive correction because
they are at distance six from $y_i$. Therefore

$$
T(v')=208-2m(v')+2E(v')\le208,\qquad m(v')\ge1.
$$

If there are two high right vertices, $u=5$ and necessarily
$Y(x_i)=4$. Each neighbor $v'$ has $m(v')=1$ because their
values sum to four. In each of the four branches one vertex $z'$
in layer two has $k=0$. Then

$$
213-2m(z')+2E(z')=T(z')\le209.
$$

Thus $m(z')\ge2$. The two high right vertices have four common
vertices at distance two, giving four paths of length four.
Yet the other high right vertex has distance three from $y_i$.
Indeed the four high left vertices other than its own partner
are all at distance three. Its neighbor toward $y_i$ cannot occur
on these paths, since it has distance at least five from $x_i$.
Only three final edges remain, a contradiction.

### The last case and the count of fifteen

Suppose now there are three $x_i$, and six high vertices on the
left. No $y_i$ has $m=1$. Otherwise its far opposite set has size
nine, consisting exactly of $x_i$ and the eight right vertices
at distance two from $x_i$. Only $x_i$ is high among those nine.
This gives $Y(y_i)=2$, contradicting the bound $Y\le1$ at high
left vertices with $m=1$.

It follows that every $x_i$ sees all five other high left vertices
at distance three, since the eight vertices at distance two from
$y_i$ are cubic. Hence each $y_i$ has $Y=2$ and each high left
vertex outside the three pairs has $Y=3$. By the same bound none
of the six can have $m=1$. Thus every vertex has $k\le1$.

There are exactly three cubic vertices $z'$ on the right with
$k=0$, since 24 of the 27 cubic vertices have $k=1$. Each $x_i$
has all three in layer two, since exactly five of the eight
vertices in that layer have $k=1$. Thus each $z'$ has three
neighbors $v'_i$, one adjacent to each $x_i$. We know that
$m(v'_i)\ge1$. Each of these three neighbors must therefore
reach a high left vertex in two steps, necessarily through its
neighbor $c_i$ other than $x_i,z'$. No $y_j$ can be reached this
way, since $d(z',y_j)\ge5$. These paths reach distinct high
vertices by girth, using all three high left vertices outside
the pairs. Let $r_i$ denote the third neighbor of $c_i$ besides
$v'_i$ and that high vertex.

For each $y_j$ choose two of its neighbors having $m=0$. This is
possible because only two high right vertices are at distance
three from $y_j$. These six selected right vertices are distinct
since $k\le1$. Each has two further neighbors besides its high
neighbor. Call those two incidences its **ends**.

Each $z'$ has $m=3$ and transmission $207+2E(z')\le209$ by
comparison with $v'_i$. Hence at least five of the selected
vertices have distance at most four from it. A path of at most
four steps to a selected vertex must have the form

$$
z',\quad v'_i,\quad c_i,\quad r_i,\quad\text{selected vertex}.
$$

In fact distance two is impossible since $v'_i$ has a high
neighbor and the selected vertices have $m=0$. A four-step path
cannot go via $x_i$ for the same reason. Nor can it use the
high neighbor of $c_i$, since this is outside the pairs and a
selected vertex already has a high neighbor $y_j$.

For each left vertex $r$ let $\alpha_r$ count its occurrences as
$r_i$ over all three $z'$ and $\beta_r$ count the selected ends
there. We have $\sum\alpha_r=9$ and $\sum\beta_r=12$. Also
$\alpha_r+\beta_r\le3$. Indeed all these vertices are cubic.
The nine $v'_i$ are distinct, since each already has one high
neighbor $x_i$ and a neighbor $c_i$ with $k=1$, leaving room for
only one $z'$. Thus the occurrences at a fixed $r$ use separate
edges to their respective $c_i$. None of those edges goes to a
selected vertex.

Counting the required paths now gives

$$
15\le\sum_r\alpha_r\beta_r
\le\tfrac23\sum_r(\alpha_r+\beta_r)=14,
$$

using the elementary inequality for nonnegative integers with
sum at most three. This final contradiction proves the theorem.
