# The minimum order lies between 57 and 105

Consider finite connected simple graphs containing a cycle, with girth
at least eight and with adjacent transmissions differing by exactly
one. The transmission $T(x)$ is the sum of the distances from $x$.

**Theorem.** Every such graph has order at least **57**.
No symmetry or regularity is assumed. The [105-vertex example](README.md)
supplies the upper bound. The proof below includes a finite integer
check of 325 parameter choices using
[check_small_orders.py](check_small_orders.py).

## 1. Possible degrees

Suppose $N=2A+1\le55$ is a counterexample. Recall the
[basic facts](ONE_PART.md) that the graph has odd order, is
bipartite, has no bridges and splits at every edge into sets of
$A$ and $A+1$ vertices that are closer to the respective endpoints.
By the [degree-two bound](LOW_DEGREE.md), the minimum degree is
at least three.

The first three layers from a vertex of degree $d$ are a tree
by girth. Each of the $d$ first branches has at least $1+2+4=7$
vertices in those layers. On omitting one branch the root and
the other branches all prefer the root to the omitted neighbor.
Thus $1+7(d-1)\le A+1$, or $N\ge14d-13$. A cubic bipartite graph
has even order, so the largest degree is four and $43\le N\le55$.

Let the two part sizes be $a<b$, and their counts of vertices of
degree four be $u,v$. Equating the degree sums gives
$u=v+3(b-a)$. The script enumerates these parameter choices.

## 2. Root information

For a root on a part of size $p$ write $q$ for the opposite size,
$h$ for the number of vertices of degree four on its own side and
$g$ for the number on the opposite side. The **type** of a vertex
is $(d,k)$ with $d$ its degree and $k$ its number of neighbors of
degree four. Fix its type and the multiset of types $(r_i,k_i)$
of its neighbors. Each neighbor's list must allow the root type's
degree.

The number of vertices in the first three layers in branch $i$ is

$$
c_i=1+3r_i+k_i-d.
$$

Indeed its first neighbor contributes one and the degrees of the
latter's other neighbors account for the next two layers together.
Set

$$
B=\sum_i c_i,\qquad w=\sum_i(r_i-1),\qquad s=B-d-w.
$$

These are respectively the total through layer three excluding the
root, the second layer size and the third layer size. The number
of degree-four vertices in layer two is

$$
m=\sum_i k_i-d\,\mathbf1_{d=4}.
$$

The script checks that $m$ and $k$ fit the part totals, including the
root in the first part. Write $F=q-d-s$ for the opposite vertices
beyond layer three, $K$ for the same-part vertices beyond layer
four and $z$ for the vertices in layer seven. We also use these
letters for the corresponding sets.

Each vertex sees at least fifteen opposite vertices in layers one
and three. Since $a<30$, any two vertices on the larger side are
within six steps. The diameter is therefore at most eight. Assign
distances four and five tentatively to same-part and opposite
vertices beyond layer three. Correcting the farther distances gives

$$
T=4(p-1)+5q-2(B+d)+2E,\qquad E=K+z+|\text{layer eight}|.
$$

Here the same-part vertices in layer eight have already been counted
once in $K$. If $F<15$ there is no layer eight, since any vertex
there would have at least fifteen opposite vertices within three
steps and all of them would be in $F$.

## 3. A small incidence bound

Consider the bipartite graph between $K$ and $F$. Every vertex in
$K$ has all its neighbors in $F$. For $i\in F$ let $b_i$ count its
neighbors in $K$ and put $L=\sum b_i$. Then

$$
K\le \lfloor L/3\rfloor,\qquad
z\le |\{i:b_i\ge3\}|,\qquad
L+2\sum_i b_i(b_i-1)\le KF.
$$

The first two bounds are immediate from the minimum degree. For the
third, paths of lengths one and three from $K$ to $F$ have distinct
ordered endpoint pairs by girth. Through a central edge incident with
$i\in F$ there are at least $2(b_i-1)$ length-three paths. This gives
the inequality.

Thus one can bound $K$ and $E$ just by iterating the multisets of
$F$ integers from zero through four, using $\lfloor L/3\rfloor$
in place of $K$ as an upper bound. This is the function
**far_limits** in the script. We also use $K\le E$ for a prescribed
transmission.

## 4. First edges of shortest paths

For each neighbor of the root count how many vertices can be
reached by some shortest path starting with that neighbor.
The count is $A$ or $A+1$ by the edge split. The sum over neighbors
is therefore at least $dA$. The first three layers contribute $B$.
Layer four contributes once per edge from layer three, since each
branch has distinct endpoints at layer four by absence of cycles
of length at most six. There are at most $2s+g-k$ such edges.
Each more distant vertex contributes at most $d$, so

$$
dA\le B+2s+g-k+d(F+K).
$$

On an edge from the root to neighbor $i$ with transmission $T_i$,
at least $1+B-c_i$ vertices prefer the root. The root has exactly
$A$ votes when $T>T_i$ and $A+1$ otherwise. Thus we require

$$
|T-T_i|=1,\qquad B-c_i+\mathbf1_{T>T_i}\le A.
$$

## 5. Support and part totals

The remaining procedure keeps necessary conditions throughout.

1. Generate all root types, neighbor type multisets and possible
   transmissions using Sections 2–4. For each neighbor position,
   list all possible edge labels. A label records both endpoint
   types and transmissions.
2. Delete a choice when any neighbor position has no reverse
   label on the opposite side. Iterate until stable. The actual
   stars of any graph survive each step, since the actual neighbor
   always supplies the reverse label.
3. Form the graph on side, type and transmission using supported
   edges. The given graph is connected, so its labels must all
   lie in one component. Test each component separately.
4. On each side, the required degrees must occur. The sum of $k$
   must be $4g$, which has to lie between the sums of the minimum
   and maximum $k$ for each degree taken with its prescribed count.
   Also, if $h>0$, write $m_{\max}$ for the largest $m$ of a
   degree-four vertex in the component on this side. Then

$$
h m_{\max}\ge
\sum_{\substack{x\text{ on this side}\\d(x)=4}}m(x)
=\sum_{y\text{ opposite}}k(y)(k(y)-1)\ge2(4h-q).
$$

The equality counts ordered pairs of distinct vertices of degree
four sharing a neighbor. They cannot share two. The last inequality
uses $k(k-1)\ge2(k-1)$ for integer $k\ge0$.

Run the following from this directory with Python 3.10 or later.

```sh
python check_small_orders.py
```

| Order | Parameter choices | Supported components | Passing components |
|---|---:|---:|---:|
| 43 | 36 | 17 | 0 |
| 45 | 39 | 19 | 0 |
| 47 | 42 | 21 | 0 |
| 49 | 46 | 24 | 0 |
| 51 | 50 | 36 | 0 |
| 53 | 54 | 58 | 0 |
| 55 | 58 | 52 | 0 |

This excludes every smaller order. The same conditions allow a
component for $(a,b,u,v)=(28,29,3,0)$ at order 57. Passing the
conditions does not show that such a graph exists. The actual
105-vertex construction has diameter six and passes these checks
with its measured transmissions 412 and 411.
