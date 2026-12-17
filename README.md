# Rota placements and rainbow bases

**Research drafts for feedback · 18 December 2026**

Arrange $n$ labelled bases of a rank-$n$ matroid as rows. A set of entries is *rainbow* if it takes at most one entry from each row. Can we permute the entries within each row to make every column a basis? The results here give sufficient conditions and local exchange bounds. The unrestricted conjecture remains open in these notes.

## Three exchanges for rainbow bases

[Read the five-page draft](exchanges/three-exchanges.pdf) · [TeX source](exchanges/three-exchanges.tex)

**Main result.** Assume every rainbow set of size $n-1$ is independent. From any arrangement with $b>0$ dependent columns, at most $b+2$ swaps within rows suffice to finish. The number of dependent columns never increases. For every $n\ge5$, a paving matroid attains the bound when $b=1$. No representability claim is made for those examples.

The local argument also applies without the independence hypothesis. If a whole column is a circuit, at most three swaps increase the number of basis columns or keep it fixed while decreasing the number of whole columns that are circuits. This procedure can stop with shorter circuits.

The draft relates the argument to the paving theorem of [Geelen and Humphries](https://doi.org/10.1137/060655596) and the exchange arguments of [Lin](https://hexagonmath.org/pdf/2612.01857v1). Page 5 gives an example over $\mathbf F_{32}$ outside the split, paving and dual-paving cases.

### Two companion arguments

- [One distinguished row in any rank](exchanges/one-row.md). For $n\ge3$ it suffices to require independence of rainbow sets of size $n-1$ that contain an entry from one fixed row. The argument gives at most $10b$ swaps.
- [Reducing the obstruction to shorter circuits](exchanges/short-circuits.md). Assume only that all rainbow sets of size $n-2$ are independent. Some arrangement of minimum total rank deficit has a circuit of size $n-1$ in each dependent column. Whether this minimum must be zero remains an open step here.

## Six-dimensional vector spaces

[Six bases and a common three-dimensional subspace](six/common-three-space.md) proves an offline result in characteristic two. When three of the six bases each have three vectors in a common three-space, the other three bases are arbitrary. The proof uses a two-sided selection lemma on a three-by-three square. It can use the full input.

The earlier [Sequential Rota placements through a common three-space](sequential_rota.pdf) studies commitments made before later bases arrive. Its [source](sequential_rota.tex) and four checks remain in the repository root. The offline result above makes no promise about the order of arrival.

## Reproduce the checks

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

The general matroid proofs are independent of these finite tests. The six-dimensional note also gives a hand verification of its identities.

**Disclosure.** These unsigned drafts were developed with substantial assistance from OpenAI systems in mathematical discovery, proof development, writing and computation. Independent external review and novelty assessment are pending. No claim of priority is made.

[Corrections and references are welcome](https://github.com/kgopoo2-pixel/sequential-rota-placements/issues), especially concerning the third-column argument on page 3 and the exceptional-label transfer in the distinguished-row proof.
