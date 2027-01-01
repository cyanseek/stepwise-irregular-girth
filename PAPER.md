# Girth six and unbounded diameter in stepwise transmission irregular graphs

## Abstract

For each odd integer $k\ge 5$ we construct two connected bipartite graphs
on $671k$ vertices, of girth six and diameter $\max(k,6)$.
The transmissions at the ends of every edge differ by one.
At each order the two graphs have the same distance distribution at every
vertex of the same degree, yet their adjacency spectra differ.
The construction uses a periodic strip over $\mathbb F_{61}$.
All deviations from the distance between layers occur within four layers of
the root. This reduces the transmission calculation for every $k$ to one
small finite computation.

## 1. Context and statement

Write $T(v)=\sum_w d(v,w)$ for the **transmission** of a vertex in a finite
connected simple graph. A graph is **stepwise transmission irregular** (STI)
if $|T(u)-T(v)|=1$ for every edge $uv$.

Dobrynin and Sharafdini conjectured that STI graphs of order greater than
three must have girth four [1]. Dobrynin [2, Proposition 1] disproved that
conjecture with two graphs on 399 vertices, one of girth six and one of
girth eight. Both have diameter ten.
The infinite family in [2, Section 3] has girth four. Indeed, the new
vertex there has two neighbors at distance two in the old graph.

We ask whether the failure of the girth-four condition persists at unbounded
diameter, even with only two transmission values.

**Theorem.** Put $q=\lfloor k^2/2\rfloor$ and $\epsilon=k\bmod 2$.
For every integer $k\ge 5$ the graphs $G_{k,1}$ and $G_{k,9}$ below satisfy
all of the following.

1. They are connected simple bipartite graphs with $671k$ vertices and
   $3660k$ edges. The two parts contain $305k$ and $366k$ vertices of
   degrees 12 and 10, respectively.
2. They have girth six and diameter $\max(k,6)$.
3. For a root $v$, the entire distribution of $d(v,\cdot)$ depends only on
   $k$ and the degree of $v$. The transmissions for the two degrees are

$$
T_{12}=671q+4932+366\epsilon,\qquad
T_{10}=671q+4992+305\epsilon .
$$

4. The graphs have different adjacency spectra, hence are nonisomorphic.

Consequently these graphs are STI exactly when $k$ is odd. For odd $k$,
the larger transmission is $671(k^2-1)/2+5298$, attained by the vertices of
degree 12. The set of diameters includes every odd integer at least seven.

## 2. The strip and its two quotients

Work in the field $\mathbb F_{61}$. Use its multiplicative subgroups

$$
A=\{1,9,20,34,58\},\qquad B=\{1,13,14,47,48,60\}.
$$

These are the roots of $X^5=1$ and $X^6=1$, respectively.
For each even integer $i$ take the layer $\{i\}\times A\times\mathbb F_{61}$,
and for each odd integer take $\{i\}\times B\times\mathbb F_{61}$.
Join each even-layer vertex $(i,a,t)$ to the following vertices, for all $b\in B$.

$$
(i+1,b,t+ab),\qquad (i-1,b,t+4ab).
$$

Call this infinite undirected graph $S$.
Shifting by two layers preserves $S$. So do the simultaneous maps

$$
a\mapsto xa,\quad b\mapsto yb,\quad t\mapsto xy t+c
\qquad(x\in A,\ y\in B,\ c\in\mathbb F_{61}).
$$

Thus every even-layer root in the strip has the same distance data as
$E=(0,1,0)$, and every odd-layer root has the same data as $O=(1,1,0)$.
These symmetries are used on the strip only.

For $s\in\{1,9\}$, let $D_s$ increase the layer by $2k$, multiply the last
coordinate by $s$, and multiply the middle coordinate by $s$ in even layers
only. It is a strip automorphism. Define $G_{k,s}$ to be the graph of orbits
of $\langle D_s\rangle$, with adjacency induced by $S$.
Equivalently use layers $0,\dots,2k-1$, replacing a vertex in any other layer
by its unique representative in that interval.

