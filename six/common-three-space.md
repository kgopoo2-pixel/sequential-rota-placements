# Six bases and a common three-dimensional subspace in characteristic two

*Unsigned, AI-assisted proof draft, 18 December 2026. This draft has not undergone external peer review. No priority is claimed.*

**Theorem.** Let $V$ be a six-dimensional vector space over any field $K$ of characteristic two. Given six bases as rows, suppose three rows each contain three vectors in the same three-dimensional subspace $T$. The entries within each row can be permuted so that all six columns are bases of $V$.

Each occurrence retains its row and original position, even when different rows repeat a vector or an entire basis. The other three rows are arbitrary. In particular, all three may avoid $T$ entirely. This is a sufficient condition for Rota's basis conjecture in dimension six. The construction can use all six rows at once.

## A two-sided selection lemma

**Lemma.** Let $W$ have dimension three over a field $K$ of characteristic two. Each cell of a $3\times3$ square has its own finite list of pairs $(v,\alpha)\in W\times W^*$. Write $v\alpha$ for the map $x\mapsto v\alpha(x)$. Suppose that in each cell the listed maps span a space containing $I_W$. One can select a pair in each cell so that the covectors in every row form a basis of $W^*$ and the vectors in every column form a basis of $W$.

One may prescribe a single listed pair in a single cell provided $\alpha(v)\ne0$. In that cell the span assumption may then be omitted.

In particular, three bases of $W$ can be arranged in three basis columns. In every cell of a row use the same three pairs, matching each basis vector with its dual covector. Their maps sum to $I_W$. Row independence of the selected covectors forces all three labels to occur once.

## From the lemma to six bases

Put the three specified rows first. In each, the three entries in $T$ form a basis of $T$ and the others project to a basis of $V/T$. Apply the three-dimensional consequence twice. Arrange the entries in $T$ so that each of the first three columns spans $T$. Arrange the others so that each of the last three columns projects to a basis of $V/T$. In each of the last three columns $j$, the actual first three vectors span a complement $H_j$ of $T$. Let $\pi_j$ be projection onto $T$ along $H_j$. The three complements may differ.

For each remaining row $r$, write its basis as $(x_{ri})_{i=0}^5$ with dual $(f_{ri})_{i=0}^5$. In column $j$ of the last group give row $r$ the six choices $(\pi_j x_{ri}, f_{ri}|_T)$. The lemma applies with $W=T$ since

$$
\sum_{i=0}^5 (\pi_j x_{ri})(f_{ri}|_T)
= \left.\pi_j\left(\sum_{i=0}^5 x_{ri}f_{ri}\right)\right|_T
= I_T.
$$

Column independence in $T$ completes each $H_j$ to a basis of $V$ using the actual chosen vectors. Row independence of the restricted covectors ensures that each row uses three distinct labels. The span of its unused vectors is the common kernel in $V$ of the three chosen dual covectors. This kernel meets $T$ trivially, so the unused vectors project to a basis of $V/T$. Arrange these three quotient bases by the same three-dimensional consequence and put the original vectors in the first three columns. This proves the theorem subject to the lemma.

After fixing the first three rows as above, we can even prescribe one entry in the lower right square whenever $f_{ri}(\pi_j x_{ri})\ne0$. At each such position at least one label qualifies, since the trace of the displayed sum is $1$.

The construction is finite given field operations and zero tests. If necessary, find $T$ by testing spans of triples from individual rows. For the lower right square one can enumerate at most $(6\cdot5\cdot4)^3$ choices of ordered triples of labels and test both independence conditions. Each ordinary three-dimensional step needs at most $(3!)^2$ trials after a common column permutation fixes one row.

## Three determinant identities

Number the rows and columns of the square from $0$ to $2$. Choose a basis of $W$ and its dual. Define a scalar on nine endomorphisms by multilinear extension from

$$
\mathcal D((v_{ij}\alpha_{ij})) =
\prod_{i=0}^2 \det(\alpha_{i0},\alpha_{i1},\alpha_{i2})
\prod_{j=0}^2 \det(v_{0j},v_{1j},v_{2j}).
$$

Separate linearity in each vector and covector gives this extension via $W\otimes W^*=\operatorname{End}(W)$. The volume factors for the basis and its dual cancel under a change of basis. In characteristic two, row and column permutations preserve the scalar. Transposing the square and all nine matrices together also preserves it.

Write $t_A=\operatorname{tr}(A)$ and $P_A=A+t_AI_W$. Use a subscript to place a matrix in a cell and fill all unmarked cells with $I_W$. We need the following identities.

$$
\begin{aligned}
\mathcal D(X_{00},Y_{11})
 &=t_Xt_Y+\operatorname{tr}(XY),\\
\mathcal D(X_{00},Z_{01},Y_{12})
 &=\operatorname{tr}((XZ+ZX)Y)\\
 &\quad+\operatorname{tr}(XY)t_Z+\operatorname{tr}(ZY)t_X,\\
\mathcal D(X_{00},Z_{01},Y_{11})
 &=\operatorname{tr}(P_X P_Y Z).
\end{aligned}
$$

**Verification by hand.** First take rank-one arguments with linearly independent input covectors. Make those covectors the first coordinate covectors in the displayed argument order. Expand the output vectors in that basis. A matrix unit with input $a$ and output $b$ is $e_b e_a^*$. A contribution to $\mathcal D$ uses each input digit once per row and each output digit once per column. Unmarked cells use the same digit for input and output, by the expansion of $I_W$. Thus the output digits at the marked cells permute their input digits.

The table counts fillings before reduction modulo two. For each output word, permute the unused input digits in each row over its unmarked cells. Retain a filling precisely when all three output digits in each column are distinct. This takes at most $2!\,2!\,3!=24$ trials per word.

