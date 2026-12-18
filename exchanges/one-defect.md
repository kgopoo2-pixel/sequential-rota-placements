# One defect for rainbow bases

**Unsigned research draft · 18 December 2026**

A set of labelled occurrences is *rainbow* if it meets each row at most once. Take $n$ labelled bases of one rank-$n$ matroid as the rows of a square array. Repeated elements can be treated as separate parallel copies. A move exchanges two entries of one row. For the current columns define

$$
D=\sum_X(n-r(X)).
$$

**Theorem.** Suppose $n\ge 5$ and every rainbow set of size $n-3$ is independent. Whenever $D>1$, a sequence of at most nine moves lowers $D$, without increasing it at any step. Thus at most $9\max(0,D-1)$ moves suffice to reach $D\le1$.

In rank six, independence of rainbow triples gives five basis columns and a sixth of rank at least five. The proof leaves the last unit open. [The companion note](../rank-six/) handles that step in rank six under independence of rainbow fours.

## 1. Setup and local reasoning

Write $H_X=\operatorname{cl}X$ and $H_t(Y)=\operatorname{cl}(Y-y_t)$. A column is good if it is a basis, deficient otherwise. An index is active if deleting its entry preserves the column rank. Inactive entries are coloops of the restriction. At rank $n-1$ the unique circuit occupies exactly the active rows $A_X$. Denote its closure by $K_X$.

The hypothesis applies to shorter rainbow sets by extension. Every column has rank at least $n-3$. A deficient column has at most two inactive entries since every circuit in it has size at least $n-2$. At rank $n-2$ there is at most one inactive entry, since the active part has rank at least $n-3$.

For subsets of an independent set, the closures intersect in the closure of their intersection by submodularity. In particular this holds for coordinate hyperplanes of a basis. A label $a$ has support at index $i$ in a basis $Y$ exactly when $a\notin H_i(Y)$. Two distinct flats of rank $d$ containing a common flat of rank $d-1$ intersect in that flat.

Say a board has **depth at least $d$** if no sequence of at most $d$ moves, never increasing $D$, ends with smaller $D$. Each neutral move leaves depth at least $d-1$. We argue under sufficient depth, accounting for the moves in Section 6. The first rule is that a swap at an index active on both sides cannot send an entry outside the opposite span. That would raise one rank and preserve the other or better.

## 2. The first two low-rank cases

### Rank $n-3$

Suppose $X$ has this rank with span $J$. All its entries are active. For any good $Y$ and $y_t\notin J$, swap at $t$. The new column from $X$ has rank $n-2$ with only $t$ inactive. The other must have rank $n-1$ and span $H_t(Y)$. At least $n-3$ unchanged positions are active on both sides. Their original $X$-entries therefore lie in $H_t(Y)$ and span $J$.

Intersecting these hyperplanes for all such $t$ shows that $Y$ has at most three entries outside $J$. Each other deficient column has at most two by the active-position rule. The row bases require at least $3n$ entries outside $J$, more than $3(n-1)$.

### Rank $n-2$ with every entry active

Again write $J=H_X$. A deficient donor has at most two entries outside $J$. Take any good $Y$ with $y_t\notin J$. Exchange at $t$ to obtain $A$ from $X$ and $B$ from $Y$, both of rank $n-1$. Then $H_B=H_t(Y)$. Row $t$ is inactive in $A$, and at most one other row $p$ is inactive there.

Suppose the circuit of $A$ is not contained in $H_B$. At least two of its entries lie outside, since deleting any one preserves its span. These positions exhaust both possible inactive positions of $B$. For every $s$ active in $A$ we have $y_s\in H_A$. If $s$ is active in $B$ this is the active-position rule. Otherwise $x_s$ lies outside $H_B$, so moving it into $B$ would retain that rank and hence cannot raise the rank of $A$.

Since $y_t\in A$, only $y_p$ can be outside $H_A$. Such a $p$ must exist as $Y$ is a basis. It is active in $B$ since both inactive positions of $B$ are active in $A$. All other entries of $B$ lie in $H_A$, including $x_t$ since $J\subseteq H_A$. The circuit of $B$ then gives $y_p\in H_A$, a contradiction.

Thus $H_B$ contains the circuit of $A$ as well as $x_t$. Together these include all of $X$ except possibly $x_p$, and so span $J$ by activity. Therefore $J\subseteq H_t(Y)$ for every outside index $t$. Each good donor has at most two entries outside $J$, contradicting the $2n$ required by the rows.

