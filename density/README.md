# Density conditions for rainbow bases

[Repository](../README.md) · [한국어 요약](../research/ko.md) · [All-rank proof](square-root.md) · [Asymptotic draft (PDF)](matching/matching.pdf) · [TeX](matching/matching.tex)

When can the frequency of dependence among **single** random transversals force a partition into **all** $n$ disjoint transversal bases?

Take $n$ labelled basis rows of one rank-$n$ matroid. Draw one occurrence independently and uniformly from each row to make a word $X$. With $t$ dependent words among $n^n$ possible words, set

$$
p=\Pr(X\text{ dependent})=\frac{t}{n^n},\qquad
\mu=np,\qquad
a_*=\max_{i,x}\Pr(X\text{ dependent}\mid X_i=x).
$$

Here $\mu$ is the expected number of dependent columns after independently permuting the rows. Each bad column counts once, even if its rank drops by more than one. Equal elements in different rows retain their own labels.

## Results under review

Each row of the table gives a separate sufficient condition for a complete partition. No field or representability assumption is used.

| Hypothesis | Range | Status on 26 December 2026 |
|---|---|---|
| $\mu\le\sqrt n/100$ | Every $n\ge1$ | [GC18, Theorem D](square-root.md). Internally reviewed proof |
| $a_*\le c$ for any fixed $c<1/\mathrm e$, including $1/5$ and $1/3$ | All sufficiently large $n$ depending on $c$ | [GC19, Theorem A](matching/matching.pdf), pp. 1–5. Proof candidate |
| $p\le 1/1000$, with no cap on individual labels | All sufficiently large $n$ | [GC19, Theorem B](matching/matching.pdf), pp. 6–8. Proof candidate using Theorem A |

The first-moment argument alone gives a partition when $\mu<1$. GC18 goes beyond that argument starting at $n=10^4$. GC19 gives no useful small-rank cutoff. Its explicit asymptotic error can be very large.

**Two examples.** Impose an overall rank cap $n$ and a cap $n-1$ on labels in a fixed set $F$. A word is dependent precisely when every entry lies in $F$.

- Put $n-2$ inside labels in every row. Both $p$ and $a_*$ approach $\mathrm e^{-2}$. For large $n$ the conditional criterion applies even though $p>1/1000$.
- Put $\lfloor n/1000\rfloor$ inside labels in row 1 and $n-1$ in each other row. Then $p\le1/1000$, but conditioning on an inside label in row 1 gives $(1-1/n)^{n-1}>1/\mathrm e$ for $n\ge1000$.

## Where to check the proofs

**GC18.** When fixing a label makes dependence likely, construct and remove a basis through it. The rows modified during the repair depend on the sample. Section 4 charges this dependence on a separate test word. Sections 5–8 assign marked labels cyclically and control the remaining random blocks.

**GC19 A.** Consider any forbidden family in a product of $k$ parts of size $m$. The claim is that one sufficiently large width works simultaneously for every finite $k\ge2$ under the bound

$$
a_*\le (1-1/k)^{k-1}-1000(\log m)^{-1/5}.
$$

In (4) on page 2, centering surviving conditional probabilities at the changing global mean isolates the three-part interactions. Page 3 controls the accumulated error when pairs of parts merge. Pages 4–5 use fractional matchings and absorption. The final page discusses the asymptotic lower bound for general forbidden families. The exact endpoint of [Aharoni, Georgakopoulos and Sprüssel, Problem 2](https://arxiv.org/pdf/0911.4008#page=4) remains outside the claim.

**GC19 B.** The matroid enters before applying A. The repair on page 6 uses at most two more rows after one label is prescribed. Pages 7–8 compare the probability of repeated successful repairs with the probability that a hyperplane traps too many residual rows. A review of the conditioning on revealed permutation prefixes would be particularly useful.

The fractional step uses [Nie and Wei, Theorem 1.3](https://arxiv.org/html/2607.24528v1) at unit slack. For comparison, [Han, Lu, Wang and Yuan](https://arxiv.org/abs/2609.37290) give an exact threshold for each fixed number of parts at sufficiently large width. [Montgomery and Sauermann](https://arxiv.org/abs/2508.05601) obtain asymptotically tight packing and covering without a density hypothesis.

## Reproduction

From the repository root, with Python 3.10 or later and assertions enabled, run

```sh
python3 -B density/check.py
```

The [driver](check.py) runs eight standard-library scripts and compares their complete JSON results with [expected.json](expected.json). It needs no network, solver or compiler. The finite tests check particular identities, counts and local constructions. The general quantifiers rely on the mathematical proofs.

| Check | Scope |
|---|---|
| [Arithmetic](square-root/limits.py) | 71 rational comparisons, including additional bounds for an earlier two-range proof |
| [Adaptive changes](square-root/changes.py) | 1,800 cost cases, including six failures of an incorrect independence calculation |
| [Binary repairs](square-root/repair.py) | 33,969 rank-ten samples with a second span oracle |
| [Block products](square-root/tiles.py) | 42,000 products of subsets with variable widths |
| [Assignment](square-root/assign.py) | 111,384 sorted deals and auxiliary probability checks |
| [Pair mergers](matching/test_fusion19.py) | 600 trial permutations and 33,484 lifts from repaired permutations |
| [Probability estimates](matching/test_prob19.py) | 180 deletion profiles, 5,910 absorbing layouts and 2,574 test words |
| [Helper rows](matching/test_repair19.py) | 4,845 prescriptions on 229 eligible binary boards. Of 301 boards, 72 failed the residual hypothesis and were excluded from repair tests. |

For the PDF, run `pdflatex matching.tex` twice in `density/matching/` with a standard LaTeX installation.

**Review status.** OpenAI systems contributed to discovery, writing, implementation and internal checks. External review and the assessment of novelty are pending. The unrestricted conjecture and the bounded-deficit exchange question remain open in this project. [Corrections with a page or equation number](https://github.com/kgopoo2-pixel/sequential-rota-placements/issues) are welcome.
