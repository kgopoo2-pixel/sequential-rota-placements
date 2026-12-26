"""Finite GF(2) checks for a prescribed labelled replacement and flat count."""
from collections import Counter
import json
from math import comb
from random import Random

def span(vectors):
    space = {0}
    for v in vectors:
        space |= {v ^ w for w in space}
    return space

def test(rows, s, counts):
    n, m = len(rows), len(rows) - s
    assert 1 <= s <= n // 2 and all(len(a) == n for a in rows)
    assert all(len(span(a)) == 2**n for a in rows)
    R = [[(i,j) for j in range(m)] for i in range(n)]
    def value(x):
        return rows[x[0]][x[1]]
    def closure(A):
        return span(map(value, A))
    Y = [a[0] for a in R]
    assert len(closure(Y)) == 2**n
    def inside(i, H):
        return all(value(t) in H for t in R[i])
    # Enumerate ambient hyperplanes independently. Only a spanning trace
    # defines a hyperplane of the original occurrence restriction.
    by_r, codes = Counter(), set()
    eligible = True
    for normal in range(1, 2**n):
        H = {v for v in range(2**n) if (v & normal).bit_count() % 2 == 0}
        eligible &= 2*sum(inside(i,H) for i in range(n)) < n
        trace = [(i,j) for i in range(n) for j in range(n) if rows[i][j] in H]
        if closure(trace) != H:
            continue
        r, i = min((sum(v not in H for v in row), i) for i,row in enumerate(rows))
        base = [x for x in trace if x[0] == i]
        tail = []
        for x in trace:
            if value(x) not in closure(base + tail):
                tail.append(x)
        assert len(tail) == r - 1 and closure(base + tail) == H
        code = (i, tuple(base), tuple(tail))
        assert code not in codes
        codes.add(code)
        by_r[r] += 1
    for r in range(1,n+1):
        assert by_r[r] <= n * comb(n,r) * (n*n)**(r-1)
    counts['original_hyperplanes'] += len(codes)
    counts['count_bounds'] += n
    if not eligible:
        counts['skipped_residual'] += 1
        return
    counts['eligible'] += 1
    for i in range(n):
        H = closure(Y[:i]+Y[i+1:])
        for e in R[i]:
            def check(A):
                assert len(A)==n and e in A and sorted(x[0] for x in A)==list(range(n))
                assert all(x in R[x[0]] for x in A)
                assert len(closure(A))==2**n and len(set(Y)-set(A))<=3
            counts['prescriptions'] += 1
            if value(e) not in H:
                check(Y[:i]+Y[i+1:]+[e])
                counts['direct'] += 1
                continue
            I = set(range(n)) - {i}
            circuit = [j for j in I if value(e) not in closure(Y[t] for t in I-{j})]
            assert circuit
            for j in circuit:
                W = [e]+[Y[t] for t in I-{j}]
                assert closure(W)==H
                if not inside(j,H):
                    check(W+[next(t for t in R[j] if value(t) not in H)])
                    counts['one_repair'] += 1
                    continue
                counts['helper_cases'] += 1
                failed = successes = 0
                for l in I-{j}:
                    W0 = [x for x in W if x!=Y[l]]
                    H0 = closure(W0)
                    if inside(j,H0):
                        failed += 1
                    elif not inside(l,H):
                        a = next(t for t in R[j] if value(t) not in H0)
                        b = next(t for t in R[l] if value(t) not in H)
                        check(W0+[a,b])
                        successes += 1
                assert failed <= s-1 and successes > 0
                counts['successful_helpers'] += successes
                counts['positive_tight_failures'] += int(0 < failed == s-1)

def main():
    counts = Counter()
    # With e=2 in row zero and j=1, R_j lies in H and misses direction 4.
    unit = [1,2,4,8,16,32]
    test([unit,[2,8,16,32,1,4],[4,1,22,31,49,2],[8,1,55,57,16,11],
          [16,1,37,3,28,22],[32,1,25,45,48,7]], 2, counts)
    assert counts['positive_tight_failures'] > 0
    rng = Random(190032)
    for n in range(3,8):
        for run in range(60):
            rows = []
            for i in range(n):
                row = [1<<i]
                while len(row)<n:
                    v = rng.randrange(1,2**n)
                    if v not in span(row):
                        row.append(v)
                rows.append(row)
            test(rows, 1+run%(n//2), counts)
    print(json.dumps(dict(counts),sort_keys=True))

if __name__=='__main__':
    main()