Each strip vertex projects bijectively on its neighborhood since no two
of its neighbors have layers differing by a nonzero multiple of $2k$.
In particular, every quotient walk has a unique lift from a prescribed
starting lift. There are $k$ layers of each size. At each vertex the
neighbors lie in the two adjacent layers, with six choices on either side
at even layers and five on either side at odd layers. This proves the order,
size, degrees and simplicity assertions.

## 3. A finite distance certificate

Fix a root of type $E$ or $O$. In a layer at signed offset $h$ write down
the numbers of vertices at distances $|h|,|h|+2,|h|+4,\ldots$, omitting
trailing zeros. These are the only possibilities since each step changes
the layer by one.

| $h$ | root $E$ | root $O$ |
|---:|---:|---:|
| $-5$ | 366 | 305 |
| $-4$ | 289, 16 | 347, 19 |
| $-3$ | 162, 204 | 120, 185 |
| $-2$ | 30, 273, 2 | 30, 333, 3 |
| $-1$ | 6, 270, 90 | 5, 230, 70 |
| $0$ | 1, 48, 256 | 1, 50, 315 |
| $1$ | 6, 276, 84 | 5, 225, 75 |
| $2$ | 30, 273, 2 | 30, 333, 3 |
| $3$ | 144, 222 | 135, 170 |
| $4$ | 289, 16 | 347, 19 |
| $5$ | 366 | 305 |

Here is the full finite calculation for the table. For each absolute layer
$i$ and allowed middle coordinate $x$, let $U_n(i,x)$ be the set of last
coordinates reached by walks of exactly $n$ steps from the root.
Start with the singleton $\{0\}$ at the root layer and middle coordinate 1,
and empty sets elsewhere. For $n=0,\dots,5$, form

$$
U_{n+1}(i,x)=
\bigcup_{y}\Big((U_n(i-1,y)+c_-xy)\ \cup\ (U_n(i+1,y)+c_+xy)\Big).
$$

Here $y$ runs through the labels of the neighboring layers. For even
**target** layer $i$ take $(c_-,c_+)=(-4,-1)$, and for odd $i$ take
$(c_-,c_+)=(1,4)$. Addition to a set means translation modulo 61.
This recurrence follows by considering the last step. A walk can always
be extended by two steps returning to its endpoint, so the count at
distance $n$ in layer $i$ is
$\sum_x(|U_n(i,x)|-|U_{n-2}(i,x)|)$ with negative indices empty.
Only $|i-i_{\rm root}|\le n$ need be stored.
The standard-library implementation in [verify.py](verify.py) computes the
same entries by adding new endpoints in order of first occurrence.

**Strip distances.** Every row sums to its whole layer size. For $|h|=5$
the lower bound $|h|$ is attained at every vertex. For any further layer,
each vertex has a neighbor one layer nearer the root. Induction gives distance
$|h|$ at every vertex for $|h|\ge 5$. In particular, $S$ is connected.

**Quotient distances.** Choose the offset representative $-k<h\le k$.
Each vertex of the target layer in the quotient has exactly one lift in the
chosen strip layer. Its other lifts have offsets $h+2mk$ for nonzero integers
$m$. If $|h|\le4$, those offsets have magnitude at least $2k-4\ge6$.
The displayed distances are at most six, so even a tie at $k=5$ cannot
shorten them. If $|h|\ge5$, the lower bound $|h|$ for any lift is already
attained. Unique walk lifting therefore transfers the complete table and
the tail formula to either quotient. This also proves connectivity and
the diameter claim. Distance six occurs in the table, and distance $k$
occurs at the opposite layer.

**Girth.** From a degree-12 root there are $12\cdot9=108$ walks of length
two without immediate reversal. The table gives $30+48+30=108$ distinct
vertices at distance two. Every such walk has a different endpoint.
A four-cycle would contradict this at either of its degree-12 vertices.
The graphs are bipartite, and a six-cycle is obtained by projecting the
following cyclically ordered list from the strip.

$$
(0,1,0),\ (-1,1,4),\ (-2,1,3),\ (-3,1,7),\
(-2,34,54),\ (-1,47,5).
$$

The six vertices remain distinct in either quotient, which proves girth six.

## 4. How the transmission difference stays equal to one

