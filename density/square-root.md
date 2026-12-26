# A square-root bound for decomposing a labelled matroid square

[Overview](README.md) · [Finite checks](README.md#reproduction) · 26 December 2026

**GC18.** This draft has passed the project's internal review. External review and priority assessment are pending. OpenAI systems assisted with the arguments, exposition and computation.

The proof first reserves a basis through a label with high conditional probability of dependence. A variance estimate controls how the repair changes the expected number of bad columns. Once all conditional probabilities are small enough, a cyclic assignment of marked labels and an exponential moment estimate finish the partition. All logarithms are natural.

## 1. Statement and reduction

Let $n\ge1$ be an integer and let each of $n$ rows be a basis of one rank-$n$ matroid. A label is a pair (row, local ID). On the finite set of occurrences use the rank of the image in the given matroid. This defines a matroid by monotonicity, submodularity and the cardinality bound, even with parallel copies. A word takes one label in each row. Write $t$ for the number of dependent words out of $n^n$.

**Theorem D.** If

$$
\mu=\frac{t}{n^{n-1}}\le\frac{\sqrt n}{100},
$$

the rows admit permutations such that all $n$ columns are bases.

Set aside $s$ disjoint good (independent) words and let $R_i$ be the remaining lists of common size $m=n-s$. The number of rows and the matroid rank are both still $n$. The lists are independent. In their uniform product set

$$
 f=1_{\{\text{dependent word}\}},\quad p=E f,\quad
 \lambda=mp,\quad a_e=E[f\mid X_i=e]\quad(e\in R_i).
$$

Each row has $\sum_{e\in R_i}a_e=\lambda$. With independent uniform row permutations each column is uniform, so the expected count of dependent columns is $\lambda$, initially $\mu$. This counts one per failure regardless of rank loss. At $\lambda<1$ a zero count is possible by integrality. This covers $1\le n<10^4$ including the one-row case. Equality at one is handled below.

For the rest of the proof use

$$
 y=\sqrt n\ge100,\quad x=\log n,\quad C=.01y,\quad T=\lceil .1 y\rceil .
$$

We maintain $\lambda\le C$. At $0\le s<T$, if some $a_e>.2$ we find a good word through it whose deletion reduces $\lambda$ by more than $.1$ and preserves the required ranks. Otherwise we finish by a partition into blocks. Since $.1T\ge C$, $T$ strict drops would force a negative mean. The procedure must finish.

For reference, $T\le .11y$, $s<.1y$, $m-1\ge .99n$, the last because $s+1<.1y+1\le .01n$. Also

$$
 x>9,\qquad x/y<.093,\qquad x^2/y<.85.                    \tag{A}
$$

Indeed $9<\log(10^4)<9.215$ and $x^j e^{-x/2}$ decreases for $x>2j$, $j=1,2$. Throughout the proof terminating decimals stand for exact rationals. The [arithmetic check](square-root/limits.py) bounds $\log t$ for $1\le t\le2$ using $v=(t-1)/(t+1)$ and the first twelve terms of $2\sum_{j\ge0}v^{2j+1}/(2j+1)$. The remaining tail is at most $2v^{25}/(25(1-v^2))$. Use $\log 10=3\log 2+\log(5/4)$. For $0<t<2048$, the bounds $(1+t/2048)^{2048}\le e^t\le(1-t/2048)^{-2048}$ follow by taking logarithms.

## 2. Preserving enough room to complete

Before any deletion choose $T$ disjoint groups, each with $2T+2$ disjoint pairs of rows. They use $4T^2+4T\le .0528n$ rows. At stage $s$ group $s+1$ is current. A pair is intact if its two remaining lists together have rank $n$. All pairs are initially intact. Each deletion must preserve every intact pair in later groups, except possibly the pair containing the prescribed row. Call the pairs subject to this rule protected. Thus at most $s$ pairs of the current group have been damaged. This is a count of pairs, independent of how many labels within a damaged pair have been used. No basis within a pair is fixed.

Fix a prescription $e$ in row $i_0$. Put $H=\{\text{current rows}\}\cup\{i_0\}$, $J=H\setminus\{i_0\}$, $G=[n]\setminus H$, $h=|H|$. Thus $h-1=|J|\in[4T+3,4T+4]$. A prescription in an earlier group or outside all groups costs no future exception. A current prescription leaves one fewer current row for completion. A prescription in a later group can spoil only its own pair if every protected pair is respected. Earlier choices of the prescription may depend on the entire available history. Both rows of each protected pair are in $G$.

**Two removal tests.** For an intact pair $R_i,R_j$, extend $R_j$ to a basis from $R_i$. Only the $s$ added labels could individually be indispensable. Thus at most $s$ first removals in $R_i$ lose rank. After a safe first removal, extend the remaining $m-1$ labels there to a basis using $R_j$. At most $s+1$ second removals in $R_j$ now lose rank. Either row can go first.

**Completion test.** Suppose $I$ is independent, picking $e$ and one label in each row of $G$. For any nonempty $S\subseteq J$ set $d=|J\setminus S|$. If $d\ge s$, one row in $S$ has rank $m\ge n-d$. If $d<s$, then damaged pairs, the prescribed row and rows of $J\setminus S$ can together exclude at most $s+1+d\le2s<2T+2$ current pairs. The lists in $S$ contain an intact pair. Either way

$$
 r\left(I\cup\bigcup_{i\in S} R_i\right)\ge n-d=|I|+|S|.
$$

For $S=\varnothing$ use independence of $I$. In contraction by $I$ the union of every subfamily has rank at least the size of that subfamily.

For completeness, this condition supplies independent representatives. Induct on the number of lists, with zero or one immediate. For a nonempty proper tight subfamily take representatives by induction. Their independent set $B$ spans the tight union $U$. For a remaining union $V$ of $l$ lists, $r(B\cup V)=r(U\cup V)\ge |B|+l$ by closure and the test on the combined family. Contract $B$ and apply induction. If no such tight subfamily exists, take any nonloop from one list and contract it. All nonempty subfamilies left had at least one unit of slack and lose at most one rank. In each case the rank formula $r_{/B}(V\setminus B)=r(B\cup V)-|B|$ gives the test and lifts the representatives to an independent set with $B$. Applying this argument to the lists of $J$ completes the column. The contraction is local to this test. After a deletion all ranks are taken in the original matroid.

## 3. A column from a partial sample

Suppose $a_e>.2$. Freeze the residual board and the prescription. Draw independent uniform letters $Y_i$ for $i\in G$. From this sample produce a basis $Z=Z(Y)$ by deterministic choices, breaking ties by fixed label orders. The test word $X$ on the whole residual product is independent of $Y$.

Let $B$ be the event that $Y$ is dependent. Then $P(B)\le p$ since every full extension of such a sample is dependent. On $B$ start anew **from the fixed label** $e$ and fill all of $G$ by the greedy rule below. Do not draw another sample. Count this case separately by setting the charged set of erasures $D_Y=\varnothing$ on $B$.

On $B^c$ insert $e$ in $Y$. If a circuit appears, erase one other member. There is at most one circuit since two would both contain $e$ and eliminate it to give a circuit in $Y$. The label $e$ is a nonloop. Also erase both original choices of any protected pair where removing those choices from its lists would lower the union rank. Test the original choices even if a circuit has already been hit. Let $D_Y$ be the union of these erased rows with the circuit erasure. The kept labels with $e$ are independent.

Fill each missing row of $G$ with a rank-increasing choice whose proposed removal still allows the required pair rank. A safe pair with both entries kept needs nothing. If just one is kept, deleting it alone preserves rank by monotonicity. Use the second removal test for its partner. When both are absent, use first and second tests in order, including during the construction on $B$. Unprotected rows have no pair constraint. Since all $|J|$ final rows remain unfilled, the independent set before each choice has size at most $n-|J|-1$. Its closure meets an independent row list in at most this many labels. Thus the number of rank-increasing choices is at least

$$
m-(n-|J|-1)=|J|+1-s\ge4T+4-s>s+1.
$$

The pair test cannot rule out all of them. Complete $J$ by Section 2. This constructs a good $Z$ through $e$ for every sample, with every protected pair intact after deletion.

For the original uniform choices in each protected pair the failure probability is at most $(2s+1)/m$ by the successive tests. Counting even failures on $B$ in an upper bound and allowing one erasure for the circuit gives

$$
 d=E|D_Y|\le1+.053n(2s+1)/m
 \le y\bigl(.01+.053\cdot .21/.99\bigr)<.022y.                  \tag{B}
$$

This bound needs neither independence from $B$ nor disjointness of the circuit and pair repairs.

## 4. Charging adaptive changes on the test word

Write $\beta=1-1/m$, $A=\{f(X)=1,\ X_{i_0}\ne e\}$ and $z=\lambda-a_e$. Thus $P(A)=z/m$. For each $i\in G$ and each $t\in R_i$ define

$$
 q_i(t)=P_Y(i\in D_Y\mid Y_i=t),\qquad W(X)=\sum_{i\in G}q_i(X_i).
$$

The choice of erased rows can depend on all of $Y$. The functions $q_i$ are fixed before testing with $X$, whose coordinates are independent. Hence

$$
 E W=d,\qquad \operatorname{Var}W=\sum_{i\in G}\operatorname{Var}(q_i(X_i))\le d
$$

because $0\le q_i\le1$ and $X_i$ has the same marginal as $Y_i$. Conditional on $X$, the chance that $i$ is erased and that $Y_i=X_i$ is exactly $q_i(X_i)/m$. Thus the cost of all charged matches satisfies

$$
 m E\left[1_A\sum_{i\in D_Y}1_{\{X_i=Y_i\}}\right]
 =E[1_A W]\le u+\sqrt u,\qquad u=zd/m .                         \tag{C}
$$

Indeed the product of the means is $u$ and the covariance is at most $\sqrt{P(A)(1-P(A))d}$. This retains the correlation between the failure test and the propensity for the matched letter to be erased.

For any fixed output column, full avoidance by $X$ has probability $\beta^n>0$. Conditional on that event, every word remaining after its removal has mass $m^{-n}/\beta^n=(m-1)^{-n}$. Consequently the new mean is

$$
 \lambda'(Z)=(m-1)\beta^{-n} P_X(f(X)=1,\ X_i\ne Z_i\text{ for every }i).
$$

This event requires $A$. On $B^c$, avoiding $Z$ entails either avoiding the original $Y$ on $G$ or matching it on at least one charged row. For every $X$ the first event has unconditional probability $\beta^{n-h}$ over $Y$. Charge the entire $B$ separately, independently of $A$. Using a union bound and (C),

$$
 E_Y\lambda'(Z)\le
 (m-1)\beta^{-n}\left(\frac{z}{m}\beta^{n-h}+\frac{z}{m}p+\frac{u+\sqrt u}{m}\right)
 = z\beta^{1-h}+\beta^{1-n}(zp+u+\sqrt u).                     \tag{D}
$$

All $h$ omitted rows have been paid for. We never divide by $z$ or condition on an output occurring with zero probability.

From (B), $u\le .00022/.99<.015^2$ and $zp\le C^2/m<.00011$. Since $-\log\beta\le 1/(m-1)$, we have $\beta^{-n}\le e^{100/99}<3$. Also $h-1\le .48y$. With $v=(h-1)/(m-1)\le .48/99<1/2$, $e^v-1\le2v$ by comparison with the geometric series. Hence

$$
 z(\beta^{1-h}-1)\le2C v\le .0096/.99<.01.
$$

The right side of (D) is less than $z+.01+3(.00011+.00023+.015)<z+.06<\lambda-.1$. Some actual $Z$ in this finite distribution meets the strict drop. Set aside only that column. Its labels are removed once and the pair invariant holds for every possible next prescription.

## 5. Deterministic placement when $a_e\le .2$ throughout

This part works for any bad family with the stated residual parameters. Use $k=\lceil y\rceil$ blocks. Write $m=kq+l$, $0\le l<k$. Use $l$ widths $q+1$ followed by $k-l$ widths $q$ in each row. Any one width $b$ satisfies

$$
 y\le k\le1.01y,\qquad .97y\le b\le1.01y,\qquad p\le1/(99y).
$$

Indeed $.99/1.01-.01>.97$ and $y\ge100$.

Mark every label with $a_e>1/x$. For any $l'$ selected marks, let $N$ count their occurrences in a uniform word. Pointwise $1_{\{N>0\}}\ge N-\binom N2$. Multiply by $mf$ and average, using the fact that a pair of distinct labels has joint probability either zero in one row or $m^{-2}$ in two rows. This gives

$$
 \sum_{\text{selected}}a_e\le\lambda+\binom{l'}2/m.
$$

If there were $\lceil .011yx\rceil$ marks, use just this many. Their weight exceeds $.011y$, whereas the pair correction is at most
$(.0122yx)^2/(1.98 n)<.0001y$ by (A) and $yx>900$. This contradicts $\lambda\le .01y$. Applying the same inequality to the full marked set now gives

$$
 M=\#\{\text{marks}\}\le .011yx,\qquad \sum_{\text{marks}}a_e\le .0101y. \tag{E}
$$


**One arrangement for the whole range.** Sort the marks in nonincreasing order of $a_e$, with a fixed rule for ties. Assign them successively to blocks $1,\ldots,k,1,\ldots$ in that order. In any given block the first assigned weight is at most $.2$. Each subsequent weight is at most the average of the preceding $k$ weights in the sorted list. For this block those groups of $k$ are disjoint. Thus if it receives $r$ marks then

$$
 \sum_{\text{here}}a_e\le .2+.0101y/k<.211,\qquad
 r\le 1+M/k\le 1+.011x .
$$

The two controls together will handle variable widths without changing methods at $10^8$. In particular

$$
 r/y<.0111,\qquad rx/y<.103,\qquad M/m<.0011                    \tag{F}
$$

by (A) since $.01+.011\cdot .093<.0111$, $.093+.011\cdot .85<.103$ and $.011\cdot .093/.99<.0011$.

Let $r_i$ be the number assigned here from row $i$ and $M_i$ its total number of marks. They fit even if all $r$ marks come from one row. The unmarked widths $b_i=b-r_i$ are at least $.95y$, and over all blocks they sum in each row to $m_i=m-M_i$. In particular $m_i\ge b_i>0$. Place each row's marks in distinct slots of their assigned blocks. Independently permute its unmarked labels among the slots left over, independently across rows. For each fixed block the unmarked lists $B_i$ are independent uniform subsets of sizes $b_i$ from their $m_i$-element populations. Different blocks need no independence.

## 6. The unmarked product and replacement functions

Let $E_0$ denote the uniform mean on the product of all unmarked lists. On this product let $f_0$ be the restriction of $f$, and $f_e$ its value when the coordinate of a specified mark $e$ is replaced by $e$. Thus $f_e$ ignores the argument in that row. Put $p_0=E_0 f_0$ and $p_e=E_0 f_e$. A uniform residual word avoids all marks with probability at least $1-M/m$. The same lower bound holds for avoiding marks in **other** rows given any one symbol. Because $1/(1-.0011)<1.002$,

$$
 p_0\le1.002p<.0102/y,\quad
 E_0[f_0\mid X_i=u]\le1.002/x,\quad
 p_e\le1.002a_e,\quad \sum_{\text{marks}}p_e\le .0102y.          \tag{G}
$$

The second bound is for unmarked $u$. All these claims follow by dividing the appropriate joint probability by the lower bound for the corresponding conditioning event.

For this block define $U=\sum_{\text{here}} f_e$ and $F=bf_0+U$. Then $0\le U\le r$, $E_0 U<.212$, and $E_0 U^2\le r E_0 U$. Write $E_B$ for averaging over the unmarked block subsets and $p_B$ for the bad probability over the full block. One can sample a uniform full-block word by drawing its unmarked word first, then independently in each row keeping that letter with probability $b_i/b$ or replacing it with each of the $r_i$ assigned marks with probability $1/b$. Thus the contribution to $bp_B$ from zero and one mark is exactly

$$
 b\left(\prod_i (b_i/b)\right)E_B f_0+
 \sum_{\text{here }e}\left(\prod_{i\ne i(e)} (b_i/b)\right)E_B f_e,  \tag{H}
$$

where $i(e)$ is the row of $e$ and each product is of the ratios. This is at most $E_B F$. Marks in the same row are mutually exclusive. A pair in different rows is sampled with probability $1/b^2$. By (F),

$$
 bp_B\le E_B F+\frac{\sum_{i<j}r_i r_j}{b}
 \le E_B F+\frac{r(r-1)}{2b}< E_B F+.001                         \tag{I}
$$

because the correction is zero for $r=0$ and otherwise at most $.011\cdot .103/1.94$. In particular imposing the same unmarked width in all rows is unnecessary.

## 7. Fluctuations under independent row sampling

Use a product with row sizes $m_i$ and means $E_0$ as above. All norms in this section use uniform probability. The random subsets are independent by row and have specified sizes $b_i\ge1$. Write $\mathbb E$ for expectation over the subsets.

### Exact diagonalization of the averaging map

For a function $g$ let $P_i$ average over its $i$th coordinate keeping the others fixed. These are commuting orthogonal projections. The summands

$$
 g_S=\prod_{i\in S}(1-P_i)\prod_{i\notin S}P_i\, g
$$

are mutually orthogonal and sum to $g$. Write $z_i^g(u)=E_0[g\mid X_i=u]-E_0g$ and $W_1(g)=\sum_i E_0(z_i^g)^2$. These $z_i^g$ are precisely the singleton terms. Thus

$$
 E_B g=E_0g+L_g+R_g,\qquad L_g=\sum_i\frac1{b_i}\sum_{u\in B_i}z_i^g(u)
$$

with $R_g$ collecting orders at least two. Let $A_i$ be the single-row subset average. Its adjoint under uniform measures averages over subsets containing the specified label, by double counting. Hence $A_i^*A_i$ has diagonal $1/b_i$ and off-diagonal $(b_i-1)/(b_i(m_i-1))$ for $m_i>1$. It acts on centered functions by
$\rho_i=(m_i-b_i)/(b_i(m_i-1))\in[0,1/b_i]$ and fixes constants. For $m_i=1$ put $\rho_i=0$, as there is no centered part. The product averaging operator factors by rows. Applying its Gram operator to the high orders gives

$$
 \mathbb E R_g^2=\sum_{|S|\ge2}\|g_S\|^2\prod_{i\in S}\rho_i
 \le E_0 g^2/(\min_i b_i)^2 .                                  \tag{J}
$$


### Exponential moments and a bound by tilting

Let $v_i$ be row scores of mean at most zero with $v_i\le D$ for a common $D>0$. Write $\phi(a)=\exp(a)-1-a$. For $t>0$,

$$
 \log\mathbb E\exp\!\left(t\sum_i\sum_{u\in B_i}v_i(u)\right)
 \le \phi(tD)D^{-2}\sum_i b_i E_0 v_i^2.                       \tag{K}
$$

To prove this, in a positive list of weights $w_i$ expose the first of $b$ distinct uniform draws. The conditional mean of the remaining product given first index $i$ decreases as $w_i$ increases. Indeed, excluding a larger weight leaves a smaller one at the single position that differs in the two remaining lists. Couple the same indices in those lists. Consequently the covariance of the first weight with the remaining product is nonpositive, by averaging products of differences over two independent first indices. Induction bounds the mean product by the $b$th power of the arithmetic mean. Apply this in each row to $\exp(t v_i)$. Pointwise,
$\exp(tv)\le1+tv+v^2\phi(tD)/D^2$ for $v\le D$ since the quadratic coefficient is $t^2\int_0^1(1-u)e^{utv}\,du$, increasing in $v$. Average, apply $\log(1+w)\le w$, and add over independent rows.

We need $W_1(f_0)\le1.7p_0/x$. This is immediate for $p_0=0$. Otherwise take $D=1.002/x$, $L_0=\log(1/p_0)>x/2+4.5$ by (G), and put $S=\sum_i z_i^{f_0}(X_i)$, $W=W_1(f_0)$. The summands are independent, centered and bounded above by $D$. Orthogonality gives $E_0[f_0 S]=W$. Applying Jensen on the event $f_0=1$, then (K) with one symbol per row, yields

$$
 \log p_0+tW/p_0\le\log E_0 e^{t S}\le \phi(tD) W / D^2.
$$

Choose $t=D^{-1}\log(D/p_0)$. The inequality

$$
 \log x+1\le(3/8)(x/2+4.5)
$$

holds at $9$ and persists since $1/x<3/16$. Hence $\log(D/p_0)-1\ge5L_0/8>0$. Since $\phi(tD)\le D/p_0$, rearranging gives

$$
 W\le\frac{D p_0 L_0}{\log(D/p_0)-1}\le1.6D p_0<1.7p_0/x.       \tag{L}
$$

This estimate avoids a lower bound on $p_0$.

## 8. Simultaneous success

Use (J)–(K) with the block-dependent $F=bf_0+U$. The linear part $L_F$ sums the scores $v_i=z_i^F/b_i$. They have zero mean and are at most

$$
 \frac{1.01y\cdot1.002/x+r}{.95y}
 \le\frac{1.01\cdot1.002+.103}{.95x}<1.18/x.
$$

Writing $V=\sum_i b_i E_0 v_i^2$, the triangle inequality for the singleton projection and (L) give

$$
 \sqrt V
 \le\sqrt{W_1(F)/(.95y)}
 \le\frac{b\sqrt{1.7p_0/x}+\sqrt{r E_0U}}{\sqrt{.95y}}
 \le\frac{.137+.152}{\sqrt{x}},\qquad V<.084/x .
$$

For the squares of the two coefficients use $1.01^2\cdot1.7\cdot.0102/.95<.137^2$ and $.103\cdot.212/.95<.152^2$. In (K) put $D=1.18/x$ and $t=1.7x$. Then

$$
 \log\mathbb E e^{tL_F}\le .084x\,\phi(2.006)/1.18^2<.27x,\qquad
 P(L_F\ge .53)\le n^{-.631}.
$$

The tail bound uses $1.7\cdot .53-.27=.631$.

For the remaining terms use $F^2\le2b^2 f_0+2U^2$. The unmarked product is common to all blocks, and each marked label contributes its $p_e$ once. By (F), (G) and (J), summing over blocks gives

$$
 \sum_{\text{blocks}}\mathbb E R_F^2
 \le\frac{2k(1.01y)^2p_0+2(.0111y)\sum_{\rm marks}p_e}{(.95y)^2}
 \le\frac{2(1.01^3+.0111)\cdot.0102}{.95^2}<.024 .
$$

The probability that some block has $L_F\ge .53$ or $R_F\ge .24$ is therefore at most

$$
 k n^{-.631}+.024/.24^2
 \le 1.01\exp(-.131\cdot9)+.024/.24^2<4/5 .
$$

This sum of marginal probabilities requires no independence between blocks. Fix a division avoiding all these events. In every block (I) now yields

$$
 bp_B<.011+.212+.53+.24+.001<1
$$

using $bp_0\le1.01\cdot.0102<.011$. Within each block permute all its labels, including the marked ones, independently by row. Since the expected number of failures there is $bp_B$, a choice exists with none. Make such a choice separately in each block. Concatenate and prepend the previously retained columns. Each original occurrence appears once in its own row, and each column is independent of size $n$ in the given matroid. This proves D. $\square$

## 9. Scope

The block conclusion proved here applies to any forbidden set of words with $n\ge10^4$, $.99n\le m\le n$, $mp\le\sqrt n/100$ and $\max a_e\le .2$. The full theorem uses matroid structure in Sections 2–3 to reach this regime or to finish earlier. No bound on exchange paths, computational complexity of evaluating the scores or unrestricted decomposition follows.