## 3. Rank $n-2$ with a coloop

Let $e$ be the sole inactive row, $J=H_X$ and $K=\operatorname{cl}(X-x_e)$ of rank $n-3$. All active entries of any other deficient column $U$ belong to $K$. Indeed, for active $t\ne e$ in $U$, we have $u_t\in J$. If $u_t\notin K$, swapping at $t$ would leave $X$ of rank $n-2$ with all rows active. The remaining $n-2$ entries in $K$ still span it after any single deletion, and either $x_e$ or $u_t$ extends it to $J$. The donor cannot lose rank. This contradicts Section 2. If $e$ is active in $U$, a circuit through $u_e$ puts it in $K$ too.

For every good $Y$ we have

$$
t\ne e,\quad y_t\notin J\quad\Longrightarrow\quad K\subseteq H_t(Y). \tag{1}
$$

Indeed exchanging at $t$ produces two rank-$(n-1)$ columns. The first has precisely $e,t$ inactive. The second spans $H_t(Y)$ with $t$ active. At least $n-4$ positions differ from $e,t$ and are active in both, putting their $X$-entries in $H_t(Y)$. Together with $x_t$ these $n-3$ entries span $K$.

Some good $Y$ has more than three entries outside $K$. Indeed $X$ has only one, each other deficient column at most two, and the rows require $3n$ in total. Fix such a $Y$. We cannot have $K\subseteq H_t(Y)$ for all but one of its outside indices. Three such hyperplanes already intersect in a flat of rank $n-3$, which would equal $K$ and give just three outsiders.

### Three outsiders of $J$ away from $e$

By (1) and the deficient-column bound, any donor has at most three such entries. Suppose $Z$ has three, at $i,j,k$. It is good. By (1) its remaining $n-3$ entries span $K$, so $Z\ne Y$. The support of $x_e$ in $Z$ uses at least two of $i,j,k$, since none of their entries belongs to $J=\operatorname{cl}(K+x_e)$.

For any supported $i$, exchange $i$ and then $e$ between $X,Z$. The first swap raises the deficient rank by one and must cost one at $Z$. After the second move the new $Z$ is a basis. Its old $n-3$ insiders with $z_e$ replaced by $x_i$ still form a rainbow basis of $K$. Adjoining $z_j,z_k,x_e$ suffices by the support choice. The new $X$ has rank $n-2$ with sole coloop at $i$, and its other entries span $K$. Both swaps preserve $D$. Its span meets $J$ exactly in $K$. For each $y_t\in J\setminus K$, choose a supported $i\ne t$ and apply (1) on this board. With (1) on the original board this contradicts our choice of $Y$.

### If no donor has three outside $J$ away from $e$

Each of the $n-1$ rows other than $e$ requires two entries outside $J$, so every donor has exactly two there. Take $Z$ with $z_e\notin J$ and write $i,j$ for its other outside positions. It is good. The rank-$(n-2)$ span after removing $z_i,z_j$ contains $K$ and $z_e$, so intersects $J$ in $K$. Thus the $n-3$ insiders span $K$. This applies to every such $Z$, so $y_e\in J$.

If $x_e\notin H_e(Z)$, exchange at $e$. Both ranks are retained and the new $X$-span meets $J$ in $K$. Using (1) before and after gives the contradiction above. Otherwise $x_e\in\operatorname{cl}(K+z_i+z_j)$. For $t\ne e$ with $y_t\in J\setminus K$, order $i,j$ so $j\ne t$. Exchange $i$ between $X,Z$ obtaining $A,B$. Their spans are $\operatorname{cl}(J+z_i)$ and $\operatorname{cl}(K+z_e+z_j)$. Their circuits span $K$, with inactive sets $\{e,i\}$ and $\{e,j\}$, by rainbow independence. Also $H_B\cap J=K$, since $x_e$ needs both $z_i,z_j$ modulo $K$.

