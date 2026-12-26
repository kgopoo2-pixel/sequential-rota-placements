# Research overview · 26 December 2026

[Repository home](../README.md) · [한국어 요약](ko.md) · [Reproduction instructions](#reproduce-the-finite-checks)

The problem is to permute $n$ labelled basis rows of a rank-$n$ matroid so that all $n$ columns are bases. Repeated elements in different rows have distinct occurrence labels. In the vector setting one may also ask when the first rows can be placed before seeing the later bases.

## 26 December · How often may a transversal be dependent?

[Density results, examples and checks](../density/README.md) · [Proof in every rank](../density/square-root.md) · [Asymptotic manuscript](../density/matching/matching.pdf)

Let $p$ be the fraction of dependent transversals and $a_*$ the maximum conditional fraction after fixing any one labelled entry. The internally reviewed GC18 argument gives a partition when $np\le\sqrt n/100$. The GC19 draft proposes that for all sufficiently large $n$ either $a_*\le1/3$ or $p\le1/1000$ is sufficient. Its independent review is pending. The [eight finite checks](../density/README.md#reproduction) run separately from the earlier programs below.

## 25 December · Three drafts for review

| Input | Claim | Available evidence |
|---|---|---|
| $n=p+1$ over any field of odd prime characteristic $p$ | Place each row on arrival, with a prescribed matching constraint on the second row | [Proof](p-plus-one.md) using fixed-row Latin square sums and Drisko's congruence. Checks for $n=4,6,8$ illustrate the identity. |
| Dimension six over any field of characteristic three | Place four bases together, then the fifth and sixth separately | [Proof](characteristic-three.md) with an explicit [certificate](data/certificate.json), a character computation and two evaluation tables that can be regenerated |
| Loopless rank $n\ge7$, each hyperplane of size at most $\lfloor 5n/3\rfloor$ on the $n^2$ occurrences | Full partition, even without assuming the rows are independent | [Combinatorial proof](hyperplanes.md) by moving one deficient column through row matchings |

The first two arguments use determinants. The third works with arbitrary matroids. Each text is a draft for review. No claim of priority is made.

### What these results would cover in dimension six

With the product of row and column signs, the order-six Latin square sum is $199{,}065{,}600=2^{15}3^5 5^2$. This can be recovered by the signed enumeration below. The [Bollen–Draisma criterion](https://arxiv.org/abs/1312.5953) applies in characteristic zero and in prime characteristic at least seven. Taking $p=5$ in the first draft covers characteristic five. The second draft treats characteristic three.

**Characteristic two remains open here for unrestricted inputs.** In that characteristic the squarefree coefficient of a squared Pfaffian used in the second proof vanishes. A [separate argument](../six/common-three-space.md) handles three bases that each have three vectors in a common three-dimensional subspace. Neither a solution for all vector spaces of dimension six nor the current partial results settle arbitrary rank-six matroids.

### How the questions developed

The 25 December snapshot below groups 153 distinct internal research tasks through GC10. The later density notes are tracked separately. Many tasks are intermediate steps in a single argument. The counts below describe the provenance of the notes. They do not measure how much of the conjecture has been proved.

| Series | Tasks | Main question or output |
|---|---:|---|
| M000–010 | 11 | Repair paths when the sum of the column rank deficits is one. Worst-case lengths two and three in ranks three and four. |
| M011–067 | 57 | An internal partition result for dimension five over all fields, using insertion. Starting at deficit one, the internal repair bound is 13 swaps. |
| M068–069 | 2 | The two vector-space drafts above |
| M070–115 | 46 | Restrictions on early commitments, characteristic two, and the [common three-space lemma](../six/common-three-space.md) |
| M116–120 | 5 | [Rank six assuming independent rainbow fours](../rank-six/README.md), then an internal extension to independent rainbow triples |
| M121–138 | 18 | Internal computer-assisted result allowing up to four dependent rainbow triples. The five-exception case remains open in this line of work. |
| G02–05 | 4 | Reductions by extending independent sets and controlling short circuits |
| GC01R, GC02–10 | 10 | Witnesses with a small closure, the hyperplane theorem, and rank-six donor conditions |

**Evidence boundary.** Only the linked manuscripts, examples and code are supplied here. In particular, the proof chains for the low-rank repair distances, the four-exception claim and the rank-six hyperplane bound are not included. For rank five, [Ali Uyar's public work](https://www.aliuyar.dev/math/rota-basis-conjecture-rank-5/) addresses arbitrary matroids. The additional constraint in the repair question is to keep the total rank deficit at most one after each individual swap.

The [rank-six comparison](rank-six-conditions.md) gives eight explicit inputs separating three hypotheses. Each input splits. It also records the question raised at that stage about a five-element circuit in a deficient column. Finding a witness with a different circuit would not yet give a partition.

## Reproduce the finite checks

From the repository root, with Python 3.10 or later, run

```sh
python3 -B research/check.py
```

This checks the supplied data, both character formulas, the selected placement orbits, the small sink counts and the eight rank-six examples. Assertions must be enabled. Run the following command to **regenerate the three numerical tables** as well. It needs a C++17 compiler with a GCC-compatible command line. The default is `g++`. To select another compiler, append `--cxx clang++`, for example.

```sh
python3 -B research/check.py --rebuild
```

The driver compiles the three sources in a fresh temporary directory. It compares the new values against the committed tables and then runs the other checks. It uses the Python standard library, performs no network access and does not overwrite the supplied data.

| Input or calculation | How to check it | Expected result |
|---|---|---|
| [Two fixed Latin rows](data/latin.tsv) | [latin.cpp](latin.cpp) counts completions by removing perfect matchings from the bipartite graph of available column-symbol pairs. Each row contributes its sign and each removed symbol contributes its inversions in the column. The cache transports signs under relabelling. | 13 fixed-row cycle types. The matching equations hold for 24, 720 and 40,320 permutations. |
| [Character calculation](dimension.py) | Use the rectangular character and its conjugate partition on the same 80 cycle types. | Traces 782, 14, 54, 10, giving dimension 124 |
| [Evaluation matrix](data/evaluation.txt) | [brackets.cpp](brackets.cpp) recomputes each of its 124 rows of 124 digits from the certificate. | Determinant 2 modulo 3 |
| [Signed orbit sums](data/orbit-sums.tsv) | [prefix.cpp](prefix.cpp) evaluates 36 signed sums on each of the 124 test arrays. Follow the order in the certificate. | 4,464 integer entries and 124 weighted identities modulo 3 |
| [Small ranks in the hyperplane proof](hyperplanes.md) | `sink_cases()` enumerates the possible ordered pairs of sink sizes before the last argument. | Ranks 7, 8, 9 leave respectively 0, 0, 2 pairs. Section 6 excludes the last two. |
| [Rank-six boundary examples](rank-six-conditions.md) | `separation()` checks the eight matroids constructed by direct sums and truncation. | Each has six basis rows and six basis columns. |

For `latin.tsv`, the cycle lengths are concatenated digits in increasing order. The signed count $c$ omits the second row sign. The unsigned count is the number of completions for one representative. First rows are fixed to the identity. Fixed points give zero and do not appear in the table.

These tests do not verify the hand arguments automatically. The [earlier rank-six proof](../rank-six/README.md) uses a different generator and checker. Its source-only replay is outside these commands.

**Disclosure.** OpenAI systems contributed substantially to discovery, writing, programming and verification. Independent external review and the novelty assessment are pending. Corrections to the sign normalization, the dimension argument and the two successive pivot rows would be especially helpful.
