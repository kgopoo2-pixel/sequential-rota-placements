# Reducing the obstruction to circuits of size $n-1$

*Unsigned AI-assisted research draft, 18 December 2026. External review and priority assessment are pending.*

**Scope.** We reduce the possible types of dependent columns. The remaining case, in which each dependent column has just one coloop, is open in this argument.

Let $n\ge4$. Take $n$ labelled basis rows in a rank-$n$ matroid and suppose every rainbow set of size $n-2$ is independent. Here “rainbow” means at most one label per row. For an arrangement let $D$ be the total rank deficit of the columns, $u$ the number of columns of rank $n-2$, and $f$ the number that are themselves circuits. A column of rank $n-1$ has a unique circuit, of size $n$ or $n-1$. In the latter case the remaining entry is the sole coloop in the restriction to that column. Call this a short column. A good column is a basis. All others are bad. A column is a full circuit if all $n$ entries together form a circuit. Write $Z-t$ for the column with row $t$ removed.

**Claim.** Among arrangements of minimum $D$ there is one with $u=f=0$. More locally, whenever $u+f>0$, at most five same-row transpositions strictly decrease $(D,u,f)$ lexicographically, with no increase of $D$ at any step.

## 1. Rank $n-2$

If $Z$ has rank $n-2$, put $J=\operatorname{cl}Z$. For every $t$, $Z-t$ is an $(n-1)$-circuit spanning J. Every row has at least two labels outside J. In any other bad column there is at most one coloop, since a rank-$(n-2)$ column has none. Among the at least $2n$ outside occurrences pick one either in a good column or a non-coloop in a bad column. Swap it with the entry of Z in that row. The rank of Z rises by one. A bad donor then retains at least its rank. A good donor loses at most one, and even if it loses one, u decreases with D unchanged.

## 2. Full circuits

Suppose $u=0$, $f>0$. Follow the proof of Theorem 2 of [Three exchanges for rainbow bases](three-exchanges.pdf), stopping at the first lexicographic improvement of $(g,-f)$, where g counts good columns. Use the actual paths in that proof. In each step one of the two affected columns is a full circuit before the swap. Indeed, the first outside swap is from such a column, every neutral transfer produces another full circuit, and the two swaps at j,k in the inside-label argument successively give full circuits if neither already improves. This additional path property matters.

An earlier decrease of D suffices. Otherwise $D$ is constant. The neutral prefix has the original u and f because $D=n-g+u$. If the first improvement keeps g constant, it decreases f. If it increases g, the final swap has made a full circuit good and lowered the rank of a different bad column from $n-1$ to $n-2$. A full circuit cannot lose rank in a swap, so that donor was short. There is now just one rank-$(n-2)$ column Z and the full-circuit count is down by one. It remains to restore $u=0$ without creating a new full circuit, or to lower D.

## 3. Restoring the ranks without losing the gain

Choose any good Y on this new board, for instance the column just repaired. For each index t with $y_t\notin J=\operatorname{cl}Z$, try exchanging its entry with $z_t$, always from this same board. There are at least two such indices. The new Z is short, because $Z-t$ is a circuit spanning J. A good or short replacement of Y solves the problem. Thus suppose all replacements of Y are full circuits. For each t their hyperplane is $H_t(Y)=\operatorname{cl}(Y-t)$.

If $J\not\subseteq H_t(Y)$, a retained $z_r$ with $r\ne t$ lies outside $H_t(Y)$, because $Z-t$ spans J. Swap that row between the two modified columns. This repairs the full circuit and cannot decrease the rank of the short column, since its departing occurrence is on its circuit. Thus D drops. Otherwise $J\subseteq H_t(Y)$ for every t. Pick distinct outside indices t and s. Then

$$
 z_t\in J\subseteq H_t(Y)\cap H_s(Y)=
 \operatorname{cl}\big(Y\setminus\{y_t,y_s\}\big).
$$

Consequently the replacement $Y-t+z_t$ has a dependent proper subset. This contradicts its being a full circuit. At most two additional swaps suffice, proving the claim.

## 4. The remaining obstruction

Choose a minimum of $(D,u,f)$ lexicographically. Now each bad column X has one and only one exceptional index $e_X$, namely its coloop. The other $n-1$ entries form its circuit. For two bad columns X and Z, at any row i other than both exceptional indices, both entries are in $\operatorname{cl}X\cap\operatorname{cl}Z$. Indeed either entry outside the other flat would repair the receiving column without dropping the donor rank. If the two hyperplanes differ and $e_X\ne e_Z$, their intersection is precisely the span of each of the two corresponding sets of $n-2$ entries. If $e_X=e_Z$, the intersection, when the hyperplanes differ, contains the entire circuit of each and is its rank-$(n-2)$ closure.

There is also a two-step test that does not require preserving u or f. For a good Y and $i\ne e_X$ with $y_i\notin\operatorname{cl}X$, minimum D forces $x_i\in H_i(Y)$. In the transferred bad column $Y-i+x_i$, the possible new coloop is determined by the coordinate hyperplanes $H_j(Y)$ containing $x_i$, $j\ne i$. There is at most one such j. If there is none the new column is full. Otherwise the new coloop is j. In particular, after this swap any untouched bad Z must have its circuit entries in $H_i(Y)$ except possibly at the new coloop row of the transferred column. This follows from the preceding one-swap test on the new D-minimizer, which still has $u=0$.

**Boundary.** The exceptional index is local to a column and can change after a neutral exchange. Even seeing the same exceptional index on every current bad column does not justify imposing the distinguished-row independence hypothesis of [One distinguished row in any rank](one-row.md) on all possible transversals. There is no proof here that the minimum D is zero under just the rainbow $n-2$ hypothesis.