| Marked cells in order | Inputs | Outputs in order | Counts in order |
| --- | --- | --- | --- |
| $00,11$ | 01 | 01, 10 | 1, 3 |
| $00,01,12$ | 012 | 012, 021, 102, 120, 201, 210 | 0, 1, 0, 1, 1, 1 |
| $00,01,11$ | 012 | 012, 021, 102, 120, 201, 210 | 1, 1, 1, 1, 2, 2 |

For example, in the last line cell $02$ must have digit $2$. Cell $10$ can have either $0$ or $1$ except for the output at $00$. This determines cell $12$ and forces the last row by columns. The missing digits in those columns form a permutation by the total digit counts. Thus there are two fillings exactly when the first output is $2$.

On the right, a trace of a word of matrix units is $1$ exactly when each factor's input equals the next factor's output, cyclically. Consequently each product of traces also requires matching input and output multisets. The three right sides give respectively the odd words $(01,10)$, $(021,120,201,210)$ and $(012,021,102,120)$, agreeing with the table.

For arbitrary covectors, take their entries first as indeterminates over $K$. They are independent over the rational function field, since a maximal minor specializes to $1$. Both sides are polynomial in the original entries, so the identities specialize to dependent covectors as well, even over finite fields. Matrix units span the endomorphisms, completing the verification.

## Proof of the selection lemma

Move the prescribed cell to $00$. If no pair was prescribed, choose one there with nonzero trace, possible since $t_I=3=1$ in $K$. Scale its operator to trace one and call it $X$. Scaling preserves independence. Since $(v\alpha)^2=\alpha(v)v\alpha$ and $\operatorname{tr}(v\alpha)=\alpha(v)$, the normalized $X$ is idempotent. Relative to $\operatorname{im}X\oplus\ker X$ write

$$
X=\begin{pmatrix}1&0\\0&0_2\end{pmatrix},
\qquad A=\begin{pmatrix}a_A&b_A\\c_A&D_A\end{pmatrix}.
$$

Suppose no selection containing that pair succeeds. Then $\mathcal D$ vanishes with $X$ fixed and every other matrix arbitrary in its own list span, by multilinearity. In particular, we can put $I_W$ in all but a few cells. Let $Z,H,Y$ vary in the spans at $01,10,22$, respectively.

**The opposite cell.** The first identity gives

$$
0=t_Y+\operatorname{tr}(XY)=\operatorname{tr}(D_Y).
$$

In fact the $D_Y$ span all traceless $2\times2$ matrices. They are generated by blocks of rank at most one and include $I_2$ in their span. Each nonzero generating block is nilpotent of rank one, with image and kernel the same line. That line determines it up to scalar. One such direction cannot span $I_2$. For two distinct lines, applying a proposed linear combination to a nonzero vector in the first line gives a vector in the second, ruling out $I_2$ again. Three distinct directions are independent. With the first two lines as axes, the first two matrices are multiples of the off-diagonal units, while the third has nonzero diagonal. This proves the assertion.

It follows that the space

$$
G=\lbrace D_Y+t_YI_2\mid Y\text{ belongs to the span at }22\rbrace
$$

has dimension at least two, since modulo the scalar matrices it has the same image as the three-dimensional traceless space.

**The adjacent cells.** By the second identity after relabeling rows,

$$
\begin{aligned}
0 &= \operatorname{tr}((XZ+ZX)Y)
     +\operatorname{tr}(XY)t_Z+\operatorname{tr}(ZY)\\
  &= \operatorname{tr}((D_Y+t_YI_2)D_Z).
\end{aligned}
$$

Indeed, the first term cancels the cross terms $b_Zc_Y+b_Yc_Z$ in the last term, and $a_Y=t_Y$. Transposing both the square and its entries gives the same relation with $H$ in place of $Z$.

The trace pairing on $2\times2$ matrices is nondegenerate, as seen on matrix units. Both block spaces at $01$ and $10$ therefore lie in $G^\perp$, of dimension at most two. Each contains $I_2$ and is generated by blocks of rank at most one, so both equal this two-dimensional space. In a suitable basis it consists of the diagonal matrices. Indeed, express $I_2$ as a combination of two independent rank-one generators and absorb the two nonzero coefficients. Their images are complementary lines, so uniqueness of decomposition along those lines makes the summands the two coordinate projections.

**The corner.** Choose listed generators $Z,H$ and scale them so that $D_Z$ and $D_H$ are the projections onto the first and second axes, respectively. This is possible in each cell because its generating blocks are diagonal of rank at most one and span both axes of the diagonal space. The full matrices have rank one. Thus $b_Z$ is supported on the first axis and $c_H$ on the second, giving $b_Zc_H=0$. Swapping columns $0$ and $1$ puts $Z,X,H$ in the order of the third identity. It yields

$$
0=\operatorname{tr}(P_Z P_H X)
 =(\operatorname{tr}D_Z)(\operatorname{tr}D_H)+b_Zc_H=1.
$$

This contradiction proves the lemma and hence the theorem.

The nonzero trace hypothesis on a prescribed pair cannot simply be dropped. Prescribe $e_1 e_0^*$ in one cell and offer all three coordinate projections in every other cell. Row and column independence would require three occurrences of each digit on each side, which is impossible with a single mismatched pair.

## Reproducing the coefficient check

Run [check_contractions.py](check_contractions.py) with Python 3 in this directory.

```sh
python3 check_contractions.py
```

The script checks the three identities on all ordered tuples of matrix units, including repetitions. It compares $81$, $729$ and $729$ coefficients and finds $12$, $48$ and $48$ odd coefficients, respectively. It also prints the integer counts in the table. Multilinearity makes this a complete check of the three identities over every field of characteristic two. The deduction of the selection lemma and the six-basis theorem is the argument above.
