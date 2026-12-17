# AI-assisted verification code for Three exchanges for rainbow bases.
"""Exact checks for the paving example. Run with python3 sharpness.py.

Labels (row, local_id) are bits numbered n*row+local_id. Each column
contains one label per row. The set of columns is kept ordered. We test
all swap words of length at most two, including repetitions, without
rejecting intermediate layouts. We also test each indicated 3-swap path.
"""
from collections import Counter
from functools import cache
from itertools import combinations, permutations
from math import comb


def check(n):
    rows = range(n)
    good = range(1, n)
    labels = [[1 << (n*i + a) for a in rows] for i in rows]
    row_sets = [sum(r) for r in labels]
    start = tuple(sum(labels[i][a] for i in rows) for a in rows)
    x = start[0]
    blocks = [x]
    for a in good:
        for i in rows:
            blocks.append((start[a] | row_sets[i]) ^ labels[i][a])
        for i, j in combinations(rows, 2):
            blocks.append(x ^ labels[i][0] ^ labels[j][0]
                          ^ labels[i][a] ^ labels[j][a])
    assert len(blocks) == 1 + (n-1)*(n + comb(n, 2))
    assert all(n <= b.bit_count() < n*n for b in blocks)
    intersection = max((b & c).bit_count() for b, c in combinations(blocks, 2))
    assert intersection == n-2
    # Thus each (n-1)-set belongs to at most one proper block and has a
    # basis extension. An n-set in a block has rank n-1 and is a circuit.
    @cache
    def bad(s):
        assert s.bit_count() == n
        return any((s & b) == s for b in blocks)

    assert all(not bad(s) for s in row_sets)
    assert tuple(map(bad, start)) == (True,) + (False,)*(n-1)

    def swap(layout, move):
        i, a, b = move
        delta = (layout[a] | layout[b]) & row_sets[i]
        assert delta.bit_count() == 2
        result = list(layout)
        result[a] ^= delta
        result[b] ^= delta
        return tuple(result)

    def defect(layout):
        return sum(map(bad, layout))

    moves = [(i, a, b) for i in rows for a, b in combinations(rows, 2)]
    m = n*comb(n, 2)
    assert len(moves) == len(set(moves)) == m
    hist = [Counter() for _ in range(3)]
    layouts = set()

    def visit(state, depth):
        layouts.add(state)
        hist[depth][defect(state)] += 1
        if depth < 2:
            for move in moves:
                visit(swap(state, move), depth+1)

    visit(start, 0)
    words = [sum(h.values()) for h in hist]
    assert words == [1, m, m*m]
    assert all(h[0] == 0 for h in hist)
    # Same row gives identity, a 3-cycle or two disjoint transpositions.
    # Two different rows give one transposition in each.
    assert len(layouts) == (1 + m + n*(2*comb(n, 3) + 3*comb(n, 4))
                            + comb(n, 2)**3)
    paths = 0
    for a, b in permutations(good, 2):
        for i, j in permutations(rows, 2):
            state = start
            bad_columns = []
            for move in ((i, 0, a), (j, a, b), (i, a, b)):
                state = swap(state, move)
                bad_columns.append([k for k in rows if bad(state[k])])
            assert bad_columns == [[a], [b], []]
            paths += 1
    assert paths == n*(n-1)**2*(n-2)
    # Also run the public selector on the smallest tight example.
    if n == 5:
        from exchanges import canonical, complete

        def rank_oracle(entries):
            mask = sum(labels[i][a] for i, a in entries)
            if len(entries) < n:
                return len(entries)
            return n - int(any((mask & h) == mask for h in blocks))

        final, steps = complete(canonical(n), rank_oracle)
        assert len(steps) == 3 and [v[2] for _, _, v in steps] == [1, 1, 0]
        B = start
        for move, _, _ in steps:
            B = swap(B, move)
        assert defect(B) == 0 and all(rank_oracle(c) == n for c in final)

    print(f"n={n} blocks={len(blocks)} max_intersection={intersection}"
          f" words_by_length={words} total_words={sum(words)}"
          f" distinct_layouts={len(layouts)} solutions_le2=0"
          f" checked_paths_D1110={paths}")
    print("  D_histogram_by_length", [dict(sorted(h.items())) for h in hist])
    bad.cache_clear()
    layouts.clear()


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions must be enabled")
    for rank in (5, 6, 7, 8, 10):
        check(rank)
    print("PASS")
