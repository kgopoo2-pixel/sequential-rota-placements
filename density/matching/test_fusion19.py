"""Exact finite diagnostics for the part-fusion proof. Standard library only."""
from fractions import Fraction as Q
from itertools import product, permutations, combinations
from collections import defaultdict
import json


def moments(n, k, seed):
    parts = range(k)
    alphabet = range(n)
    words = tuple(product(alphabet, repeat=k))
    f = {x: int((a*a + (seed+7)*a + 3*(a//7) + seed) % 29 < 9 + seed)
         for a, x in enumerate(words)}
    p = Q(sum(f.values()), n**k)
    assert 0 < p < 1
    h = {(): {(): p}}
    for size in (1, 2, 3):
        for S in combinations(parts, size):
            sums = defaultdict(int)
            for x in words:
                sums[tuple(x[i] for i in S)] += f[x]
            h[S] = {}
            for z, count in sums.items():
                y = dict(zip(S, z))
                h[S][z] = Q(count, n**(k-size)) - sum(
                    h[T][tuple(y[i] for i in T)]
                    for t in range(size) for T in combinations(S, t))
    energy = {S: sum(v*v for v in a.values()) / len(a) for S, a in h.items()}
    assert sum(energy.values()) <= p
    checked = 0
    for i, j in combinations(parts, 2):
        live = [(a, t) for a in parts if a not in (i, j) for t in alphabet]
        prev = [Q(2*t-1, 17) for t in range(len(live)+1)]
        prev2 = sum(b*b for b in prev)
        vectors = []
        costs = []
        for perm in permutations(alphabet):
            on = [x for x in words if x[j] == perm[x[i]]]
            newp = Q(sum(f[x] for x in on), len(on))
            delta = [newp-p]
            delta.extend(Q(sum(f[x] for x in on if x[a] == t), n**(k-2))
                         - newp - h[(a,)][(t,)] for a, t in live)
            assert delta[0] == sum(h[i, j][z, perm[z]] for z in alphabet) / n
            for d, (a, t) in zip(delta[1:], live):
                S = tuple(sorted((i, j, a)))
                expected = 0
                for z in alphabet:
                    values = {i: z, j: perm[z], a: t}
                    expected += h[S][tuple(values[b] for b in S)]
                assert d == expected / n
            vectors.append(delta)
            costs.append(sum((a+b)**2 for a, b in zip(prev, delta))-prev2)
            checked += 1
        rhs = (energy[i, j] + n*sum(energy[tuple(sorted((i, j, a)))]
                                   for a in parts if a not in (i, j))) / (n-1)
        assert all(sum(v) == 0 for v in zip(*vectors))
        assert sum(costs) == len(costs)*rhs
        assert sum(sum(a*a for a in v) for v in vectors) == sum(costs)
    return checked


def repair(n):
    R = range(n)
    perms = tuple(permutations(R))
    masks = starts = 0
    counts = {2: 0, 3: 0}
    for mask in range(1 << (n*n)):
        bad = {(i, j) for i in R for j in R if mask >> (i*n+j) & 1}
        d = min(n-sum(x[i] == a for x in bad) for i in range(2) for a in R)
        if len(bad) >= d*d:
            continue
        masks += 1
        total = 0
        for start in perms:
            starts += 1
            initial = sum(p in bad for p in enumerate(start))
            total += initial
            # Try both preferences, exercising 3-cycles even when a 2-swap works.
            for prefer_two in (True, False):
                sig = list(start)
                remaining = initial
                while remaining:
                    x = next(a for a in R if (a, sig[a]) in bad)
                    y = sig[x]
                    options = [(r, t) for r in R if (r, y) not in bad
                               for t in R if (x, sig[t]) not in bad
                               if t == r or (t, sig[r]) not in bad]
                    r, t = min(options, key=lambda rt: (rt[0] == rt[1]) != prefer_two)
                    if t == r:
                        sig[x], sig[r] = sig[r], y
                        counts[2] += 1
                    else:
                        sig[x], sig[t], sig[r] = sig[t], sig[r], y
                        counts[3] += 1
                    new = sum(p in bad for p in enumerate(sig))
                    assert new < remaining
                    remaining = new
                assert sorted(sig) == list(R)
                assert sum(x != y for x, y in zip(sig, start)) <= 3*initial
                # Two already merged parts, each with two original coordinates.
                # A terminal permutation of the merged indices lifts all four.
                lift = [(z, start[z], sig[z], n-1-sig[z]) for z in reversed(start)]
                assert all(sorted(col) == list(R) for col in zip(*lift))
                assert all((a, b) not in bad for a, _, b, _ in lift)
        assert n*total == len(perms)*len(bad)
    return masks, starts, counts[2], counts[3]


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    cases = [(n, k, s) for n, k in [(2, 5), (3, 4), (4, 4)] for s in [1, 3, 5]]
    raw = sum(moments(*case) for case in cases)
    masks, starts, swaps, cycles = map(sum, zip(*(repair(n) for n in (2, 3, 4))))
    assert swaps and cycles
    print(json.dumps(dict(product_cases=len(cases), raw_permutations=raw,
                          masks=masks, permutation_starts=starts, lifts=2*starts,
                          two_swaps=swaps, three_cycles=cycles), sort_keys=True))
