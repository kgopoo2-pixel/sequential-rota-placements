# Online placement of bases in dimension $p+1$ over characteristic $p$

[Research overview](README.md) · [한국어 요약](ko.md) · [Finite checks](README.md#reproduce-the-finite-checks)

**Research draft for feedback · 25 December 2026**

**Theorem.** Let $p$ be an odd prime, $K$ any field of characteristic $p$, and $n=p+1$. Suppose $n$ ordered bases of $K^n$ arrive one row at a time. We can permute each row as soon as it arrives, irrevocably, so that all $n$ columns are bases. We may keep the first row in its given order. Moreover, for any prescribed perfect matching of the second row's original slots, we may require the entries placed in columns 0 and 1 to come from a single edge of that matching.

The strategy chooses which edge to use. For example, in dimension six over characteristic five we can specify the pairs $\{0,1\},\{2,3\},\{4,5\}$ before seeing the vectors. We choose one of them upon seeing the second basis. Occurrences in different rows retain distinct labels even when their vectors coincide.

Let $\Delta_n$ be the sum, over all Latin squares of order $n$, of the product of all row and column signs. The online criterion of [Bollen and Draisma, Theorem 2.2](https://arxiv.org/abs/1312.5953) applies when $\Delta_n$ is nonzero in $K$. Here Drisko's congruence gives $\Delta_n=0$ in $K$. We keep track of the first two rows separately. This yields a rational factor $\Delta_n/(n!)^2$ whose numerator and denominator have the same $p$-adic valuation. A matching then gives a signed sum that stays nonzero.

## 1. The quantity maintained online

Index both columns and original slots by $I=\{0,\ldots,n-1\}$. A permutation sends each destination column to its original slot. Use the ordered first basis as coordinates, so its entries are $e_0,\ldots,e_{n-1}$. Write $A$ for the matrix with the second basis as columns $a_\ell$.

For a prefix $P$ of placed rows, fill every unplaced row with the standard basis. Sum the product of the $n$ column determinants over all choices of one permutation per filler row, weighting each term by the product of the filler permutation signs. Call the result $R(P)$. With no filler rows left, $R(P)$ is exactly the product of the actual column determinants.

If the next basis has matrix $B$ and $B_\sigma$ denotes its arrangement in slot order $\sigma(0),\ldots,\sigma(n-1)$, then

$$
\sum_{\sigma\in S_n}\operatorname{sgn}(\sigma) R(P,B_\sigma)
= \det(B) R(P).
$$

Indeed, the left side is multilinear and alternating in the columns of $B$, and its value at the identity is $R(P)$. Whenever $R(P)\ne0$, we may therefore choose a permutation with $R(P,B_\sigma)\ne0$, using only the rows already received.

For the first two rows put $f_\pi(A)=R((e_j)_j,(a_{\pi(j)})_j)$. Set $m=n/2$, $D=\{0,1\}$ and let $\mathcal M$ be the prescribed matching. We will prove the polynomial identity

$$
\frac{(-1)^{m+1}}{2}
\sum_{\pi(D)\in\mathcal M}
\operatorname{sgn}(\pi) f_\pi(A)=\det A. \tag{1}
$$

The sum ranges over permutations in $S_n$. Since $A$ is invertible, one admissible choice of $\pi$ starts the induction. This proves the theorem once (1) is established. The strategy may enumerate permutations and makes no efficiency claim.

## 2. Signed counts with the first two rows fixed

For this section $n=2m\ge4$ can be any even integer. In a Latin square on $I$ interpret each row and column as a permutation of $I$ in its displayed order. Let $d(\tau)$ be the sum of full signs for squares with first row the identity and second row $\tau$. Write $c(\tau)=\operatorname{sgn}(\tau)d(\tau)$ for the same sum with the second row sign omitted. Define

$$
N(\tau)=\#\{U\subseteq I\mid \tau(U)=I\setminus U\}
=\prod_{C\text{ cycle of }\tau}(1+(-1)^{|C|}).
$$

Indeed the two colours must alternate on each cycle. We claim that

$$
d(\tau)=\frac{\Delta_n}{(n!)^2}N(\tau). \tag{2}
$$

**A symmetric multilinear form.** Work over $\mathbb Q$. Write $V=\mathbb Q^n$ and let $\omega$ evaluate the standard volume form on $\bigwedge^n V$. For $u_j\in\bigwedge^2V$ and ordered lists of vectors $B_r=(b_{r,0},\ldots,b_{r,n-1})$ for $2\le r<n$, put

$$
\Phi_B(u_0,\ldots,u_{n-1})=
\sum_{\sigma_2,\ldots,\sigma_{n-1}\in S_n}
\left(\prod_{r=2}^{n-1}\operatorname{sgn}(\sigma_r)\right)
\prod_{j=0}^{n-1}
\omega(u_j\wedge b_{2,\sigma_2(j)}\wedge\cdots\wedge b_{n-1,\sigma_{n-1}(j)}).
$$

Let $\Phi$ denote the form when the lists are standard bases. Alternation and multilinearity in each list give $\Phi_B=(\prod_r\det B_r)\Phi$. Interchanging two arguments $u_j$ introduces one sign from reindexing each of the $n-2$ filler permutations. Thus $\Phi$ is symmetric. Applying an invertible linear map $g$ to every vector and its induced action to every bivector multiplies the product of volumes by $(\det g)^n$. Cancelling the $n-2$ list determinants gives

$$
\Phi((\bigwedge^2g)u_0,\ldots,(\bigwedge^2g)u_{n-1})
=(\det g)^2\Phi(u_0,\ldots,u_{n-1}).
$$

Identify $e_a\wedge e_b$ with $E_{ab}-E_{ba}$, so $g$ acts on skew matrices by $U\mapsto gUg^\top$. Write $P(U)=\Phi(U,\ldots,U)$ and let $J$ have diagonal blocks $\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)$ and zeros elsewhere. Any nonsingular skew matrix over $\mathbb Q$ is congruent to $J$, by successively splitting off a pair of vectors with alternating pairing 1 and passing to its orthogonal complement. As $\det J=1$, we have $P(U)=P(J)\det U$. For singular $U$ apply the same formula to $U+tJ$ for all but finitely many rational $t$, then set $t=0$ by polynomial identity. The formula holds as a polynomial since $\mathbb Q$ is infinite.

**Extracting a coefficient.** Put $U_j=e_j e_{\tau(j)}^\top-e_{\tau(j)}e_j^\top$. The nonzero terms in $\Phi(U_0,\ldots,U_{n-1})$ are exactly the Latin completions of the two rows, counted with the signs defining $c(\tau)$. By symmetry,

$$
n!\,c(\tau)=P(J)[t_0\cdots t_{n-1}]\det\left(\sum_j t_j U_j\right).
$$

A fixed point of $\tau$ makes both $c(\tau)$ and $N(\tau)$ zero. Otherwise expand the determinant by Cauchy–Binet on the $2n$ rank-one terms. The squarefree monomial requires one term from each $U_j$. Choose either the ordered endpoints $(j,\tau(j))$ with sign $+1$ or the reversed endpoints with sign $-1$. The term includes the determinants of the two lists of coordinate vectors, one list per endpoint.

Write $b_j=1$ for reversal and $0$ otherwise. The first list contains $i$ exactly $1-b_i+b_{\tau^{-1}(i)}$ times. Both lists are permutations precisely when the choices are constant on each cycle. In that case one list acts by the identity and the other by $\tau$ on each cycle, so their determinant product is $\operatorname{sgn}(\tau)$. Reversing a cycle of length $k$ contributes the extra sign $(-1)^k$. Summing gives $\operatorname{sgn}(\tau)N(\tau)$ for the coefficient, hence $d(\tau)=P(J)N(\tau)/n!$.

Finally $\sum_\tau N(\tau)=\binom{n}{m}(m!)^2=n!$ by choosing a colour class and the two bijections between classes. Relabelling symbols changes the row and column signs by a common factor raised to the power $2n$, so $\sum_\tau d(\tau)=\Delta_n/n!$. Comparing these sums proves (2).

## 3. Reduction modulo $p$ and the matching

Return to $n=p+1$. [Drisko's congruence](https://doi.org/10.1006/aima.1997.1623), stated with this sign convention in [Stones and Wanless, Theorem 1.4](https://doi.org/10.1215/00277630-1543769), is

$$
\Delta_{p+1}\equiv(-1)^m p^2\pmod{p^3}.
$$

Write $\Delta_n=p^2 L$ and $n!=p a$. Wilson's theorem gives $a=(p+1)(p-1)!\equiv-1\pmod p$. We may therefore reduce the rational constant in (2) as $L/a^2$ with denominator prime to $p$. In particular

$$
d(\tau)\equiv (-1)^m N(\tau)\pmod p. \tag{3}
$$

For a two-element set $S\subset I$ put $t=|S\cap D|$ and $Q_t=\sum_{\tau(D)=S} N(\tau)$. Relabelling while preserving $D$ shows that the sum depends only on $t$. Count permutations together with a choice of colour class $U$ as above.

* For $t=2$, the two elements of $D$ must be interchanged. They have opposite colours, and one arrow in each direction is specified. Thus $Q_2=2\binom{n-2}{m-1}((m-1)!)^2=2(n-2)!$.
* For $t=1$, write $D=\{a,b\}$ and $S=\{a,c\}$. Avoiding fixed points forces $b\mapsto a\mapsto c$. The colour of $a$ can be chosen in two ways, with $b,c$ of the other colour. This gives $Q_1=2\binom{n-3}{m-1}((m-1)!)^2=(n-2)!$.
* The total over all pairs is $n!$, so $Q_2+2(n-2)Q_1+\binom{n-2}{2}Q_0=n!$. Solving over the integers yields $Q_0=2(n-1)(n-2)(n-4)!$.

Consequently $Q_t\equiv t(n-2)!\pmod p$. For **every** perfect matching $\mathcal L$ the sum of $|S\cap D|$ over its edges is two. Using (3) and $(n-2)!\equiv-1\pmod p$ yields

$$
\sum_{\tau(D)\in\mathcal L} d(\tau)
\equiv 2(-1)^{m+1}\pmod p. \tag{4}
$$

## 4. From coordinate vectors to arbitrary bases

Expand the polynomial $f_\pi(A)$ of Section 1 in the second row's vectors. In any term with all column determinants nonzero, each coordinate vector occurs once per column. The first row and the $n-2$ filler rows already use each coordinate vector $n-1$ times. The coordinate indices contributed by the second row must therefore form a permutation $\rho$ of its original slots onto the coordinate indices. The coordinate indices in destination order form $\rho\circ\pi$, and the column and filler signs give exactly

$$
f_\pi(A)=\sum_{\rho\in S_n} c(\rho\circ\pi)\prod_{\ell\in I} A_{\rho(\ell),\ell}.
$$

For any fixed $\rho$, substitute $\tau=\rho\circ\pi$ in the left side of (1). The coefficient of its monomial becomes

$$
\frac{(-1)^{m+1}}{2}\operatorname{sgn}(\rho)
\sum_{\tau(D)\in\rho\mathcal M} d(\tau)
=\operatorname{sgn}(\rho)
$$

by (4), since the image $\rho\mathcal M$ is again a perfect matching. This is the corresponding determinant coefficient. The equality is formal over $\mathbb F_p$, so it holds over every field of characteristic $p$, including finite fields. This proves (1) and completes the argument.

The conclusion concerns vector bases and irrevocable row placements. It imposes no bound on the intermediate ranks during a sequence of individual swaps.

## Checking the examples

Run the [table regeneration](README.md#reproduce-the-finite-checks) to count completions for one representative of each fixed-point-free cycle type of orders 4, 6 and 8. Simultaneous conjugation of the second row permutes columns and relabels symbols, leaving the full sign unchanged in even order. The [checker](check.py) recovers each permutation's signed count from its type, evaluates (2) and checks (1) coefficient by coefficient. The proof for all odd primes does not depend on this finite computation.

## References

* G. P. Bollen and J. Draisma, [An online version of Rota's basis conjecture](https://doi.org/10.1007/s10801-014-0562-1), *Journal of Algebraic Combinatorics* **41** (2015), 1001–1012. See Theorem 2.2 in the [preprint](https://arxiv.org/abs/1312.5953).
* A. A. Drisko, [On the number of even and odd Latin squares of order p + 1](https://doi.org/10.1006/aima.1997.1623), *Advances in Mathematics* **128** (1997), 20–35.
* D. S. Stones and I. M. Wanless, [How not to prove the Alon–Tarsi conjecture](https://doi.org/10.1215/00277630-1543769), *Nagoya Mathematical Journal* **205** (2012), 1–24.
