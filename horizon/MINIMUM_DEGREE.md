# No vertex of degree two at girth at least six

**Theorem.** Let $G$ be a finite connected simple graph containing a
cycle. Suppose the girth is at least six and adjacent transmissions
differ by one. Then the minimum degree is at least **three**.
There is no upper bound on the order or the other degrees in this
statement.

The proof uses the three vertices tied between the neighbors of a
hypothetical degree-two vertex. If the other two ties branch on one
side, shortest paths to the three ties force a succession of impossible
edges. If all three have degree two, the same idea forces a strictly
descending cycle of interval sizes.

## 1. Set-up and votes

Recall that a transmission is the sum of distances from a vertex.
By the [basic facts](ONE_PART.md), $G$ is bipartite, of odd order
and without bridges. In particular its minimum degree is at least
two. If $m$ has degree two with neighbors $u,v$, the
[degree-two lemma](SUBDIVISIONS.md) gives exactly three vertices
at equal distances from $u,v$, namely $m,p,q$. The strict sides
$A,B$ closer to $u,v$ respectively both have size $s=(|G|-3)/2$.
They have no edges between them, since that would change the
distance difference by four. Both $u,v$ have degree at least
three by [separation](SEPARATION.md).

On an edge a vertex **votes** for the closer endpoint. There are
$s+1$ votes for the endpoint of higher transmission and $s+2$
for the lower. In particular, by the degree-two lemma, at a
degree-two vertex each neighbor gets $s+2$ votes against it.
For any edge, a vertex votes for one endpoint exactly when some
shortest path from the other endpoint begins with that edge.

Write $h_p=d(p,u)=d(p,v)$ and $h_q=d(q,u)=d(q,v)$. These
numbers are at least two by girth. For $z\in A$ we have
$d(m,z)=1+d(u,z)$, and for $z\in B$ we have
$d(m,z)=1+d(v,z)$. We use two consequences.

* No shortest path from $p$ or $q$ to a vertex of $A$ or $B$
  passes through $m$. The route via $u$ or $v$ saves two steps.
* On an edge inside a strict side the distances to $m,p,q$ cannot
  all increase. Otherwise every exterior vertex would prefer the
  same endpoint, since each path to the exterior passes through
  one of those three vertices. The exterior alone has $s+3$ votes.

Every neighbor of $p$ in $A$ has distances $h_p-1,h_p+1$ to
$u,v$. Reverse the two for $B$, and use the analogous facts at $q$.

## 2. Branching at either of the other ties

Suppose $p$ has two neighbors $a,a'$ in $A$. On the edge $pa$
at least two vertices of $A$ prefer $p$. Take the first two
vertices after $p$ on a shortest path to $u$ through $a'$.
They lie in $A$, and none can have a shortest path from $p$
through $a$ by girth. Even if $m,q$ both vote for $a$, at least
one vote for $a$ must therefore come from $B$.

A shortest path from $p$ through $a$ to $B$ must enter through
$q$, since it cannot use $m$. Thus $p,q$ are nonadjacent, $a$
is closer to $q$ than $p$ is, and some neighbor of $q$ in $B$
is farther from $p$ than $q$ is. These conclusions hold for
every choice of $a$, and with either pair of roles exchanged.

It follows that $q$ has exactly one neighbor $b_q$ in $B$,
since two would both be closer to $p$ than $q$ is. Also $p$
cannot have two neighbors in $B$. Otherwise $q$ would likewise
have just one neighbor in $A$, farther from $p$, leaving no
neighbor toward $p$. Since $p,q$ are nonadjacent, each has a
neighbor on each strict side, by shortest paths to $u,v$. Write
$b_p$ for the unique neighbor of $p$ in $B$.

Here is a useful fact about such a neighbor. If $b_q$ is farther
from $p$ than $q$ is, no vertex of $A$ can vote for $b_q$
on $qb_q$. A shortest path from $q$ through $b_q$ to $A$
would have to use $p$ or $m$, both impossible. Thus only $B$
and $m$ can vote for $b_q$. All of them must do so. This also
shows that $q$ cannot have degree two, since $b_q$ gets just
$s+1$ votes.

Consequently $q$ also has multiple neighbors in $A$. Applying
the argument in both directions, with $D=d(p,q)$, gives

$$
d(b_p,q)=d(b_q,p)=D+1,\qquad
d(p,z)=1+d(b_p,z),\quad d(q,z)=1+d(b_q,z)\quad(z\in B).
$$

In particular $b_p,b_q$ are distinct. Neither is $v$, since
$h_p,h_q\ge2$.

### Three successive restrictions

