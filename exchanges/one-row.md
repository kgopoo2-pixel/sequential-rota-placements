# One distinguished row in any rank

*Unsigned research draft, 18 December 2026. OpenAI systems assisted with discovery, proof development, writing and checks. External review and priority assessment are pending.*

**Theorem.** Let $n$ labelled bases of a rank-$n$ matroid, $n$ at least three, be given as rows. Suppose there is a distinguished row $e$ such that every choice of one occurrence each in $n-1$ different rows including $e$ is independent. Then the entries in each row can be permuted to give $n$ independent columns. The proof also gives a bound of $10b$ same-row transpositions, where $b$ counts the initially dependent columns.

Equal values may be represented by separate parallel occurrences. A span means a matroid closure. All sets consist of labelled occurrences. The notation $F+a$ means the closure of $F\cup\{a\}$. For a column $X=(x_i)$ and a set $A$ of rows, let $X_A=\{x_i:i\in A\}$. An outsider is an entry outside the indicated hyperplane. We use the fact that the intersection of the spans of two subsets of one independent set is the span of their common part. Indeed, the rank of the union and submodularity force the rank of their intersection to equal the size of that part. More generally two distinct flats of rank $d$ containing an independent set of size $d-1$ intersect in its span. Every transversal of at most $n-2$ rows is independent by extension to a transversal of $n-1$ rows including $e$.

Use the $n-1$ rows other than $e$ as the active row set $C$. A column is good if it is a basis and bad otherwise. Choose an arrangement maximizing the number of good columns. Suppose $X$ is bad, and let $H$ be its span. Its entries except any one active $i$ are independent by hypothesis, hence $H$ has rank $n-1$ and is spanned by those entries. In any other bad column every active slot lies in $H$, since swapping in an active outsider would improve the arrangement.

For a column $U$ write $H_i(U)$ for the span of its entries other than $i$, and $G(U)$ for the span of its active entries. For a good column $Y$ write

$$
 S=\{i\in C:y_i\notin H\},\qquad T=C\setminus S,\qquad k=|S|.
$$

A swap of $X$, $Y$ at $i$ is denoted by superscript $i$. All statements below apply to every maximizing arrangement. When a swap is followed by relabelling the bad and good columns for an argument, the row labels are kept unchanged.

## 1. Single swaps

For $i$ in $S$, $X^i$ is good. Thus $Y^i$ must be bad, spanning $H_i(Y)$. In particular $x_i$ belongs to $H_i(Y)$, and for every other active $j$ it lies outside $H_j(Y)$. Indeed, the intersection of the two coordinate hyperplanes of the basis $Y$ is spanned by the $n-2$ remaining labels. Those include $e$, so $x_i$ cannot lie there.

For $j$ in $T$ and $i$ in $S$ we have $x_j$ in $H_i(Y)$. Otherwise the double swap at $i$, $j$ makes $Y$ good since $x_i$ in $H_i(Y)$ is outside $H_j(Y)$ and $x_j$ outside $H_i(Y)$. It also makes $X$ good since the $n-2$ remaining $X$ slots together with $y_j$ are independent in $H$ and $y_i$ is outside. Hence

$$
 X_T\subseteq U=\operatorname{span}(Y_T,y_e).
$$

For $j$ in $T$ when $S$ is nonempty, $x_j$ is outside $H_j(Y)$, since otherwise $x_j$ is in the span of $Y_{T\setminus\{j\}}$ and $y_e$, contradicting independence of a transversal of at most $n-1$ rows including $e$. Thus, if $k$ is positive, the slot of $Y$ at any active row $t$ is outside $H$ exactly when the bad column's $t$ entry cannot be inserted into $Y$. Moreover after an $i$ swap for $i$ in $S$, the bad column $Y^i$ and the good column $X^i$ have the **same $S$** as before. This follows from the conclusions on $H_i(Y)$ and the fact that $y_i$ lies outside it.

## 2. A transition with a third column

Assume $i$ and $j$ are **distinct members of $S$**. Suppose an unchanged third column $Z$ has $z_i$ outside both $H$ and $H_j(Y)$. Then $Z$ is good and

$$
 H_i(Z)=G(Y)=G(X^j). \tag{1}
$$

