# A sharp order bound with one transitive part

**Theorem.** Let $G$ be a finite connected simple graph containing a cycle,
of girth at least eight. Suppose the transmissions
$T(x)=\sum_{y\in V(G)}d_G(x,y)$ differ by exactly one across every edge.
Then $G$ is bipartite. If a group of automorphisms acts transitively
on one part, then

$$
|V(G)|\ge 105.
$$

Equality is attained by the [105-vertex graph](README.md), whose action on
45 points is described in [the symmetry proof](SYMMETRY.md). The other
part may have arbitrary degrees and any number of orbits. The minimum
with neither part transitive remains open here.

The [biregular theorem](BIREGULAR.md) handles constant degrees on both
parts. We prove the extension by first excluding degree two with a cut
argument. Local distance counts then leave thirteen possible profiles
of degrees, and shell constraints reduce these to eight. One is a cyclic
lift. In the other seven, the points can be viewed as the edges of a
small auxiliary graph. Its symmetries reduce the search to short finite
lists. The [second half of the proof](ORBIT_CASES.md) treats these lists.

The lower bound is a mathematical proof with finite computations. The
[Lean certificate](Graph105.lean) checks the upper-bound example.
To reproduce the new computations run the following commands here with
Python 3.9 or later. They use the standard library and integer arithmetic.

~~~text
python check_shells.py
python check_lift99.py
python check_configurations.py
~~~

## 1. Basic facts

Color by the parity of $T$ to obtain a bipartition. Since each vertex is
closer to exactly one endpoint of a given edge, the two counts of closer
vertices are $(N-1)/2$ and $(N+1)/2$, where $N=|V(G)|$ is odd. We can
assume $N<105$ for a contradiction.

There are no bridges. Indeed, for any vertex $v$, every component of
$G-v$ contains at least $(N-1)/2$ vertices. Choose a neighbor of $v$ in
that component. Only vertices in the component can be closer to this
neighbor than to $v$. A bridge would have shores of sizes $(N\pm1)/2$.
Deleting its endpoint on the smaller shore would leave a nonempty
remainder there of size $(N-3)/2$, since $N\ge 8$. This is impossible.
In particular the minimum degree is at least two.

Write $P$ for the transitive part and $L$ for the other part, called
points and lines. Use the part-preserving group throughout. Let
$a=|P|$, $b=|L|$, and $d$ be the degree of each point. Write a line as
the set of points on it. Assume line sizes vary. Every point is on the
same multiset of line sizes, denoted by $D$. Let
$R=\sum_{k\in D}(k-1)$, counting repetitions.

The **point graph** $J$ joins two points on a common line. Each edge
belongs to a unique line, and each triangle is contained in a line, by
the exclusion of four- and six-cycles. The graph $J$ is connected,
vertex-transitive and $R$-regular. Distances between points in $G$ are
twice those in $J$. In particular a line of size $k$ and the points
reached from it in three steps give

$$
a\ge k(R+2-k).
$$

If $m$ is any vertex of degree two with neighbors $u,v$, let
$Z$ consist of the vertices of $G$ equidistant from $u,v$. Then

$$
T(m)-\frac{T(u)+T(v)}2=|Z|-2\ \ge 0. \tag{1}
$$

Indeed the two distances from each vertex differ by zero or two.
Except at $m$, the distance to $m$ is one plus their minimum. Besides
$m$ there is a tied vertex on a path from $u$ to $v$ avoiding $m$,
since the difference of distances changes by at most two per step.

## 2. The case of point degree two

Suppress the points to get an edge-transitive graph $H$ on $L$.
It is simple and triangle-free by girth. Each edge joins vertices of
two different degrees because line sizes vary and the edges are
transitive. In particular $H$ is bipartite.

We use the fact that the minimum edge cut of a connected edge-transitive
loopless multigraph has size equal to its minimum degree. The
[smallest-shore proof](BIREGULAR.md) applies unchanged with distinct
parallel edges. Indeed two distinct intersecting images of a smallest
shore would have a proper union and a smaller nonempty intersection,
which by submodularity would also minimize. If the shore contains an
edge, all edges lie inside its disjoint images, contradicting connectivity.
Otherwise its boundary has size at least the minimum degree.

