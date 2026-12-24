"""Compute the characteristic-zero multiplicity by two rectangular Frobenius formulas."""
from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import permutations, product
from math import prod


def cycle_type(p):
    unseen = set(range(len(p)))
    out = []
    while unseen:
        j = min(unseen)
        n = 0
        while j in unseen:
            unseen.remove(j)
            n += 1
            j = p[j]
        out.append(n)
    return tuple(sorted(out))

@cache
def power_coefficient(parts, bins):
    """Coefficient in a product of power sums. Sorting capacities exploits symmetry only."""
    if not parts:
        return int(not any(bins))
    k = parts[0]
    value = 0
    for size, multiplicity in Counter(bins).items():
        if size < k:
            continue
        new = list(bins)
        new.remove(size)
        new.append(size - k)
        value += multiplicity * power_coefficient(parts[1:], tuple(sorted(new)))
    return value

@cache
def alternant(rows, cols):
    target = [cols + rows - i - 1 for i in range(rows)]
    delta = tuple(reversed(range(rows)))
    out = Counter()
    for p in permutations(range(rows)):
        s = (-1) ** sum((p[i] > p[j] for i in range(rows) for j in range(i + 1, rows)))
        capacity = tuple(sorted((target[i] - delta[p[i]] for i in range(rows))))
        if min(capacity) >= 0:
            out[capacity] += s
    return tuple(((c, v) for c, v in out.items() if v))

@cache
def character(rows, cols, parts):
    return sum((s * power_coefficient(parts, c) for c, s in alternant(rows, cols)))


def verify():
    H = [tuple([(a * j + b) % 5 for j in range(5)] + [5]) for a in range(1, 5) for b in range(5)]
    outer = [p for p in permutations(range(4)) if p[0] // 2 == p[1] // 2]
    inner = Counter(map(cycle_type, H))
    block = Counter(map(cycle_type, outer))
    report = []
    all_types = set()
    for shape, count in sorted(block.items()):
        value = Fraction()
        for cycles in product(inner, repeat=len(shape)):
            nu = tuple(sorted((cycle * length for length, kind in zip(shape, cycles) for cycle in kind), reverse=True))
            all_types.add(nu)
            sign = (-1) ** (24 - len(nu))
            direct = sign * character(6, 4, nu)
            transpose = character(4, 6, nu)
            assert direct == transpose
            value += Fraction(prod((inner[t] for t in cycles)) * direct, 20 ** len(shape))
        assert value.denominator == 1
        report.append(dict(row_cycle=list(shape), count=count, trace=int(value)))
    rank = Fraction(sum((x['count'] * x['trace'] for x in report)), 8)
    degree = character(4, 6, (1,) * 24)
    assert rank == 124 and degree == 140229804
    return dict(signed_original_and_transposed_agree=True, source_cycle_types=len(all_types), ordinary_S24_degree=degree, block_traces=report, rational_dimension=int(rank), affine_types=[dict(lengths=list(k), count=v) for k, v in sorted(inner.items())])
if __name__ == '__main__':
    print(verify())