Now $t$ is active in $B$ and $y_t\notin H_B$. This includes $t=i$. Swap at $t$ between $B,Y$, repairing $B$ and producing a deficient column $C$ with span $H_t(Y)$. We claim $K\subseteq H_C$. Otherwise two circuit entries of $A$ lie outside $H_C$, exhausting its two possible inactive rows. At every active row of $A$ the corresponding entry of $C$ lies in $H_A$, by the active-position rule or because sending an outside entry to $C$ retains its rank. Also $c_e=y_e\in J$. Only $c_i$ could lie outside $H_A$, but $i$ is active in $C$, so its circuit puts it there too. Reinstating $y_t\in J$ puts the basis $Y$ in $H_A$, impossible. Thus (1) holds also for each such $t$. This contradicts the choice of $Y$ and excludes rank $n-2$.

## 4. How two deficient columns constrain a third

All deficient columns now have rank $n-1$. For two of them $X,Z$, we have $z_i\in H_X$ whenever $i\in A_X$. Otherwise exchanging repairs $X$ and either lowers $D$ or gives a forbidden rank-$(n-2)$ column.

**Circuit containment.** In fact $K_Z\subseteq H_X$. Otherwise two entries of the circuit of $Z$ lie outside $H_X$, say at $e,f$, exhausting the inactive positions of $X$. Exchange $e$ or $f$ separately. Each incoming entry is outside $H_X$, so $X$ retains its rank and circuit. The donating position is active in $Z$, so both moves preserve $D$. For $i\in A_X$ the unchanged $z_i$ lies in the original and both new $X$-spans. Their intersection is $K_X$, by first intersecting with the original span and then deleting $e,f$ in a basis obtained from $X$ by removing an active entry. Thus $Z$ has a dependent subset on $A_X$, impossible since its unique circuit uses $e,f$. In particular any entry of $Z$ outside $H_X$ is inactive in both columns.

**Transfer rule.** For a good $Y$, if $t\in A_X$ and $y_t\notin H_X$, swap with $X$. The new deficient column from $Y$ spans $H_t(Y)$, with $t$ active. For untouched deficient $Z$ we obtain $K_Z\subseteq H_t(Y)$ and $y_s\in H_Z$ for $s\in A_Z\setminus\{t\}$. Any entry of $Z$ outside $H_t(Y)$ must be inactive on both sides.

## 5. Excluding two deficient columns

### Distinct spans, with at least two outsiders on one side

Suppose $H_X\ne H_Z$. Put $J=H_X\cap H_Z$ of rank at most $n-2$. Each column has one or two entries outside $J$. Suppose $x_e,x_f\notin J$ and order them so that $z_e\notin J$. This is possible because each outsider is inactive on both sides. Both columns have inactive set $\{e,f\}$. Swap $e$, retaining both ranks and circuits. The new $X$-span $H'=\operatorname{cl}(K_X+x_f+z_e)$ meets $H_X$ in $\operatorname{cl}(K_X+x_f)$ and hence meets $J$ in $K_X$. Thus $K_Z\subseteq K_X$ by circuit containment on the two boards, giving equality by rank. Write $K$ for this common flat and $A$ for the common active set.

For any good $Y$ and $t\in A$ with $y_t\notin K$, this entry is outside one of $H_X,H_Z,H'$. The transfer rule on the appropriate board gives $K\subseteq H_t(Y)$, so there are at most three such entries. Each other deficient column contributes none in those rows, by the same three spans. The $n-2$ active rows require $3(n-2)$ such entries, so all $n-2$ available donors supply exactly three. In each donor the other entries span $K$, so the three outsiders are independent modulo $K$. Some $y_t$ is outside $H_X$ and some $y_s$ outside $H_Z$ with $t\ne s$. Otherwise two of the three lie in $J$, of rank at most one modulo $K$. This violates the transfer rule.

### Distinct spans, with one outsider per deficient column

The outside indices of $X,Z$ can differ. Each is inactive in both columns. Now $J$ has rank $n-2$, since deleting the one outsider from $X$ already spans that rank in $J$. Let $A=A_X\cap A_Z$ of size at least $n-3$. Suppose a good $Y$ has $y_t,y_s\notin J$ at distinct indices of $A$. The transfer rule implies that both lie in one hyperplane, say $H_Z$. Indeed, after interchanging the roles of $X,Z$ if necessary, $y_t\notin H_X$ forces $y_s\in H_Z$, so $y_s\notin H_X$ forces $y_t\in H_Z$.

