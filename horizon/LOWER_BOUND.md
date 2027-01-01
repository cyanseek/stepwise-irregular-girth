# A lower bound in the $(4,3)$-biregular case

**Theorem.** Let $G$ be a connected simple bipartite graph whose vertices
have degree four on one side and degree three on the other. Suppose its
girth is at least eight and the transmissions at the ends of every edge
differ by one. Then $|V(G)|\ge77$.

Together with the [105-vertex graph](README.md), this leaves 77 and 91
as the only possible smaller orders **in this degree class**. The argument
does not assume any group action.

## 1. Counting distances

Call the vertices of degree four points and those of degree three lines.
Incidence means adjacency. Write $P,L$ for the two parts. Counting edges
gives $|P|=3q$, $|L|=4q$. Across any edge the distances to each vertex
differ by one, by bipartiteness. A sum of $7q$ such differences is odd,
so $q$ is odd.

Around a point, the sizes of shells one, two and three are $4,8,24$,
since collisions would give cycles of length at most six. Around a line
they are $3,9,18$. In particular $4q\ge28$, so it remains to exclude
$q=7,9$.

At $q=7$ every point-line distance is at most three, so same-side
distances are at most four. The shell counts from distance zero onward
are $(1,4,8,24,12)$ at a point and $(1,3,9,18,18)$ at a line.
The transmissions are 140 and 147.

Suppose $q=9$, so there are 27 points and 36 lines. The diameter is at
most six. In fact the balls of radius three about any two vertices meet.
Two point roots each see 28 lines, two line roots each see 21 points,
and for opposite types the balls contain 9 and 21 points, respectively.

Let $x_p$ be the number of points at distance six from point $p$, and
$y_\ell$ the number of lines at distance six from line $\ell$.
The shell counts are now

$$
(1,4,8,24,18-x_p,8,x_p),\qquad
(1,3,9,18,26-y_\ell,6,y_\ell).
$$

The transmissions are $204+2x_p$ and $209+2y_\ell$.
For each incident pair, therefore, $x_p-y_\ell\in\{2,3\}$.
All four lines through a point at distance six from $p$ belong to the
eight lines at distance five from $p$. Three such points would use at
least $3\cdot4-\binom32=9$ lines since two points share at most one line.
It follows that

$$
x_p=2\quad\text{for every point},\qquad
y_\ell=0\quad\text{for every line}.
$$

## 2. The two distant points

Call points collinear if they are distinct and share a line.
For each $p$, its two points $a,b$ at distance six are **not collinear**.
Indeed, suppose they lie on a line $\ell$ with third point $z$.
No point on $\ell$ is collinear with $p$, as that would put $a$ or $b$
within distance four of $p$. Each of the four lines through $p$ must be
within distance four of $\ell$ since $y_\ell=0$. A line meeting both
one of these four and $\ell$ can meet $\ell$ only at $z$.
The four required connecting lines are distinct. A line through $z$
meeting two lines through $p$ would either pass through $p$ or create a
six-cycle. But $z$ has just three lines other than $\ell$.

In particular the two sets of four lines through $a,b$ partition the eight
lines at distance five from $p$.

## 3. A spectral constraint on the distant pairs

Let $F$ be the $27\times36$ incidence matrix, $A$ the adjacency matrix
of collinearity on points, and $D$ the adjacency matrix of distance six
on points. These are simple graphs of degrees eight and two respectively,
with disjoint edge sets. Write $B=A+D-I$ and use $J$ for an all-ones
matrix of the appropriate size.

We claim $BF=J$. For a point $p$ and an incident line, the entry is
$2-1=1$. For a line at distance three there is exactly one collinear
point, by girth, and no point at distance six. For a line at distance
five there is exactly one distance-six point by the preceding partition,
and no collinear point. Since $FF^\mathsf{T}=4I+A$, we have

$$
B(4I+A)=4J=(4I+A)B.
$$

The all-ones vector has $B$-eigenvalue 9. On its orthogonal complement,
if $Bv=\lambda v$ with $\lambda\ne0$, the equation gives $Av=-4v$,
so $Dv=(\lambda+5)v$. As $D$ is 2-regular its spectrum lies in $[-2,2]$.
Write the nonzero eigenvalues on this complement as $-t_1,\ldots,-t_m$,
where $3\le t_i\le7$.

The diagonal of $B$ is $-1$ and each row has ten off-diagonal ones.
Thus $\operatorname{tr}B=-27$ and $\operatorname{tr}(B^2)=27\cdot11=297$.
After removing the eigenvalue 9, this yields

$$
\sum_i t_i=36,\qquad \sum_i t_i^2=216.
$$

Cauchy–Schwarz gives $m\ge6$. Since $t_i^2\le10t_i-21$,
we also have $216\le360-21m$, hence $m\le6$.
Equality in Cauchy–Schwarz forces all six values to equal 6.
Consequently $B^2+6B=5J$. With $K=B+I=A+D$ we obtain

$$
K^2+4K=5J+5I.
$$

Every adjacent pair in $K$ therefore has exactly one common neighbor.
For a $D$-edge, the common neighbor cannot be joined to both ends by
$A$-edges, since that would put them within distance four in $G$.
A mixed pair of edges would make two $D$-neighbors of one vertex
collinear, also excluded. Thus each $D$-edge lies in a $D$-triangle.
The 2-regular graph $D$ is the disjoint union of nine triples.

## 4. The parity obstruction

Between any two triples the $A$-edges form a perfect matching.
No point can be collinear with two members of a triple, since those
members are at distance six from each other. Its eight collinear points
must therefore occupy all eight other triples, once each.

Each original line meets three distinct triples. No two lines meet the
same three triples. If they did, the three perfect matchings would force
the two lines to be disjoint and preclude collinearity between them.
Their distance would be at least six, contradicting $y_\ell=0$.
Moreover each pair of triples occurs on exactly three lines, one for
each edge of their perfect matching.

Label the three points of each triple arbitrarily and denote the sign
of the matching permutation from triple $i$ to triple $j$ by $s_{ij}$.
The reverse permutation has the same sign. Going around $i,j,k$ gives a
permutation of three symbols. Its fixed points correspond exactly to lines
on those triples. Indeed three pairwise collinear points must lie on one
line, since otherwise their three lines would create a six-cycle.
The permutation has at most one fixed point, so it is either a
transposition (one line) or a 3-cycle (no line). Hence precisely three
choices of $k$ for each pair $i,j$ have
$s_{ij}s_{jk}s_{ki}=-1$.

Relabel so that all eight signs incident with a chosen triple $0$ are
positive. On the other eight triples draw an edge when its sign is
negative. The condition on $0,i$ makes this graph 3-regular.
Choose a nonadjacent pair $i,j$ in this graph. A third triple $k$
gives negative sign product precisely if it is a neighbor of exactly
one of $i,j$. Their two neighbor sets both have size three, so their
symmetric difference has even size. It cannot have size three.
This contradiction excludes $q=9$ and proves the theorem.