Indeed swapping $i$ with $Z$ after the $j$ swap forces $y_i$ in $H_i(Z)$. Swapping $i$ with $Z$ instead at the initial board gives a bad $Z^i$ spanning $H_i(Z)$. The original $Y$ is good there, with $y_i$ inside and $x_i$ unable to enter $Y$. By §1, $Y$ has no active outsiders at that board. This gives $H_i(Z)=G(Y)$, both of rank $n-1$. Applying the same reasoning to the reversed transition gives the other equality. At either end of this transition we may swap $i$ from the bad column with $Z$ and obtain a maximizing arrangement with bad column $Z^i$ spanning $H_i(Z)$.

## 3. An exceptional label implies a common hyperplane

Fix $k$ at least two and $i$ in $S$. Write $D=\operatorname{cl}(X_T)$ and set

$$
 P_i=D+x_i+x_e,\quad Q_i=U+y_i,\quad
 R_i=U+x_i,\quad V_i=D+x_e+y_i .
$$

The last two are the analogues of the first two after swapping at $i$ and reversing the pair. Call a row-$i$ label exceptional if it is outside

$$
                  (P_i\cup Q_i)\cap(R_i\cup V_i).
$$

Such a label $z_i$ must belong to a third column $Z$. We claim $H_i(Z)$ contains all active entries of $X$ and $Y$ except possibly one entry indexed by a row in $S$ other than $i$. In addition, a maximizing arrangement with bad $Z^i$ at $H_i(Z)$ is obtainable by changing only $X,Y,Z$ and inserting **either** $x_i$ **or** $y_i$ into $Z$.

Suppose first $z_i$ is outside $P_i$ and $Q_i$. Since $Q_i$ is the intersection of $H_j(Y)$ over $j$ in $S$ other than $i$, choose such a $j$ with $z_i$ outside $H_j(Y)$. At the reversed $j$ edge the good column is $X^j$ and the bad one $Y^j$. Its analogue of $Q_i$ is $P_i$, so choose $l$ in $S$ other than $i$ with $z_i$ outside $H_l(X^j)$. Apply (1) to the transition from $Y^j$, $X^j$ at $l$. This gives

$$
                H_i(Z)=G(X^j)=G((Y^j)^l).
$$

In particular $Z$ is good by §2. If $l=j$ the two active lists here include all active entries of $X$ and $Y$ except $x_j$. If $l$ differs from $j$ they include all except $y_l$. Swapping $i$ with $Z$ at either end of this $l$ transition inserts $y_i$ or $x_i$, respectively, since $j$ and $l$ differ from $i$. If $z_i$ is outside $R_i$ and $V_i$, start instead at the reversed $i$ edge and use the same argument. In the reversed pair the bad and good entries at $i$ are still $x_i$ and $y_i$ respectively, and the other entries exchange roles. The active entries as a set are unchanged and any omitted entry still has index different from $i$.

**Every $i$ in $S$ must have an exceptional label.** First suppose not for a given $i$. The intersections of $P_i$ with $V_i$ and of $Q_i$ with $R_i$ are $D+x_e$ and $U$ respectively, since $y_i$ is outside $H$ and $x_i$ is outside $U$ for $k$ at least two. For clarity, $P_i$ lies in $H$ whereas $V_i$ contains $y_i$ outside $H$, and $R_i$ lies in $H_i(Y)$ whereas $Q_i$ contains $y_i$ outside $H_i(Y)$. Both intersections are forbidden to every row-$i$ label by the distinguished-row hypothesis. The remaining possibilities are $P_i$ intersect $R_i$, and $Q_i$ intersect $V_i$. Here $P_i$ and $V_i$ have rank $|T|+2$ by the distinguished-row hypothesis, and the other two also have that rank by the basis $Y$ and $x_i$ outside $U$. If $P_i=R_i$ then $P_i+Q_i$ lies in $U+x_i+y_i$ of rank at most $|T|+3$. If $Q_i=V_i$ the same bound holds, since $x_e$ then belongs to $Q_i$. Otherwise the two intersections are $D+x_i$ and $D+y_i$, yielding rank at most $|T|+2$. For $k$ at least three these bounds are below $n$, impossible.