Transfer at $t$ or $s$ separately to $X$. Then $L=H_t(Y)\cap H_s(Y)$ contains $K_Z$. Some $y_q$ is outside $H_Z$ and belongs to $L$, so $L\cap H_Z=K_Z$ has rank $n-3$. Write $h$ for the outsider of $Z$, $g$ for its other inactive index. Thus $z_g\in J\setminus K_Z$. Order $t,s$ so $z_h\notin H_t(Y)$, possible since $z_h\notin L$. Also $H_t(Y)\cap J=K_Z$, because $y_s,y_q$ are independent modulo $J$. Hence $z_g\notin H_t(Y)$.

After the transfer at $t$, both $h,g$ must be inactive in the new deficient column. Its circuit contains $x_t$, so $x_t\in\operatorname{cl}(Y-\{y_t,y_h,y_g\})$. But $x_t\in H_t(Y)\cap J=K_Z\subseteq H_s(Y)$. Intersecting inside the basis $Y$ deletes $y_s$ too, contradicting independence of the resulting rainbow $(n-3)$-set with $x_t$. Hence each good donor contributes at most one outsider in $A$, and each other deficient column none. This gives the contradiction $2(n-3)>n-2$.

### A common span

If two or more columns are deficient, all must now have the same span on each board with sufficient depth. For a fixed deficient $X$, its at least $n-2$ active rows must get outsiders from at most $n-2$ good donors. Each donor covering an active row has just one outsider in total, since transferring it leaves another deficient column untouched, forcing the same span. Equality in the count of active rows forces every donor to be used. This gives at most $n-2$ outsiders against $n$ required.

## 6. Accounting for the nine moves

Depth is the radius within which a nonincreasing sequence cannot achieve a strict drop. A neutral swap consumes one level. Tests of separate possible moves start from the same board, so their depth requirements take a maximum.

| Depth required | Conclusion |
|---:|---|
| 2 | The two exclusions of Section 2 use a transfer and an active-position test. |
| 3 | At rank $n-2$ with a coloop, active entries of every other deficient column belong to $K$, by a swap and Section 2. |
| 4 | Section 3 excludes the coloop case. The longest branch needs two preliminary swaps before the two-move test (1). |
| 5 | The first rule in Section 4 uses one swap before excluding low rank. |
| 6 | Circuit containment uses one exchange before the first rule. |
| 7 | A transfer leaves circuit containment available. |
| 8 | Distinct spans are excluded, including the preliminary exchange at $e$. |
| 9 | One transfer suffices to apply the distinct-spans exclusion to the common-span case. |

Depth at least nine therefore implies $D\le1$. Repeatedly applying the contrapositive proves the bound. The proof uses no computer search.

## 7. Scope and comparison

[Lin, Lemma 2.3 and Proposition 2.1](https://hexagonmath.org/pdf/2612.01857v1) obtains a decrease in at most two moves for deficit at least two in the elementary split setting and proves full completion there. Our nine-move argument uses a hypothesis on rainbow sets and allows matroids outside the split class. No optimality is claimed.

Global girth at least $n-2$ suffices for our hypothesis. For comparison, [Friedman and McGuinness, Theorem 1.2](https://arxiv.org/pdf/1908.01216) with $\beta=3$ gives a lower bound $n-61$ on the packing for $n\ge62$ and disjoint input bases of that girth. Our conclusion includes $n-1$ disjoint rainbow bases and a rank bound on the unused column.

**A separation example.** Take $n\ge7$, $m=n-3$ and $nm$ distinct parameters over a sufficiently large field. Put $u(t)=(1,t,\ldots,t^{m-1},0,0,0)$. In each row use $m$ of these vectors with its own parameters, then three more vectors obtained from its first vector by separately adding the three final coordinate vectors. Each row is a basis by subtraction. Any rainbow $m$ are independent by projection to the first $m$ coordinates. The horizontal vectors alone yield dependent rainbow $(m+1)$-sets.

Each pair of rows gives a four-circuit using their first vectors and their lifts along a common axis. Thus the global girth may be smaller than $n-2$. The horizontals form a connected uniform restriction. The four-circuits connect all lifts to it. The horizontal flat and its extension by all lifts in the first added direction are proper nonempty nested cyclic flats. They are closed by projection onto the unused axes and are unions of circuits. This excludes split matroids by [Ferroni and Schröter, Definition 2.1](https://doi.org/10.1007/s00026-022-00628-w).

*OpenAI systems assisted substantially in the mathematics and writing. External review and priority assessment are pending. Corrections are welcome.*
