# Six bases in characteristic three

[Research overview](README.md) · [한국어 요약](ko.md) · [Finite checks](README.md#reproduce-the-finite-checks)

**Computer-assisted proof draft for independent review.** The claim concerns vector spaces. The first four bases may be inspected together. The final two arrive one at a time.

## 1. Statement and a criterion for the last two bases

Let $K$ be any field of characteristic three. Given four labelled bases of $K^6$, one can arrange them as rows, keeping the first row in its original order, so that the following holds.

* For **every** fifth basis one can choose a permutation of that row.
* For **every** sixth basis one can then permute it so that all six columns are bases.

In particular, any six such bases admit a rainbow basis partition. The fifth permutation is chosen before the sixth basis is known. The argument gives no bound on the rank deficit along a path of swaps.

Index slots and destinations by $I=\lbrace 0,1,2,3,4,5\rbrace$. For $0\le r<4$, the columns of $X_r$ are the six original vectors $v_{r,s}$ of row $r$. A placement $d$ consists of four permutations $d_r$ of $I$. Column $j$ takes original slot $d_r(j)$ from row $r$. All slots keep their labels, even when vectors agree across rows. Define

$$
\Omega_j(x,y)=\det[v_{0,d_0(j)},v_{1,d_1(j)},v_{2,d_2(j)},v_{3,d_3(j)},x,y],
\qquad
q_d(X)=[t_0\cdots t_5]\det\left(\sum_{j\in I}t_j\Omega_j\right).
$$

The matrix of an alternating form satisfies $x^T\Omega_j y=\Omega_j(x,y)$. A common reordering of the six positions preserves $q_d$, so take $d_0=\mathrm{id}$.

**It suffices to find a placement with $q_d(X)\ne0$.** Let $B$ have columns $b_0,\ldots,b_5$ from the fifth basis. Expand the rows of $B^T\sum_j t_j\Omega_j$ by multilinearity and take the coefficient using every $t_j$ once. Reordering the selected rows into destination order gives

$$
(\det B)q_d(X)=\sum_{\pi\in S_6}\operatorname{sgn}(\pi)\det N_\pi,
\qquad
(N_\pi)_{j,*}=\Omega_j(b_{\pi(j)},-).
$$

Fix any term with $\det N_\pi\ne0$. When the sixth basis $C$ arrives, the matrix $N_\pi C$ is invertible. One permutation term in its determinant is nonzero. Its six factors are exactly the six column determinants for the resulting arrangement. The last-two-rows expansion also appears in the proof of [Ercan, Theorem 15.4](https://arxiv.org/html/2612.11180v1), in a different setting. Here the main task is to obtain the required nonzero coefficient for the first four rows.

The rest of the proof constructs a formal polynomial identity

$$
\sum_O w_O P_O(X)=D(X),
\qquad D(X)=\prod_{r=0}^3\det X_r
\quad\text{over }\mathbb F_3,
$$

where each $P_O$ is a signed sum of placement polynomials $q_d$. For four bases the right side is nonzero in $K$. Thus for each input over each such $K$, finite or infinite, at least one placement has nonzero mixed coefficient.

## 2. The signed sums

Use two permutation groups.

* $H$ consists of the 20 affine permutations $s\mapsto as+b$ of the first five positions modulo 5, fixing slot 5. The modulus 5 concerns slot labels only.
* $R$ consists of the eight permutations preserving the partition of the rows into pairs $(0,1)$ and $(2,3)$, allowing the pairs to be interchanged.

On the 24 slots, $G=H^4\rtimes R$ acts by independent slot permutations within rows and by permutations of the rows. Its sign character is $\chi(h,\rho)=\prod_r\operatorname{sgn}(h_r)$ because each row has even length.

For a normalized placement $d$, take the set $O(d)$ of all distinct normalized placements obtained as

$$
\widetilde d_r=h_r\circ d_{\rho(r)}\circ k,
\qquad k=d_{\rho(0)}^{-1}\circ h_0^{-1}.
$$

The common right factor restores the original order of row zero. Put

$$
P_O(X)=\sum_{d\in O}\left(\prod_r\operatorname{sgn}(d_r)\right)q_d(X).
$$

The [certificate](data/certificate.json) gives each selected orbit by the three remaining permutations of a representative and a weight of 1 or 2. All other orbits have weight zero. A placement contributes once, even when several group elements give it. Distinct placements with equal input vectors still contribute separately.

Two transformation laws explain the choice of sums.

1. Each $q_d$ is an integer polynomial multilinear in the 24 vectors, since extracting the coefficient uses each form once. A common change of coordinates $g$ replaces $\Omega_j$ by $(\det g)g^{-T}\Omega_j g^{-1}$. Hence $P_O(gX)=(\det g)^4P_O(X)$.
2. Permuting the four rows multiplies each form by the same sign, whose sixth power is one. Reordering all destinations multiplies the product of permutation signs by $\operatorname{sgn}(k)^4=1$. Reindexing the orbit sum under a slot permutation in $G$ therefore multiplies it by $\chi$.

Both laws also hold for $D$.

For enumeration, the 720 permutations split into 36 sets $Hp$. For each $\rho\in R$ and $h\in H$, record the triple of sets containing $d_{\rho(r)}d_{\rho(0)}^{-1}h$ for $r=1,2,3$. Deduplicate these triples within the orbit. The independent left factors recover all $20^3$ placements per triple. The 36 selected orbits together contain 29,928,000 normalized placements.

## 3. Why 124 coordinates suffice

Work temporarily over $\mathbb C$. Let $U$ consist of all 24-linear forms obeying the two laws above. Its dimension is the multiplicity of $\det^4$ in the $\chi$-subspace of $(\mathbb C^6)^{\otimes24}$. Indeed the projection onto that subspace is the signed group average, which commutes with the common coordinate change. Complete reducibility over $\mathbb C$ gives the multiplicity interpretation.

For a permutation $s$ of the slots write $\nu(s)$ for its list of cycle lengths. The trace of $s$ composed with a diagonal coordinate change is $\prod_{a\in\nu(s)}\sum_i x_i^a$, since a fixed basis tensor uses one axis on each cycle. Put $\Delta=\det(x_i^{6-j})_{1\le i,j\le6}$. The Weyl character formula gives

$$
\dim U=\frac{1}{|G|}\sum_{s\in G} \chi(s)
[x_1^9 x_2^8 x_3^7 x_4^6 x_5^5 x_6^4]\,
\Delta\prod_{a\in\nu(s)}\sum_{i=1}^6 x_i^a.
$$

Indeed multiplying a Schur character by $\Delta$ gives an alternant. The displayed strictly decreasing exponents pick out exactly the partition $(4,4,4,4,4,4)$. See [Etingof et al., §§4.15 and 4.21](https://arxiv.org/pdf/0901.0827).

A row cycle of length $m$ contributes the cycle lengths of a uniform element of $H$, each multiplied by $m$. This follows by composing the $m$ independent slot permutations around the cycle. The four types in $H$ are $1^6$, $1\cdot5$, $1^2\cdot4$ and $1^2\cdot2^2$, with counts $1,4,10,5$. Different row cycles are independent.

| Row cycle lengths | Count in $R$ | Signed coefficient averaged over $H^4$ |
|---|---:|---:|
| 1, 1, 1, 1 | 1 | 782 |
| 1, 1, 2 | 2 | 14 |
| 2, 2 | 3 | 54 |
| 4 | 2 | 10 |

The weighted average is $(782+2\cdot14+3\cdot54+2\cdot10)/8=124$. [The dimension computation](dimension.py) expands the alternant, subtracts its exponents from the target and assigns each cycle to a variable with enough remaining degree. It checks all 80 resulting cycle types against the transposed rectangle $(6,6,6,6)$, which absorbs the sign character. All divisions here take place in characteristic zero.

## 4. The finite certificate

A diagram $L$ assigns the 24 slots to four groups of six. Form $B_L$ as the product of their four determinants, with columns in each group sorted by the pair (row, slot). Use the integer polynomial

$$
A_L(X)=\sum_{\rho\in R,\ h\in H^4}\chi(h,\rho)
 B_L\big((v_{\rho(r),h_r(s)})_{r,s}\big).
$$

This sum counts every group element. Reindexing verifies the slot law, and the four determinants give the coordinate law. Thus $A_L$ also belongs to $U$ after extending scalars to $\mathbb C$.

The certificate contains 124 diagrams in `bracket_slots` and 124 arrays $u^i$ in `axis_word_tests`. An array specifies the substitution $v_{r,s}=e_{u^i_{r,s}}$ of standard coordinate vectors. Write $E_{i\ell}=A_{L_\ell}(u^i)$ and $T_{iO}=P_O(u^i)$ using this convention. Some test arrays have repeated axes within a row. Those arrays legitimately evaluate the polynomials even though they are outside the basis hypothesis.

| Computation | Value |
|---|---:|
| Entries of $E$ | 15,376 |
| $\det E\pmod 3$ | 2 |
| Entries of $T$ | 4,464 |
| Rows satisfying $\sum_O T_{iO}w_O=D(u^i)\pmod 3$ | 124 of 124 |
| Multiplicities of the targets 0, 1, 2 | 24, 37, 63 |

**Separation argument.** Make an integer matrix of formal monomial coefficients. Its 161 columns correspond to the 124 auxiliary polynomials $A_L$, the 36 sums $P_O$ and $D$. Over $\mathbb C$ its rank is at most 124 by Section 3. Every minor of order 125 is therefore the integer zero, so reduction modulo 3 preserves the upper bound. Evaluation on the 124 arrays is linear on this reduced column space. The invertible matrix $E$ shows that the image has dimension 124. Hence evaluation is injective on this space.

The difference $\sum_O w_OP_O-D$ lies in that space and has zero evaluation on all 124 arrays. This proves the formal identity in Section 1. The argument requires no complete reducibility in characteristic three and makes no assumption about the dimension of all modular invariants.

## 5. Recomputing the tables

From the repository root, run the quick check with Python 3.10 or later and assertions enabled.

```sh
python3 -B research/check.py
```

The quick check reconstructs the cosets and character calculation. It uses stored evaluations for $E$ and $T$, so it cannot by itself certify their generation. To regenerate both tables from the certificate with a C++17 compiler, run

```sh
python3 -B research/check.py --rebuild
```

* [Bracket evaluations](brackets.cpp). For each of the eight row permutations, split the four positions into the first and last two. A determinant vanishes if its group repeats an axis. For each half, accumulate signed counts by the four sets of used axes. Combine complementary sets, accounting for inversions within each half and across the two halves.
* [Placement evaluations](prefix.cpp). At a fixed test array enumerate original permutations. Discard a placement if a column repeats an axis. Otherwise the form in column $j$ is a signed elementary alternating form on the missing pair $a_j<b_j$. Its sign is the sign of the four input axes followed by $a_j,b_j$. Each axis occurs four times across the test array, so each is missing twice. A pair can thus occur at most twice. Base-three digits of pair multiplicities uniquely encode the multiset used for caching after extracting the column signs.
* For the mixed coefficient, square the Pfaffian of the sum of forms. Each partition of the six positions into two triples contributes twice the product of their signed matching coefficients. A matching coefficient is zero unless its three pairs cover all six axes, in which case it is the sign of the concatenated pairs. The implementation compares this with a determinant expansion over the 64 orientations of the six pairs, keeping the orientations in which both lists of endpoints are permutations. The sign includes both permutation signs and a minus for every reversed pair. Multiply by the extracted column signs and by the placement sign to obtain the contribution to $T$.

A completed check requires agreement of the two character calculations, the determinant and all 124 weighted equations. For a full replay, both generators must also finish and reproduce every table entry. Any disagreement or interrupted run leaves the corresponding step unverified.

Independent review of the group action, the character bound and both generators is welcome. In characteristic two the determinant of the alternating matrix is still a squared Pfaffian, but every exponent in that square is even. The coefficient $q_d$ then vanishes identically, so this criterion gives no conclusion there.
