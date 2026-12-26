# Rota placements and rainbow bases

**Research drafts for independent review · 26 December 2026**

[Research overview](research/README.md) · [한국어 요약](research/ko.md) · [Density checks](density/README.md#reproduction) · [Earlier checks](research/README.md#reproduce-the-finite-checks)

Arrange $n$ labelled bases of a rank-$n$ matroid as rows. A set is *rainbow* if it takes at most one entry from each row. Can we reorder each row to make every column a basis? When the rows arrive one at a time, how early can we commit to their order?

The unrestricted conjecture remains open in this project. The drafts were developed with substantial AI assistance. External review and the assessment of novelty are pending.

## Density conditions for a complete partition

[Read the two notes and examples](density/README.md) · [Nine-page manuscript](density/matching/matching.pdf) · [TeX source](density/matching/matching.tex)

Choose one entry uniformly and independently from each row. Let $p$ be the chance of dependence and $a_*$ the largest such chance after fixing any one entry. The expected number of dependent columns in a random arrangement is $\mu=np$.

| Note | Sufficient condition for $n$ disjoint rainbow bases | Review status |
|---|---|---|
| [A square-root bound](density/square-root.md) | $\mu\le\sqrt n/100$ in every rank | Internally reviewed |
| [Perfect matchings with a growing number of parts](density/matching/matching.pdf) | For sufficiently large $n$, either $a_*\le1/3$ or $p\le1/1000$ suffices | Proof candidate awaiting independent review |

The second note also proposes a matching bound uniform in the number of parts. The two notes include eight finite checks. Run them with Python 3.10 or later.

```sh
python3 -B density/check.py
```

## Placement and hyperplane drafts

| Read | Scope | Main idea |
|---|---|---|
| [Online placement in dimension $p+1$](research/p-plus-one.md) | Every odd prime $p$ and every field of characteristic $p$ | Fix the first two Latin rows and retain a matching constraint on the second basis. Each row can be placed on arrival. |
| [Six bases in characteristic three](research/characteristic-three.md) | Four bases placed together, then two more one at a time | A [finite certificate](research/data/certificate.json) separates formal polynomials using 124 evaluations. |
| [Rainbow bases under a hyperplane bound](research/hyperplanes.md) | Loopless matroids of rank $n\ge7$ with at most $\lfloor5n/3\rfloor$ occurrences per hyperplane | Move the deficient column along a row matching. The rows need not be independent. |

For a quick check of the supplied tables and examples, run `python3 -B research/check.py`. To regenerate the tables from source, use Python 3.10+ and a C++17 compiler.

```sh
python3 -B research/check.py --rebuild
```

The [rank-six comparison](research/rank-six-conditions.md) gives eight examples separating the triple, rank-four flat and hyperplane conditions. It distinguishes the later internal results from the proofs and computations available here.

## Six rainbow bases from independent rainbow fours

**[Read the manuscript and computation](rank-six/README.md)** · [Independent clause generator](rank-six/axioms.py) · [Proof checker](rank-six/audit.cpp)

In a single rank-six matroid, suppose that choosing one entry from each of any four distinct rows always gives an independent set. Then the six rows can be rearranged into six rainbow bases. This covers girth at least five and also allows shorter circuits that repeat a row. Section 8 gives a concrete example outside the split, paving and dual-paving hypotheses.

The mathematical reduction gives one deficient column and a donor with at least three entries outside its span. A certified three-column change finishes the partition or increases the maximum such count. The computer-assisted part has twelve cases. This approach has a close precedent in [Uyar's rank-five proof](https://doi.org/10.5281/zenodo.25128724). Our note treats a restricted rank-six problem. It gives no deficit guarantee for individual swaps inside a three-column change.

To regenerate and check the refutations, use Python 3.10+ and a C++17 compiler.

```sh
python3 -B rank-six/check.py
```

The public distribution regenerates the proofs from source. The internal runs checked all twelve refutations and repeated the searches. The source-only driver still needs an end-to-end replay in a fresh environment. See [the reproduction section](rank-six/README.md#7-reproduction) for a short single-case check and the distinction between raw and trimmed proof counts.

## One defect for rainbow bases

**[Read the combinatorial proof](exchanges/one-defect.md)**

For rank $n\ge5$, suppose all rainbow sets of size $n-3$ are independent. Put $D=\sum_X(n-r(X))$ over the columns. While $D>1$, at most nine swaps within rows suffice to lower $D$ without increasing it along the way. This gives $n-1$ bases and a final column of rank at least $n-1$. In rank six this only needs independence of triples. The later [rank-six project report](research/rank-six-conditions.md) describes a stronger partition claim. Its full proof chain is outside this release.

Section 7 compares [Lin's exchange bound for elementary split matroids](https://hexagonmath.org/pdf/2612.01857v1) and [the high-girth packing theorem of Friedman and McGuinness](https://arxiv.org/abs/1908.01216).

## Three exchanges for rainbow bases

[Read the five-page draft](exchanges/three-exchanges.pdf) · [TeX source](exchanges/three-exchanges.tex)

**Main result.** Assume every rainbow set of size $n-1$ is independent. From any arrangement with $b>0$ dependent columns, at most $b+2$ swaps within rows suffice to finish. The number of dependent columns never increases. For every $n\ge5$, a paving matroid attains the bound when $b=1$. No representability claim is made for those examples.

The local argument also applies without the independence hypothesis. If a whole column is a circuit, at most three swaps increase the number of basis columns or keep it fixed while decreasing the number of whole columns that are circuits. This procedure can stop with shorter circuits.

The draft relates the argument to the paving theorem of [Geelen and Humphries](https://doi.org/10.1137/060655596) and the exchange arguments of [Lin](https://hexagonmath.org/pdf/2612.01857v1). Page 5 gives an example over $\mathbf F_{32}$ outside the split, paving and dual-paving cases.

### Two companion arguments

- [One distinguished row in any rank](exchanges/one-row.md). For $n\ge3$ it suffices to require independence of rainbow sets of size $n-1$ that contain an entry from one fixed row. The argument gives at most $10b$ swaps.
- [Reducing the obstruction to shorter circuits](exchanges/short-circuits.md). Assume only that all rainbow sets of size $n-2$ are independent. Some arrangement of minimum total rank deficit has a circuit of size $n-1$ in each dependent column. The rank-six manuscript above now proves that this minimum is zero in rank six. Its Sections 2–3 also prove that it is at most one for every rank $n\ge4$ under the same independence assumption.

## Six-dimensional vector spaces

[Six bases and a common three-dimensional subspace](six/common-three-space.md) proves an offline result in characteristic two. When three of the six bases each have three vectors in a common three-space, the other three bases are arbitrary. The proof uses a two-sided selection lemma on a three-by-three square. It can use the full input.

The earlier [Sequential Rota placements through a common three-space](sequential_rota.pdf) studies commitments made before later bases arrive. Its [source](sequential_rota.tex) and four checks remain in the repository root. The offline result above makes no promise about the order of arrival.

## Additional checks for the earlier notes

Run these commands from the repository root with Python 3.10 or later, the standard library and assertions enabled.

```sh
python -B exchanges/exchanges.py
python -B exchanges/sharpness.py
python -B exchanges/distinguished.py
python -B six/check_contractions.py
```

| Script | What it checks |
|---|---|
| `exchanges.py` | A labelled rank-oracle selector, all 46,656 rainbow fives in a rank-six example, the two-move repair of coincident hyperplanes and 108 binary tests of the local lemma |
| `sharpness.py` | All 285,851 words of length at most two across five example ranks, and 10,932 specified three-move paths |
| `distinguished.py` | Two examples over $\mathbf F_{1024}$ separating the independence assumptions |
| `check_contractions.py` | All 1,539 coefficients of the three multilinear identities in characteristic two, with the small integer counts from the proof |

The four scripts in this table illustrate the earlier notes. The rank-six computer-assisted proof has its own verification procedure above.

**Disclosure.** OpenAI systems contributed to mathematical discovery, proof development, writing and computation. The literature comparisons are preliminary. No claim of priority is made.

[Corrections and references are welcome](https://github.com/kgopoo2-pixel/sequential-rota-placements/issues), especially concerning the merger estimate, adaptive repairs, sign conventions, the characteristic-three certificate, the hyperplane argument and the translation of failed repairs into clauses.