For an edge $uv$ of $H$ cut its vertices by which endpoint is closer.
There are no ties in $H$. In the subdivision $G$, the tied vertices
are exactly the midpoints of the crossing edges. In fact across any
crossing edge the two endpoint distances to $u,v$ in $H$ exchange
values differing by one. Thus (1) gives a cut of size at most three.

If the minimum degree of $H$ is at least three all these cuts have
size three. Then (1) forces $T(u)=T(v)=T(m)-1$. In each cut the shores
have equal total weight for the positive vertex weights
$2+\deg_H(w)$. To see this, equality of transmissions gives equality
of the counts on the two sides excluding the tied midpoints. Each
count is the number of vertices plus the number of internal edges of
the shore in $H$. Twice this count plus the cut size gives the stated
weight.

Two distinct cuts with equal shore weights would cross, with four
nonempty corners. Each corner has edge boundary at least three and
the sum of the four boundary sizes is at most twelve. Hence they
all have size three. But the union of two adjacent corners then has
even boundary size, contradicting the original cut size three.
A single cut cannot contain every edge of $H$, and each edge belongs
to its own cut.

If the minimum degree of $H$ is two, suppress those vertices too,
giving an edge-transitive loopless multigraph $K$ of degree at least
three. Each edge of $K$ gives a path $u,m,w,m',v$ in $G$ with $w$
of degree two in $H$. We have $T(m)=T(m')$ by point transitivity.
Formula (1) at $w$ gives $T(w)=T(m)+1$ and at $m$ it gives
$T(u)=T(m)-1$. Thus the cut in $H$ for $uw$ has size two. It
separates $u$ from $v$ since $v$ is adjacent to $w$ in $H$.
Restricting the cut to $V(K)$ gives a nontrivial cut of size at most
two, as every crossing edge of $K$ requires its own crossing edge in
$H$. This is impossible.

## 3. A two-point line

Now assume $d\ge3$ and some line $m=\{u,v\}$ has size two. We have
$R\ge4$. By (1) and equal transmissions on $P$, the tied set $Z$ has
size three. Partition $P$ into $A,B,C$ according as points are closer
to $u$, closer to $v$, or tied. Transitivity in $J$ gives equal
distance sums there, so $|A|=|B|$. Every line meeting both $A$ and $B$
is tied. In fact the points on such a line in $A,B$ have respective
distance pairs $(h,h+1),(h+1,h)$ in $J$. No point on the line can have
either coordinate below $h$, by adjacency to the other point.
Thus, writing $f$ for the number of lines meeting both sides,

$$
|C|+f\le 3,\qquad f\ge1. \tag{2}
$$

Each of $A,B$ has at least $R$ points. For example $A$ contains $u$
and all its neighbors in $J$ except $v$, since an edge on a two-point
line lies in no triangle.

### Two cut facts

First, deleting at most three vertices cannot disconnect $J$.
Suppose the minimum vertex boundary separating a set $X$ from its
nonempty exterior has size $\kappa\le3$. Take a smallest such $X$.
The [vertex-cut argument](BIREGULAR.md) up to the internal-degree
count uses only vertex transitivity. The images of $X$ partition the
vertices. Each induces a connected regular graph of degree $h$,
and $|X|(R-h)\le \kappa(R-h)$, whence $|X|\le3$.
A singleton has boundary $R$. If $X$ is a pair, both vertices must be
adjacent to all three boundary vertices. The triangle property puts
the pair and all its neighbors on one line, impossible for $d\ge3$.
If $X$ is a triple it is a triangle. Each external vertex adjacent to
two of the triple is adjacent to all three, on their common line.
For $R=4$ each boundary vertex must receive exactly two edges, by
the internal-degree count. For $R\ge5$ at least nine edges leave
the triple, forcing $R=5$ and all boundary vertices incident with
the whole triple, again putting all neighbors on one line.

Second, any nontrivial partition of $P$ is crossed by at least $d$
lines. The number of crossing lines is a symmetric submodular set
function, as is seen one line at a time. A smallest minimizing shore
$U$ therefore has disjoint images as in Section 2. They partition $P$.
Every point of $U$ lies on the same number $r\ge1$ of lines crossing
the cut, since its stabilizer as a set acts transitively on $U$.
Each point lies with at least $d-r$ other points on lines internal to
$U$. For different points on a crossing line these internal closed
neighborhoods are disjoint by the uniqueness of lines through a pair
and the triangle property. A crossing line thus contains at most
$|U|/(1+d-r)$ points of $U$. Counting its $r|U|$ crossing incidences
gives at least $r(1+d-r)\ge d$ crossing lines.

### The three tie counts

If $|C|=2$, only $m$ crosses. Deleting $C$ and $u$ disconnects $J$,
contradicting the first cut fact.

If $C$ is empty, the second cut fact forces $d=f=3$. Consider the
automorphic images of this equal-size partition, as unordered cuts.
Two distinct cuts have four nonempty corners. Each corner has at
least three crossing lines. The sum of these four boundary counts is
at most twelve. A line crossing just one cut contributes two and
a line crossing both contributes at most four. Hence all corner
counts are three and every common crossing line meets all four corners.

If $c$ lines cross both cuts, summing the counts at two adjacent
corners gives $6=3+c+2j$ for some integer $j$. Indeed the three
lines crossing the cut separating their union from the other corners
each contribute once, with an extra contribution for each common line.
Lines crossing only the other cut within the union contribute twice.
So $c$ is odd. Each cut contains a two-point crossing line, hence
$c=1$, and this common line has size at least four.

There must be multiple cuts, as the orbit of $m$ contains at least
$a/2>3$ lines by transitivity and $a\ge3d$. The sets of large crossing
lines of the cuts now have size at most two and pairwise intersection
of size one. A line common to all would be invariant and contain all
points, which is impossible. Otherwise the sets must be the three
pairs of a triple. Indeed, take two pairs meeting at one element and
a set avoiding that element. It must contain both remaining elements,
and no further set can meet all three pairs in exactly one element.
Then only three two-point lines occur across the three cuts, also
impossible for the orbit of $m$.

Finally suppose $C=\{z\}$. Assign $z$ to one of the two sides to
create at most $\lfloor d/2\rfloor$ additional crossing lines, choosing
the cheaper side. By (2) and the second cut fact,
$d\le 2+\lfloor d/2\rfloor$, so $d=3$ or $4$.
Since $a$ is odd and line sizes vary, each point lies on exactly two
two-point lines by incidence counting.

* For $d=4$ the other two sizes must be equal to $2h$ with $h$ odd
  and at least three. Indeed $b$ is even, and the two-point lines
  already contribute $a$ to $b$. Distinct remaining sizes would both
  divide $a$ and contribute two odd counts. A repeated size $k$ must
  give $2a/k$ odd. Now $R=4h$ and $a\ge 4h(h+1)$, so
  $N=a(2+1/h)\ge 4(h+1)(2h+1)>104$.
* For $d=3$ the remaining size is an odd $k\ge3$, and these lines
  partition the points into blocks of size $k$. The two-point lines
  form disjoint cycles of one common odd length. They are all in
  one orbit, since a transitive group on the vertices of an odd
  cycle contains its full rotation group. Contracting the blocks
  gives a connected edge-transitive loopless multigraph of degree
  $2k$, with minimum cut $2k$.

  At least one block meets both $A,B$, since otherwise one side
  would have size divisible by $k$, whereas
  $|A|=|B|=(a-1)/2$ does not. Thus $m$ is the sole two-point
  line between $A,B$ and there is just one mixed block. On the
  cycle through $m$ the path around the other way must contain
  $z$, with one neighbor on each side. Assign $z$ consistently
  with its own block if that block is unmixed. There are now two
  crossing two-point lines. Place the mixed block entirely on its
  majority side by moving at most $\lfloor k/2\rfloor$ points.
  Both sides remain nonempty since $a\ge3k$. The resulting cut
  after contraction has size at most $2+2\lfloor k/2\rfloor<2k$.

This excludes degree two on either side when line sizes vary.

## 4. Thirteen local profiles

Suppose all degrees are at least three. For each size $k$ occurring
$r_k$ times in $D$ we have $ar_k/k$ lines of that size. Hence

$$
b=\sum_k ar_k/k,\qquad b\ge d+(d-1)R,\qquad a\ge\max_k k(R+2-k).
$$

The bounds count the first and third shells from points and lines.
At an incidence of size $k$, count all vertices within three steps
of either endpoint reached without using the incidence as the first
step. They are closer to the starting endpoint by girth. Counting
on each side separately gives

$$
d(R+2-k)\le (N+1)/2,\qquad
1+(k-1)(d+R-k+1)\le (N+1)/2.
$$

For the first count the four shells contribute $1,d-1,R+1-k$ and
$(d-1)(R+1-k)$. For the second they contribute $1,k-1,(k-1)(d-1)$
and $(k-1)(R+1-k)$. As $R\ge k-1+2(d-1)$, these inequalities imply
$d\le5$ and $k\le8$ under $N<105$.

The [profile checker](check_shells.py) enumerates these multisets,
then the integers $a$ in the displayed bounds, enforcing divisibility,
odd order and both closer-side inequalities. The last column is the
number of orbit refinements retained by Section 5 divided by the number
tested. A retained refinement can still be impossible.

| $D$ | $a$ | $b$ | retained |
|---|---:|---:|---:|
| 3,3,4 | 36 | 33 | 2/2 |
| 3,3,6 | 42 | 35 | 0/2 |
| 3,3,6 | 54 | 45 | 2/2 |
| 3,4,4 | 30 | 25 | 0/1 |
| 3,4,4 | 42 | 35 | 1/1 |
| 3,4,4 | 54 | 45 | 1/1 |
| 4,4,5 | 50 | 35 | 1/1 |
| 4,5,5 | 60 | 39 | 2/2 |
| 3,3,3,4 | 28 | 35 | 0/1 |
| 3,3,3,4 | 36 | 45 | 0/3 |
| 3,3,3,4 | 44 | 55 | 1/1 |
| 3,3,3,5 | 45 | 54 | 0/3 |
| 3,3,4,4 | 42 | 49 | 2/2 |

## 5. Shell constraints

Split lines of each size into possible orbits. Orbit $i$ has line size
$k_i$, multiplicity $c_i$ through each point and size $N_i=ac_i/k_i$.
Partition each $r_k$ in every way into positive multiplicities giving
integral orbit sizes. In particular we do not assume transitivity
on lines of the same size.

The numbers at distance at least five in the opposite part are

$$
W_i=N_i-c_i(R+2-k_i),\qquad F_i=a-k_i(R+2-k_i).
$$

Here $W_i$ counts lines of orbit $i$ from a point, and $F_i$ counts
points from a line of orbit $i$. For example, the $R$ neighbors of a
point in $J$ give $Rc_i-c_i(k_i-1)$ lines of orbit $i$ at distance three.

Use the next test only when $2\sum_i W_i<b$ and $2\max_i F_i<a$.
Then every two vertices in the same part have a common vertex within
distance three of each. Same-part distances are at most six and
opposite-part distances at most seven.

Let $X$ be the number of points at distance six from a point,
$u_i$ the number of orbit-$i$ lines at distance seven from a point,
$v_i$ the number of points at distance seven from an orbit-$i$ line,
and $M_{ij}$ the number of orbit-$j$ lines at distance six from an
orbit-$i$ line. All are constant on the specified orbits.
By pair counting,

$$
0\le X\le a-1-R,\quad 0\le u_i\le W_i,\quad
au_i=N_i v_i,\quad N_i M_{ij}=N_j M_{ji},
$$

and $aX$ and $N_iM_{ii}$ are even.

From a root point there are $c_iX-k_i u_i$ edges from lines of orbit
$i$ at distance five to points at distance six. Each line at distance
five has at least one predecessor and each point at distance six
needs a predecessor. Hence

$$
0\le c_iX-k_i u_i\le(k_i-1)(W_i-u_i),\qquad
\sum_i k_i u_i\le(d-1)X.
$$

Similarly from a root line of orbit $i$, the number of edges between
points at distance five and lines of orbit $j$ at distance six is
$k_j M_{ij}-c_j v_i$. This is at least $M_{ij}$ and at most
$c_j(F_i-v_i)$. Summing over $j$ also gives at most $(d-1)(F_i-v_i)$.
Thus

$$
c_jv_i\le(k_j-1)M_{ij},\qquad
k_j M_{ij}\le c_j F_i,\qquad
\sum_j k_j M_{ij}\le(d-1)F_i+v_i.
$$

Finally the point transmission minus the transmission of a line in
orbit $i$ must be one of $\pm1$. Count every distance beyond the
third shell initially as four or five according to parity. The resulting
base difference is

$$
\Delta_i=b-a-4d-2dR+2k_i(d+R+2-k_i).
$$

The full difference is
$\Delta_i+2(X+\sum_j u_j-v_i-\sum_j M_{ij})$. Therefore the sum in row
$i$ of $M$ is

$$
X+\sum_j u_j-v_i+\lfloor\Delta_i/2\rfloor
\quad\text{or one more.}
$$

The checker loops over $X$ and $u$, deduces $v$, fills $M$ above the
diagonal by the bounds, reflects by weighted symmetry and tests the
two possible diagonal entries in each row. It retains a refinement as
soon as these necessary conditions have a solution.

## 6. The mixed order-99 case with 44 points

For $D=(3,3,3,4)$ and $a=44$, point transitivity supplies an automorphism
of order eleven by orbit-stabilizer and Cauchy's theorem. It acts freely,
because fixing a vertex of degree less than eleven forces all neighbors
fixed and then all vertices fixed. Write the four point orbits as
$(i,t)$ with $t\in\mathbb Z/11$ and the automorphism adding one.
Each point belongs to a unique four-point line. These eleven lines
form one orbit, so they can be labeled as the four points at each $t$
by choosing point origins appropriately.

The 44 three-point lines give four more orbits. A column describes one
representative triple by its three point-orbit indices, with repetitions
allowed. Each point index occurs three times among the four columns.
Form the $4\times4$ multiplicity matrices with row and column sums three.
Row and column permutations reduce them to twelve possibilities.

In each triple sort the point indices and translate its three residues
to make the first zero. The residues must be distinct because equal
ones give a repeated point or a pair already on a four-point line.
By multiplying every residue by the same unit we may set the second
residue in the first column to one. These choices suffice even for
repeated point indices, by taking all orderings of distinct residues.

The [lift checker](check_lift99.py) adds each orbit of triples as
eleven cliques on the point set. It rejects a repeated pair or a
triangle outside a single line. Within a collection of cliques this
is tested by inserting one clique at a time. To combine two already
tested collections, every edge of either must avoid the pairs at
distance one or two in the other. This is necessary and sufficient
because any triangle using edges of both collections has two edges
from one of them. Once both collections are translation-invariant
the test requires just one root per point orbit.

The twelve counts after this girth test, in checker order, are

~~~text
0  0  0  0  0  0  7568  6808  4080  1560  2032  126
~~~

For each of the 22,174 assignments, the first column and the four-point
lines give connectivity by the unit shift. Breadth-first searches at
one vertex of each orbit check all edge differences. None passes.

The [remaining seven profiles](ORBIT_CASES.md) are excluded by the
auxiliary graph argument there, completing the proof together with
the [biregular case](BIREGULAR.md).