**First**, there is no edge from $b_p$ to $r\in B$ going farther
from $m$ and closer to $q$. Any vertex $z\in A\cup\{p,q\}$
voting for $r$ would require a shortest path from $b_p$ through $r$
exiting via $q$. Exits via $p,m$ are impossible by the changes
in distance. Thus

$$
D+1+d(q,z)=d(b_p,z)\le1+d(p,z)\le1+D+d(q,z).
$$

This forces $d(p,z)=D+d(q,z)$. For $z\in A$, a shortest path
from $q$ to $z$ starts in $A$, as shown by the vote on $qb_q$.
But every such first step goes closer to $p$. Thus only $z=q$
qualifies. The vote for $r$ is bounded by $s-1$ vertices in $B$
and one exterior vertex, too few.

**Second**, there is no edge from $u$ to $y\in A$ going farther
from $q$ and closer to $p$. For $z\in B$ voting for $y$ on $uy$,
a shortest path from $u$ through $y$ must exit via $p$, giving

$$
2+d(v,z)=d(u,z)=h_p+1+d(b_p,z).
$$

Since $d(v,b_p)=h_p-1$, it follows that
$d(v,z)=d(v,b_p)+d(b_p,z)$. Unless $z=b_p$, a shortest path
from $b_p$ to $z$ starts with a step farther from $v$, hence
farther from $m$. The step is inside $B$, since $p$ is the only
neighbor of $b_p$ outside $B$ and cannot start that shortest path.
It also goes farther from $p$, so must go closer to $q$, contrary
to the first restriction.

Thus only $b_p$ can vote for $y$ from $B$. The vertex $m$ prefers
$u$. Among $A\cup\{p,q\}$ at least three vertices prefer $u$,
namely $u$, another neighbor of $u$ in $A$, and a next step
through that neighbor away from $u$. Such a neighbor exists by
$\deg u\ge3$, and the next step cannot be in $B$ or at $m$.
Girth rules out a second length-two path. This gives at most
$1+(s+2)-3=s$ votes for $y$.

**Third**, there is no edge from $b_q$ to $w\in B$ going farther
from $p$ and closer to $m$. A vertex $z\in A\cup\{p,q\}$ voting
for $w$ can only be reached from $b_q$ through $w$ via $m$.
Here $d(b_q,m)=h_q$. For $z\in A$ we have

$$
h_q+1+d(u,z)=d(b_q,z)\le1+d(q,z)\le1+h_q+d(u,z).
$$

Thus $d(q,z)=h_q+d(u,z)$. Unless $z=u$, a shortest path
from $u$ to $z$ starts in $A$ and goes farther from $q$.
It also goes farther from $m$, so must go closer to $p$,
contrary to the second restriction. Neither $p$ nor $q$
votes for $w$. Only $u,m$ can vote for $w$ from outside $B$.

If $b_q$ has degree at least three, another neighbor in $B$
prefers $b_q$, so there are at most $s-2+2=s$ votes for $w$.
If it has degree two, the bound $s-1+2=s+1$ is still too small
because $w$ needs $s+2$ votes.

Finally, choose $a'$ of degree at least three, possible by
separation, and $a$ another neighbor of $p$ in $A$. The vertex
$a'$ is not adjacent to $q$. Otherwise $d(p,q)=2$, so every
neighbor of $p$ in $A$ would be adjacent to $q$, making a
four-cycle. Thus $a'$ and at least two of its neighbors other
than $p$ lie in $A$. All three prefer $p$ on $pa$, since an
alternative route of length two through $a$ would make a
four-cycle. The edge now requires at least two votes for $a$
from $B$.

Every vertex $z\in B$ voting for $a$ on the edge $pa$
satisfies $d(p,z)=D+d(q,z)$. If $z\ne b_q$, the
shortest path from $q$ via $b_q$ toward $z$ continues with a
step in $B$ farther from both $p$ and $q$, thus closer to $m$.
This violates the third restriction. Only $b_q$ can vote for
$a$ from $B$, whereas at least two were needed.

This excludes branching at either tie into either strict side.

## 3. The other ties are nonadjacent and have degree two

If $p,q$ are adjacent, choose either strict side into which both
have neighbors. Such a side exists because the tie nearer to $m$ has
neighbors on both sides by shortest paths to $u,v$, and the other
has degree at least two. Call the common side $B$. Each tie has
exactly one neighbor there by Section 2. Both neighbors are
farther from the opposite tie, since there are no triangles.
Thus every vertex in $B$ votes for $b_p$ on $pb_p$ and for $b_q$
on $qb_q$, by the same vote argument used in Section 2.
In particular $d(b_p,b_q)=d(p,b_q)-1=1$, giving a four-cycle.

