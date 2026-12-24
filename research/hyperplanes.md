# Rainbow bases under a bound on hyperplane size

[Research overview](README.md) · [한국어 요약](ko.md) · [Finite checks](README.md#reproduce-the-finite-checks)

*Research draft for independent review*

**Theorem.** Let $n\ge 7$. Arrange the $n^2$ elements of a loopless rank-$n$ matroid in $n$ rows of length $n$. Suppose every hyperplane contains at most $\lfloor 5n/3\rfloor$ elements. Permutations within the rows can make every column a basis.

The rows need not be independent. Repeated occurrences of one element are separate parallel copies, and the size bound counts all copies. This gives a sufficient condition for Rota's basis conjecture when the rows are bases. There is no bound here on intermediate rank deficits.

**Scope.** The argument below covers all $n\ge 7$. A separate internal computer-assisted argument reports the conclusion at $n=6$ for **basis rows** with every hyperplane of size at most ten. Its finite exclusion and checker are outside this note. No step below uses that report.

## 1. Reduction to one deficient column

Set

$$
d=\lceil n/3\rceil-1,\qquad s=n-d,\qquad L=n-1+s=\lfloor 5n/3\rfloor.
$$

Thus $d\ge 2$ and $3d+1\le n\le3d+3$. Call an arrangement obtained by permuting each row and giving $n$ basis columns a *split*. A *witness* has $n-1$ basis columns and one column of rank $n-1$. Its *plane* is the closure of that deficient column. We prove a more local assertion.

**Witness lemma.** If a witness exists but a split does not, some witness has a plane of size at least $L+1$.

To deduce the theorem, let $E$ be the labelled ground set with rank function $r$. For $D\subseteq E$ use the rank function

$$
r_D(X)=\min\{n,r(X\cap D)+|X\setminus D|\}.
$$

This is the restriction to $D$ in direct sum with a free matroid on the rest, truncated to rank $n$. It is loopless and dominates $r$. Every hyperplane for $r_D$ has original rank at most $n-1$, so is contained in some original hyperplane. Hence the global bound persists. Start with $D$ empty, where every arrangement splits, and restore the elements to $D$ one at a time. At the first loss of all splits, the preceding split would be a witness. Indeed, sets avoiding the last restored element retain their rank, including the other $n-1$ columns and the remaining $n-1$ entries of its own column. The witness lemma precludes that loss.

We now assume throughout that a witness exists, no split exists, and **every witness plane** has size at most $L$. The rest of the proof derives a contradiction.

## 2. Moving the defect along a row

In any witness the deficient column has a unique circuit. An entry is *active* if deleting it leaves an independent set, equivalently if it belongs to this circuit. Choose an active entry $a$ in a row $P$ and call that row the pivot. Index the deficient column by $c$ and call the other columns donors. Write $b_i$ for the pivot entry at position $i$, so $b_c=a$. Removing the pivot row leaves independent sets $Q_i$ of size $n-1$, called shadows, with $H_i=\operatorname{cl}(Q_i)$. Position $i$ accepts $b_j$ when $b_j\notin H_i$. Draw an arc $i\to j$ in that case.

Let $A$ be the positions reachable from $c$, including $c$, and put $k=|A|$. On a simple path from $c$, let each position except the last take its successor's original pivot entry. Place $a$ at the end. All other columns are bases, so the last column is deficient and $a$ is active there. We call this *exposing* $a$ there. An active shadow row at $i$ means a row other than $P$ whose entry is active after this exposure. Thus each $H_i$ for $i\in A$ is witnessed and contains $a$. No such position accepts a pivot entry from outside $A$.

The available labels in the acceptance graph are therefore

$$
G=\{b_j:j\in A,\ j\ne c\},\qquad |G|=k-1.
$$

If position $i\in A$ accepts $d_i$ labels, its plane contains its $n-1$ shadow entries in $Q_i$ and $n-d_i$ rejected pivot labels. Call entries in $H_i$ outside $Q_i$ and row $P$ *extras*. Then

$$
d_i\ge d,\qquad \#\{\text{extras in }H_i\}\le d_i-d. \tag{1}
$$

Call a witness with a chosen pivot a *star* if the deficient position accepts all other pivot labels. In a star $A$ is the full set of positions. If $d_i=d$ anywhere in $A$, expose $a$ at $i$ and pivot on any other active entry there. Such an entry exists by looplessness. By (1) all plane entries outside that deficient column are on the old pivot row, so the new pivot gives a star.

### Reserving a label for an exchange

Every proper subset of $A$ has at least as many neighbors in $G$ as positions, by exposing $a$ outside that subset. A subset is *tight* if equality holds. Call a pair $i,j$ *good* if, for every $g\in G$, the positions of $A$ other than $i,j$ can be matched to $G\setminus\{g\}$. By Hall's theorem a pair is bad precisely when its complement in $A$ contains a nonempty tight set.

Consider an entry $x$ of $Q_i$ active in $Q_i\cup\{a\}$, and the entry $y$ on the same row in $Q_j$. Call this directed attempt *free* if $y\notin H_i$ and $x\notin H_j$. For any reservable $g$ as above, use the matching, keep positions outside $A$ fixed, place $a$ at $i$ and $g$ at $j$, and exchange $x,y$. Position $i$ becomes a basis. The changed shadow

$$
B=(Q_j\setminus\{y\})\cup\{x\}
$$

is independent by exteriority of $x$. Thus $\operatorname{cl}(B)$ is witnessed and contains $g$. Crucially it is the **same** plane for every reservable $g$.

In a star a free attempt on a good pair would force $n-1$ pivot labels into this plane in addition to $B$, giving $2n-2>L$. Hence there is no such attempt in any star.

## 3. Obtaining a star

Suppose there is no star. Then (1) gives $d_i\ge d+1$ throughout any reachable set. First, some witness has circuit size at least three. Otherwise at every reached position there is a shadow partner parallel to $a$. In the initial plane, the $k-1$ partners in other positions and the $n-k$ unreached pivot labels are distinct entries outside the deficient column. Their total $n-1$ exceeds $L-n=s-1$.

In such a witness choose an active pivot row with the fewest entries in the initial plane outside the deficient column. There are at most $\lfloor(s-1)/3\rfloor\le d$ of them. Direct acceptance from $c$ alone gives $k\ge s$.

Again, there is no free attempt on a good pair. Otherwise the changed plane of Section 2 contains all of $G$ and has room for at most $s-(k-1)\le1$ entry outside $B$ and the pivot row. Each $g\in G$ gives a witness at $B\cup\{g\}$. It has at least one active shadow row. Every such row needs a second entry in this plane to prevent a star. Hence only one shadow row can be active, the same row for every $g$. Each $g$ is parallel to its entry in $B$. That entry came from $Q_i$ or $Q_j$, so one of those two positions rejects all of $G$, contradicting positive degree.

### Counting good pairs

We give the count in a form that also applies to stars. We need only the absence of free attempts on good pairs and the hypothesis that all nonempty tight sets of size at most $k-2$ have size at least $d+1$. The latter holds here by the degree bound.

Call a position *single* when the exposed circuit is a pair. Its parallel partner belongs to every other reached plane as an extra. Let $p$ be the number of singles. At each nonsingle choose two active shadow entries. For each such entry count the directed attempt to every other position forming a good pair with its position. Each attempt needs a cross-containment $y\in H_i$ or $x\in H_j$.

These containments can be counted without using any of the $p(k-1)$ reserved parallel partners. Indeed $x$ comes from a nonsingle. If $y$ is a partner and $x\notin H_j$, expose $a$ at $j$ so that $i$ has an accepted label. Exchange $x,y$. At $j$ the exchange succeeds by exteriority. At $i$, replacing $x$ by $y$ preserves the shadow span and independence because $y$ is parallel to $a$ and $x$ was active. This gives a split. Consequently in this case $x\in H_j$ is available to count.

Each other extra can account for at most two attempts, one in each direction on the same row and pair. Let $B_0$ count unordered bad pairs and set $T=\sum_{i\in A}(k-1-d_i)$. Dividing the attempt count by two and using (1) gives

$$
(k-p)(k-1)-2B_0\le k(k-1-d)-T-p(k-1),
\qquad kd\le 2B_0-T. \tag{2}
$$

Take the inclusion-minimal nonempty tight sets of size at most $k-2$. Two intersecting distinct members must have union $A$. Otherwise submodularity of neighborhood size and Hall's inequality on proper subsets force their intersection to be tight. Three disjoint members cannot fit. Their neighborhoods would be pairwise disjoint by Hall on each pairwise union, yet $3(d+1)>k-1$. Two disjoint members exclude any third, since one intersecting either would contain the other.

If there are two disjoint members of sizes $u,v$, every cross pair is good. Each position in the first set has degree at most $u$, and similarly for $v$. If there are $p_U,p_V$ singles respectively, the same count on cross pairs gives

$$
2uv-p_Uv-p_Vu\le u(u-d)+v(v-d)-p_Uv-p_Vu.
$$

This requires $(u-v)^2\ge d(u+v)$, impossible since $|u-v|\le d+1$ and $(d+1)^2<2d(d+1)$.

Otherwise the complements of the minimal sets are disjoint. If there are no such sets, (2) already fails. Let $b$ be the largest complement size and $u=k-b$. The associated tight set contributes at least $u(b-1)$ to $T$. Bad pairs are exactly pairs within individual complements. If $b\le k/2$, the other complements contribute at most $u(b-1)$ ordered pairs, so

$$
2B_0-T\le b(b-1)\le k(k-2)/4<kd.
$$

If $b>k/2$, the other complements cannot occupy all $u$ remaining positions in a single block, since that would give two disjoint minimal sets. They contribute at most $(u-1)(u-2)$ ordered pairs by convexity. Hence

$$
2B_0-T\le(k-2u)(k-u-1)+(u-1)(u-2).
$$

The right side is convex in $u$ on $[d+1,k/2]$. At $k/2$ it is below $kd$ by the previous bound. At $u=d+1$ subtract $kd$ and use convexity in $k$ on $[2d+2,3d+3]$. The endpoint values are $-d^2-3d$ and $1-d$, both negative. This contradicts (2).

We have proved that a star exists. The count also shows that **every star has a tight set of size $d$**. Indeed free attempts on good pairs were already excluded for stars, and smaller nonempty tight sets are impossible by (1).

## 4. The donor graph of a star

In a star a tight set of size at most $n-2$ cannot contain the center $c$, which accepts all $n-1$ labels. Each donor accepts its own label, so a tight donor set is exactly one closed under outgoing arcs. Call a minimal nonempty closed donor set a *sink*. These sinks are disjoint and strongly connected, because the set reachable from any member is itself closed.

By Section 3 there is a sink $U$ of size $d$. It is complete, with every degree $d$ and no extras. Since $d\ge2$, there is no single in this star. A parallel partner would occupy an extra at some other position of $U$.

One sink alone would give a good pair inside $U$ with no extras to prevent a free attempt. If there are two sinks $U,V$, every cross pair is good. For $i\in U$ and $j\in V$, every shadow entry at $j$ is exterior to $H_i$. Hence $H_j$ must contain the entries of $Q_i$ on the union of the active shadow rows at $i$ and $j$, by considering both directions. There are at least two such entries per $i$. Writing $v=|V|$, we have

$$
2d\le v-d,\qquad v\le n-1-d\le 2d+2.
$$

This forces $d=2,n=9,v=6$. Each position of $V$ must accept all six labels of $V$, and its four extras are exhausted by the required entries from $U$. The active shadow row sets at all positions in both sinks therefore coincide and have size two.

Fix one of these rows and a target $j\in V$. Every other position in $V$ gives a free attempt to $j$ on that row. For any such attempt every pivot label of $V$ is reservable. Match the remaining four positions of $V$ to four of the other five labels, give the remaining one to $c$, and keep $U$ unchanged. Let $B'$ be the seven entries retained at $j$ off the pivot and chosen row. The changed plane contains all six pivot labels of $V$, including $b_j$. Since $B'\cup\{b_j\}$ is independent of size eight, this plane is $\operatorname{cl}(B'\cup\{b_j\})$ for every source. It thus contains the seven retained entries, six labels of $V$ and five incoming entries, exceeding $L=15$. Consequently **every star has at least three sinks**.

## 5. Two successive pivot rows

Expose a pivot at a degree-$d$ donor of a star and choose an active shadow row as the next pivot. The resulting star has all its plane entries outside the deficient column on one other row $R$. Denote its pivot by $P$, center by $c$, and donor graph by $g$.

Choose a donor $0$ in a size-$d$ sink. If all sinks have size $d$ and some donor is outside the sinks, choose $0$ reachable from such a donor. This is possible since any vertex of a finite digraph reaches a terminal strongly connected component. Choose a row $p\ne R$ active in the shadow at $0$ when the pivot is exposed there. There are at least two choices before excluding $R$.

Write $b_i,x_i$ for the entries on $P,p$ before swapping $b_c,b_0$. That swap gives a second star with center $0$ on pivot row $p$, since the plane at $0$ has no extras relative to $P$. Write $h$ for its donor graph. For common donors $i$ let $A_i$ be the plane obtained by deleting row $P$, and $D_i$ the one obtained by deleting row $p$. Write $g_i,h_i$ for their respective outdegrees. By (1), outside the original column $A_i$ contains at most $g_i-d$ entries from row $p$, and $D_i$ at most $h_i-d$ from row $P$. At $c$ the second deletion plane $D_c$ uses $b_0$ in place of $b_c$.

### The degree of the old center

For each donor $r$ reaching $0$ in $g$, shift $P$ along a simple path from $r$ to $0$. Give $b_c$ to $0$, give $b_r$ to $c$, and swap $x_c,x_0$. Position $0$ succeeds by the second star property. At $c$ the $n-2$ retained entries together with $x_0$ are independent, since $p\ne R$ makes $x_0$ exterior to the original plane there. The path of length zero shows their span contains $b_0$, so that span is $D_c$. Every such $b_r$ is in it. Counting $0$ itself among its ancestors gives

$$
h_c\ge d+|\operatorname{Anc}_g(0)|-1\ge2d-1. \tag{3}
$$

The last bound improves to $2d$ when we chose an outside ancestor. In particular $c$ cannot lie in a size-$d$ sink of $h$.

### Comparing the two graphs

Let $J$ consist of all vertices in size-$d$ sinks of $g$ except $0$. Let $K$ consist of all vertices in size-$d$ sinks of $h$. Both are sets of common donors.

At a common donor $i$, contract its retained $n-2$ entries. The two deletion planes then give distinct rank-one flats containing $x_i$ and $b_i$, respectively. Also $x_0\in D_i$, since exposing the second pivot at $i$ gives a witness. Thus if $x_0\notin A_i$ and $b_0\notin D_i$, the pair $b_0,x_0$ completes that donor. Indeed $x_0$ is a nonloop on the flat of $b_i$. Give $b_c,x_i$ to $0$ and $b_i,x_c$ to $c$ to obtain a split. The zero extra budgets at the size-$d$ sinks therefore force

$$
J\cap K=\varnothing,\qquad b_0\in D_j\ (j\in J),\qquad x_0\in A_k\ (k\in K).
$$

For each $j\in J,k\in K$ at least one further inclusion is necessary,

$$
b_k\in D_j\quad\text{or}\quad x_j\in A_k. \tag{4}
$$

Otherwise keep all other entries and use this assignment.

| Position | Row $P$ | Row $p$ |
|---|---|---|
| $0$ | $b_c$ | $x_k$ |
| $c$ | $b_j$ | $x_c$ |
| $j$ | $b_k$ | $x_0$ |
| $k$ | $b_0$ | $x_j$ |

At $j$, $x_0$ is a nonloop on the flat of $b_j$. At $k$, $x_j\in D_k$ since $j$ lies outside the size-$d$ sink of $h$ containing $k$. The assumed $x_j\notin A_k$ makes it a nonloop on that flat, and $b_0\notin D_k$ by the extra budget. The two centers succeed by the two star properties.

Discard from $J$ the vertices outside all $h$ sinks and from $K$ those outside all $g$ sinks. Write $a,b$ for the respective remaining counts. Each inclusion in (4) serves just one pair. A vertex in an opposite sink of size $d+e$ can supply at most $e-1$ such inclusions, since one extra is already required. For a graph $f$ let $m_f$ be its largest sink size and put $r_f=\max(0,m_f-d-1)$. There are at least three sinks and at most $3d+2$ donors, so $r_f\le1$. Necessarily

$$
ab\le a r_h+b r_g. \tag{5}
$$

## 6. Finishing the count

For $d\ge4$, (3) puts $c$ outside all $h$ sinks, each of which has size at most $d+2$. Hence $h$ has at least two size-$d$ sinks and $r_h=0$. At most one other vertex is outside its sinks. This gives $a\ge d-2\ge2$ and $b\ge 2d-2$, contradicting (5).

For $d=3$, if $c$ is outside all $h$ sinks, then $a\ge1$, $b\ge4$, $r_h=0$. Equality $a=1$ requires only one size-three sink in $g$, forcing its other sinks to have sizes four and four, so $r_g=0$. In every case (5) fails. If $c$ lies in a sink, (3) forces sink sizes $3,3,5$ in $h$. Then $a\ge2,b\ge4$ violate (5) even with both rates one.

For $d=2$ the table lists the possible sink sizes, with the number of outside vertices in parentheses. For example $233(0)$ means sinks of sizes two, three and three with no outside vertex.

| $n$ | Shapes for either graph | Ordered pairs $(g,h)$ left |
|---|---|---|
| 7 | 222(0) | none |
| 8 | 222(1), 223(0) | none |
| 9 | 222(2), 223(1), 224(0), 233(0), 2222(0) | (233,222), (233,223) |

The following count gives the last column, with at most 25 ordered pairs in any row. The function `sink_cases()` in [check.py](check.py) repeats it.

1. Count two vertices per part of size two in each graph. Subtract one in $g$ to obtain $|J|$, and use the whole count in $h$ for $|K|$. Reject if their sum exceeds $n-2$.
2. The required degree at $c$ is three, or four if all $g$ sinks are pairs with at least one outside vertex. If the largest $h$ sink is smaller than this degree, reserve one outside vertex of $h$ for $c$, rejecting if none is available.
3. Subtract the unreserved outside count of $h$ from $|J|$ and the outside count of $g$ from $|K|$, clipping at zero. These are lower bounds for $a,b$. Reject if they violate (5). For positive lower bounds this is valid by dividing (5) by $ab$, since $r_h/b+r_g/a$ decreases weakly as either variable increases.

In both remaining cases $J$ consists of the partner $j$ of $0$ in $g$. Both $g$ triples meet $K$, since $|K|\ge4$ and $J\cap K=\varnothing$. For $k\in K$, the one possible extra in $A_k$ is occupied by $x_0$, so $x_j\notin A_k$. In fact $D_j$ must contain **every** $b_r$ from the $g$ triple of $k$. In the four-position assignment replace $b_k$ at $j$ by $b_r$. On a simple $g$ path from $r$ to $k$ give each position before $k$ its successor's pivot entry. The path exists by strong connectivity of the triple. These positions retain their entries on row $p$, and the checks at $0,c,k$ are unchanged. Thus any $b_r\notin D_j$ would split the array.

This forces six entries from the triples and $b_0$ as extras in $D_j$, exceeding $n-1-d=6$. This last contradiction proves the witness lemma and hence the theorem.