**The two possible equalities.** For $k=2$, say $S$ contains $i$ and $j$, we need to exclude both equalities. One has $y_e$ outside $H$. Otherwise $x_i$ in $H_i(Y)$ lies in the span of $U$ and $y_j$, where $U$ lies in $H$ and $y_j$ is outside $H$. This forces $x_i$ in $U$, impossible. Reversing at $j$ gives $x_e$ outside $H_j(Y)$. Thus $P_i$ and $R_i$ differ because $R_i$ contains $y_e$, and $Q_i$ and $V_i$ differ because $Q_i$ lies in $H_j(Y)$ while $V_i$ contains $x_e$. The bound $|T|+2$ is below $n$. This proves the assertion.

**Excluding two outsiders.** We can now rule out $k=2$. In this case $x_i$ cannot belong to $G(Y)$, since then $x_i$, also in $H_i(Y)$, lies in $\operatorname{cl}(Y_T\cup\{y_j\})$. Here $x_i$ and $Y_T$ are in $H$ whereas $y_j$ is outside, forcing $x_i$ in $U$. Thus $G(Y)$ and $G(X^j)$ differ. In the exception proof $l$ must equal $j$, which would make these hyperplanes equal. The same argument applies when starting at the reversed $i$ edge. So there are no exceptions, a contradiction.

**The rank of the active entries.** For $k$ at least three the active entries of $X$ and $Y$ must together have rank $n-1$. Indeed the rank is at least $n-1$ by $Y$. If the rank were $n$, the entry omitted by any exceptional label in the claim above would be a coloop of this set of active entries. If one such coloop is $x_j$ with $j$ in $S$ then all other active x entries belong to $G(Y)$. For every active $l$ choose $h$ in $S$ different from both $l$, $j$. Since $x_h$ belongs to $G(Y)$ but lies outside $H_l(Y)$, it replaces $y_l$ within $G(Y)$. Thus no $y_l$ is a coloop. No x entry other than $x_j$ can be a coloop since $Y_C$ and $x_j$ span the whole matroid. If the putative coloop is $y_j$, reverse at some $h$ in $S$ **different from $j$** to put it in the new bad column. Thus there would be just one possible coloop. Its own row has no exceptional label, a contradiction.

It follows that for $k$ at least three all active entries lie in $G=G(Y)$. Every exceptional label $z_i$ satisfies $H_i(Z)=G$. To see this even if a single label is omitted from the active entries in the claim, if it is $x_j$ the $Y$ basis of $G$ is present. If it is $y_j$, some $x_h$ with $h$ in $S$ other than $j$ replaces it as above. The preparatory swaps left $Z$ unchanged, so by §2 it was already good on the original board. In particular $Z$ has exactly one entry outside $G$, at row $i$.

## 4. Excluding three or more active outsiders

Suppose $k$ is at least three. The hyperplanes $G$ and $H$ differ since $y_i$ is outside $H$ for $i$ in $S$. Thus $L=\operatorname{span} X_C$ has rank exactly $n-2$ and equals their intersection, by independence of any $n-2$ active entries.

Pick an exceptional $z_i$ as above, and consider its column $Z$ at the original board. We show that the $n-2$ active labels of $Z$ other than $i$ span $L$. They are independent and all belong to $G$. It suffices to see that they belong to $H$.

* If $Z$ has no active outsider relative to $H$ this is immediate.
* If $Z$ has at least three active outsiders, §3 applied to $X$, $Z$ shows $G(Z)$ contains $L$. It differs from $G$ because $z_i$ is outside $G$. Hence their intersection is $L$ and all the indicated labels are there.
* Two active outsiders have already been excluded. Suppose $Z$ has just one, at $a$. If $z_e$ is outside $H$, §1 gives $X_{C\setminus\{a\}}$ in the span of $Z_{C\setminus\{a\}}$ and $z_e$. Intersecting with $H$ gives $L=\operatorname{cl}(Z_{C\setminus\{a\}})$. If $z_e$ is inside $H$ instead, swap $a$ between $X$ and $Z$, obtaining a new bad column with the same hyperplane $H$. Indeed all its entries lie in $H$ and removing $a$ leaves $n-1$ independent entries. $Y$ is unchanged with at least three active outsiders, so by §3 all active entries of this new bad column belong to $G$. Again $Z_{C\setminus\{a\}}$ spans $L$. In either case $z_i$ outside $G$ forces $i=a$.