Hence $p,q$ are nonadjacent and each has just one neighbor on each
strict side. We now have three degree-two vertices
$t_1=m,t_2=p,t_3=q$ separating $A,B$. For each $i$ let $a_i,b_i$
be its neighbors in $A,B$. Every $t_i$ is a strict local
transmission maximum. We claim that both other ties are at equal
distance from $a_i,b_i$.

For $i=1$ this holds by definition. When $t_i=p$, the vertex $m$
is tied since $a_i,b_i$ are both at distance $h_p$ from it.
If $q$ preferred one neighbor, the remaining
neighbor could receive only $s+1$ votes against $p$, by the same
exit argument on $pb_p$ in Section 2, with sides exchanged if
needed. But it needs $s+2$. This proves the claim, including
the argument with $p,q$ exchanged.

By the degree-two lemma these are exactly the three equidistant
vertices for every pair $a_i,b_i$. Every vertex of $A$ is closer to $a_i$
and every vertex of $B$ closer to $b_i$. Indeed each strict side
is connected by shortest paths to $u,v$, and the sign cannot
change along an edge without a tie. In particular

$$
d(a_i,a_j)=d(b_i,b_j)=d(t_i,t_j)-2\qquad(i\ne j).
$$

Indeed $t_j$ is tied between $a_i,b_i$ and
$d(a_i,t_j)=1+d(a_i,a_j)$, giving the formula.
Shortest paths joining two vertices of a strict side stay there.
To see this, leaving and reentering $A$ via distinct $t_i,t_j$
would take at least $d(t_i,t_j)+2$ steps between $a_i,a_j$,
more than their distance. The same holds for $B$.
The common distances in the display are positive, since zero
yields a four-cycle.

## 4. A descending cycle of interval sizes

Denote by $Z_j^A$ the interval between the two terminals in $A$
with indices other than $j$. Thus, for distinct $i,j,k$,

$$
Z_j^A=\{z\in A:d(a_i,z)+d(z,a_k)=d(a_i,a_k)\}.
$$

Define $Z_j^B$ in the same way. Put

$$
R_{ij}^B=\{z\in B:d(b_i,z)=d(b_i,b_j)+d(b_j,z)\}.
$$

We have $R_{ij}^B\subseteq Z_i^B$. Indeed after $b_j$ on the
specified shortest path, distances to $b_i,b_j$ both increase,
so distance to $b_k$ must decrease by the vote observation in
Section 1. On an internal edge in $B$ the distance changes to
the terminals are exactly the changes to the three ties.

Consider an edge $a_i y$ inside $A$. Distances to at least one
of $a_j,a_k$ must decrease. Suppose only the distance to $a_j$
decreases. No vertex of $Z_j^A$ can vote for $y$ since this step
goes farther from $a_k$. Among the ties only $t_j$ votes for $y$.
For a voter $z\in B$ a shortest path from $a_i$ through $y$ must
exit via $t_j$, so

$$
2+d(b_i,z)=d(a_i,z)=d(a_i,a_j)+2+d(b_j,z).
$$

This puts $z$ in $R_{ij}^B$. Therefore $|R_{ij}^B|\ge|Z_j^A|$
by the minimum vote of $s+1$. Also $b_k\notin R_{ij}^B$.
Otherwise $a_j$ would be on a shortest path from $a_i$ to $a_k$
and the step toward $a_j$ could not go farther from $a_k$.
We get the strict inequality

$$
|Z_j^A|<|Z_i^B|.
$$

There is a vertex of $R_{ij}^B$ other than $b_j$, since $Z_j^A$
contains at least its two endpoints. The step after $b_j$ on
the associated shortest path goes farther from $b_i$ and closer
to $b_k$. Applying the same argument gives
$|Z_k^B|<|Z_j^A|$. Repetition cycles through the three indices
and both sides, returning to the initial interval after six steps.
Strict decrease is impossible.

Thus every internal step from any terminal goes closer to **both**
other terminals. Consequently $R_{ij}^B=\{b_j\}$, since any
extension would have to go farther from $b_i$.

No two terminals on the same side can be adjacent. Each has at
least two internal neighbors by separation, and only one step from
a terminal could decrease its distance to an adjacent terminal.

Choose any internal edge $a_i y$. The only possible exterior
voters for $y$ are $t_j,t_k,b_j,b_k$ by the same exit calculation.
At least four vertices of $A$ prefer $a_i$, namely the vertex $a_i$
itself, another internal neighbor, and two further vertices
through that neighbor. Indeed $a_i$ and all its other neighbors
have degree at least three by separation from $t_i$. The other
internal neighbor cannot itself be a terminal, since terminal
distances are at least two. The two further vertices are in $A$,
and girth excludes another path of length two through $y$.

This gives at most $s-4+4=s$ votes for $y$, the final contradiction.