First charge each vertex just its cyclic layer distance $|h|$.
The sum of these distances over offsets of even parity is $q$ and that
over odd offsets is $q+\epsilon$. Indeed the offsets have magnitudes
$1,\dots,k-1$ twice each, $k$ once, and zero once.
For $k=2m$ the two sums are $2m^2$ each.
For $k=2m+1$ they are $2m(m+1)$ and $2m(m+1)+1$.

The correction to this charge is local. In each row $(n_0,n_1,\dots)$
of the table add $\sum_j 2j n_j$. In increasing order from $h=-4$ to $4$
the contributions are

| root | $-4$ | $-3$ | $-2$ | $-1$ | $0$ | $1$ | $2$ | $3$ | $4$ | total |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $E$ | 32 | 408 | 554 | 900 | 1120 | 888 | 554 | 444 | 32 | 4932 |
| $O$ | 38 | 370 | 678 | 740 | 1360 | 750 | 678 | 340 | 38 | 4992 |

The initial charge at a degree-12 root is $305q+366(q+\epsilon)$.
At a degree-10 root it is $366q+305(q+\epsilon)$.
Adding the corrections gives the formulas in the theorem. In particular

$$
T_{12}-T_{10}=(366-305)\epsilon+(4932-4992)=61\epsilon-60.
$$

Thus for odd $k$ the asymmetry of the antipodal layer contributes 61,
while the two local corrections differ by 60 in the opposite direction.
This is the design criterion for the strip. Once all sufficiently distant
layers attain their distance lower bound, one can test the cancellation
without building larger and larger quotients.

## 5. Changing the spectrum while preserving the distance counts

The trace of the $2k$-th power of the adjacency matrix counts closed walks
of length $2k$ with a distinguished start. A lift of such a walk has layer
displacement $0$, $2k$, or $-2k$. In the first case it ends at exactly
its starting lift. This contribution is the same for both graphs, since
we can use the same starting representatives in the strip.

For displacement $2k$ all steps increase the layer. Let $N_s$ count such
closed quotient walks starting in layer zero. Choose middle coordinates

$$
a_0,b_0,a_1,b_1,\ldots,a_{k-1},b_{k-1},a_k,\qquad
a_j\in A,\quad b_j\in B,\quad a_k=s a_0.
$$

There are $30^k$ choices. With starting coordinate $t$, the condition for
the endpoint to equal $D_s(0,a_0,t)$ is

$$
(s-1)t=\sum_{j=0}^{k-1}b_j(a_j-4a_{j+1}).
$$

For $s=9$ every choice gives a unique $t$, hence $N_9=30^k$.
For $s=1$ each choice gives either zero or 61 values of $t$.
Since 61 does not divide $30^k$, these counts differ.
Cyclically shifting a monotone walk gives a bijection between walks starting
in any two prescribed layers, and reversal handles displacement $-2k$.
The two traces therefore differ by $4k(N_9-N_1)\ne0$ when subtracting
the untwisted trace from the twisted trace. This proves the last assertion.

For example, at $k=5$ both graphs have 3,355 vertices and the two transmissions
are 13,350 and 13,349. The forward counts are $N_1=24\,190\,770$ and
$N_9=24\,300\,000$, so the difference of tenth spectral moments is 2,184,600.

## 6. Limits and checks

The argument gives girth six. It leaves open the construction of STI graphs
of arbitrarily large girth. For $k=6$ the same strip gives transmissions
17,010 and 17,070, as the parity calculation predicts. At $k=3$ competing
lifts can shorten the local paths. The untwisted graph then gives 7,314
and 7,397. Changing the coefficient 4 to 2 at $k=5$ while keeping the
untwisted identification gives 13,318 and 13,329.

The calculations in Sections 3 and 5 are reproducible with
[verify.py](verify.py). The finite graph checker also computes distances
directly in the quotient from the edge definition, independently of the
strip recurrence.

## References

1. A. A. Dobrynin and R. Sharafdini, *Stepwise transmission irregular graphs*,
   Applied Mathematics and Computation **371** (2020), 124949.
2. A. A. Dobrynin, *Counterexamples to the girth conjecture for stepwise
   transmission irregular graphs*, [arXiv:2612.31205](https://arxiv.org/abs/2612.31205),
   December 2026. See [Propositions 1 and 2](https://arxiv.org/pdf/2612.31205).