Now use the transfer of §3 inserting **$y_i$** into $Z$. This yields a bad column at $G$ whose active entries have rank $n-1$, because $y_i$ is outside $H$ and the other active entries already span $L$. Relative to this bad column no good column can have at least three active outsiders. Otherwise by §3 the active entries in the good column and bad column together have rank $n-1$ and therefore all lie in $G$, a contradiction. Two outsiders are also impossible and bad columns have none. All columns other than $X,Y,Z$ are unchanged. At the original board $X$, $Y$ had no active entries outside $G$, $Z$ had just one, and we have just shown that each of the $n-3$ remaining columns had at most one. This gives at most $n-2$ active entries outside the hyperplane $G$. But each of the $n-1$ active rows is a basis, a contradiction.

## 5. Final count

Every good column has at most one active outsider relative to $X$. Each of the $n-1$ active rows has at least one, so the other $n-1$ columns are good and have exactly one each. Some such $Y$ also has $y_e$ outside $H$ because the $e$ row is a basis. Let $i$ be its active outsider. The other $n-1$ labels of row $i$ span $H$. Swap $i$. On this new maximizing board the same count gives exactly one outsider per active row. Since $y_i\notin H_i(Y)$, it is the unique outsider in row $i$, so the same $n-1$ labels span the new bad hyperplane $H_i(Y)$. This contradicts $y_e$ outside $H$. The theorem follows.

## 6. An explicit local bound

In fact at most ten moves suffice to increase the number of good columns from any nonterminal placement, with that number nondecreasing throughout. Here every column has rank at least $n-1$, so the total defect is just the number of bad columns. Call a board blocked to depth $r$ if no such improvement of length at most $r$ is available. A neutral move here keeps the number of good columns fixed. After a neutral move from a board blocked to depth $r$, the resulting board is blocked to depth $r-1$. All the following depths are upper bounds.

* The initial bad-versus-bad assertion takes one move. Section 1 takes two, including exchange at a second active index. The preservation of the set $S$ for the reverse orientation follows on the initial board.
* In (1), forcing membership at the other endpoint takes the $j$ swap and an $i$ test. For the conclusion concerning $G(Y)$ we also use §1 following the initial $i$ swap with $Z$, for a total of three. Its reverse costs at most four from the starting endpoint.
* Section 3 invokes (1) after at most two preparatory swaps (possibly the reversal at $i$, then the $j$ swap). Its coloop argument only needs §1 following one reversal. Thus depth six suffices, and the transfer of either specified entry to $Z$ uses at most four swaps. These are the preparations, optionally the $l$ swap, and an $i$ swap with $Z$.
* To transfer **$y_i$**, do not perform the $l$ swap. In either orientation the original $y_i$ is in the good column at the start of the $j$ swap. As $j$ differs from $i$, $y_i$ is in the bad column immediately after the $j$ swap. Use the $i$ swap with $Z$ now. This uses at most three moves. Thus §4 needs at most nine, including §3 invoked after this transfer. The alternative single swap at $a$ only needs one move before §3.
* Section 5 may apply the exclusion of $k$ at least two once more, following a single swap. Depth ten therefore suffices.

Enumerating the words in order of length up to ten gives a finite selector with at most $10b$ moves in total for $b$ initially bad columns. There is no assertion that exhaustive enumeration is efficient. With independence of all rainbow sets of size $n-1$, the [three-exchange proof](three-exchanges.pdf) gives the shorter bound $b+2$ for positive $b$.

## 7. Why the distinguished-row condition is weaker

In rank six put $u(t)=(1,t,t^2,t^3)$ and use the quadratic extension $\mathbf F_{32}(\omega)$ with $\omega^2+\omega+1=0$. In each row choose four distinct $t$ in the subfield, with disjoint sets for different rows. Use $(u(t),w,0)$ for all four. Append the first of these four with 1 added to its penultimate coordinate, and another copy of that first vector with 1 added to its last coordinate. Use $w=0$ on the five active rows and $w=\omega$ on $e$. The row bases follow by subtraction and the Vandermonde determinant.

Any four active entries from distinct rows have an invertible four-coordinate projection over the subfield. Hence the unique linear combination matching the first four coordinates of an $e$ entry uses subfield coefficients. It cannot match the penultimate coordinate. But the first entries in all five active rows together have rank four. In particular neither the all-rainbow-five hypothesis nor ordinary paving follows from the new hypothesis.

For a test outside the scope of this theorem, take $w=0$ on every row. Every rainbow four is independent and there is a dependent rainbow five avoiding each given row. These two examples are reproduced by [the example checker](distinguished.py). They do not establish any unrestricted extension of the theorem.
