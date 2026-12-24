"""Finite checks for the algebraic drafts and rank-six examples, Python 3.10+.
Add --rebuild to recompute the tables with a C++17 compiler.
"""
import argparse
from collections import Counter
from itertools import combinations, permutations, product
import json
import math
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
import dimension
ROOT = Path(__file__).resolve().parent
DATA = ROOT / 'data'
S = tuple(range(6))
P = tuple(permutations(S))


def load(name):
    return (DATA / name).read_bytes()


def sign(p):
    return (-1) ** sum((i > j for i, j in combinations(p, 2)))


def latin():
    """Signed fixed-first-two-row count table. Check the weight convolution.
    Composing pi on the left with rho replaces the matching by rho(M).
    We test every permutation rho using its image matching and a sum over
    unordered pairs. Use --rebuild for signed and unsigned counts from matching deletion.
    """
    counts = {}
    for line in load('latin.tsv').decode().splitlines()[1:]:
        n, typ, c, completions = line.split()
        assert int(completions) >= abs(int(c)) and (int(completions) + int(c)) % 2 == 0
        counts[int(n), typ] = int(c)
    out = {}
    for n, delta in [(4, 576), (6, 199065600), (8, math.factorial(8) * math.factorial(7) * 6210846720)]:
        p = n - 1
        pairs = Counter()
        total = 0
        for t in permutations(range(n)):
            lens = dimension.cycle_type(t)
            typ = ''.join(map(str, sorted(lens)))
            c = 0 if 1 in lens else counts[n, typ]
            d = sign(t) * c
            assert d * math.factorial(n) ** 2 == delta * math.prod((1 + (-1) ** k for k in lens))
            total += d
            pairs[tuple(sorted(t[:2]))] += d
        assert total * math.factorial(n) == delta
        h = pow(2, -1, p) * (-1) ** (n // 2 + 1)
        checked = 0
        # Left composition changes the matching to its image under r.
        for r in permutations(range(n)):
            assert h * sum((pairs[tuple(sorted(r[j:j + 2]))] for j in range(0, n, 2))) % p == 1
            checked += 1
        out[n] = checked
    return out


def characteristic_three(cert):
    """Test the saved mod-3 evaluation matrix and linear relation.
    The rebuild option checks both tables entry by entry.
    """
    tests = cert['axis_word_tests']
    w = [x['coefficient'] for x in cert['weights']]
    A = [list(map(int, s.split())) for s in load('orbit-sums.tsv').decode().splitlines()]
    n = cert['ambient_dimension']
    assert len(A) == len(tests) == n == 124 and len(w) == 36
    lines = load('evaluation.txt').decode().splitlines()
    assert len(lines) == n and all((len(line) == n for line in lines))
    raw = bytes(map(int, ''.join(lines)))
    assert len(raw) == n * n and max(raw) < 3
    mat = [list(raw[i:i + n]) for i in range(0, n * n, n)]
    det = 1
    for j in range(n):
        pivot = next((i for i in range(j, n) if mat[i][j]))
        if pivot != j:
            mat[j], mat[pivot] = (mat[pivot], mat[j])
            det = -det
        # The two possible nonzero pivots are self-inverse modulo three.
        v = mat[j][j]
        det = det * v % 3
        for i in range(j + 1, n):
            m = mat[i][j] * v % 3
            if m:
                mat[i] = [(a - m * b) % 3 for a, b in zip(mat[i], mat[j])]
    assert det == 2
    hist = Counter()
    for board, row in zip(tests, A):
        assert len(row) == len(w) and len(board) == 4
        value = math.prod((sign(line) if sorted(line) == list(range(6)) else 0 for line in board)) % 3
        assert sum((x * y for x, y in zip(row, w))) % 3 == value
        hist[value] += 1
    assert hist == {0: 24, 1: 37, 2: 63}
    return dict(determinant=det, equalities=len(tests), targets=dict(sorted(hist.items())))


def separation():
    """8 boards from direct sums and truncations. The indices run down the rows."""
    E = set(range(36))
    A = set(range(4))
    B = set(range(4, 7))
    row = [{i + 6 * j for j in range(6)} for i in range(6)]
    cases = []
    for s, f, h in product((3, 2), (7, 8), (10, 11)):
        F = set(range(f))
        H = set(range(h))

        def rank(X):
            return min(6, 5 + len(X - H), 4 + len(X - F), min(2, len(A & X)) + min(s, len(B & X)) + len(X - A - B))
        assert all((rank(x) == 6 for x in row))
        cols = [{i + 6 * ((i + k) % 6) for i in range(6)} for k in range(6)]
        assert set.union(*cols) == E and all((rank(x) == 6 for x in cols))
        triples = 0
        events = 0
        for i, j, k in combinations(range(6), 3):
            for xs in product(row[i], row[j], row[k]):
                triples += 1
                events += rank(set(xs)) < 3
        maxima = {4: 0, 5: 0}
        # Outside H only the count matters. Six outside entries are independent.
        for mask in range(1 << h):
            inside = {i for i in range(h) if mask >> i & 1}
            for extra in range(6):
                X = inside | set(range(h, h + extra))
                d = rank(X)
                if d in maxima:
                    maxima[d] = max(maxima[d], len(X))
        assert triples == 4320 and (events, maxima[4], maxima[5]) == (4 + int(s == 2), f, h)
        cases.append([events, f, h])
    return cases


AFFINE = tuple((tuple([(a * x + b) % 5 for x in range(5)] + [5]) for a in (1, 2, 3, 4) for b in range(5)))
PAIR_GROUP = tuple((q for q in permutations(range(4)) if {tuple(sorted(q[:2])), tuple(sorted(q[2:]))} == {(0, 1), (2, 3)}))


def times(p, q):
    return tuple((p[i] for i in q))


def inv(p):
    return tuple((p.index(i) for i in range(len(p))))


class Weights:
    """Encode placement orbits using three H-cosets after fixing row zero."""

    def __init__(self, certificate):
        assert len(set(AFFINE)) == 20 and len(PAIR_GROUP) == 8
        self.cos = {}
        reps = []
        for p in P:
            if p not in self.cos:
                reps.append(p)
                for h in AFFINE:
                    self.cos[times(h, p)] = len(reps) - 1
        assert len(reps) == 36 and set(self.cos) == set(P)
        assert set(Counter(self.cos.values()).values()) == {20}
        self.codes = [0] * 36 ** 3
        self.sizes = []
        for k, d in enumerate(certificate['weights'], 1):
            t = [S, *[tuple(x) for x in d['representative']]]
            assert all((sorted(x) == list(S) for x in t)) and d['coefficient'] in (1, 2)
            seen = set()
            for q in PAIR_GROUP:
                pivot = inv(t[q[0]])
                normal = [times(t[r], pivot) for r in q[1:]]
                for h in AFFINE:
                    x, y, z = (self.cos[times(v, h)] for v in normal)
                    seen.add((x * 36 + y) * 36 + z)
            for at in seen:
                assert self.codes[at] == 0
                self.codes[at] = k
            self.sizes.append(len(seen) * 20 ** 3)


def validate(cert):
    assert cert["ambient_dimension"] == 124 and cert["base_field"] == 3
    assert len(cert["weights"]) == 36
    for item in cert["weights"]:
        assert len(item["representative"]) == 3
        assert all(type(i) is int for row in item["representative"] for i in row)
        assert type(item["coefficient"]) is int
    for name, counts in [("axis_word_tests", [4]*6), ("bracket_slots", [6]*4)]:
        assert len(cert[name]) == 124
        for grid in cert[name]:
            assert len(grid) == 4 and all(len(row) == 6 for row in grid)
            assert all(type(x) is int for row in grid for x in row)
            assert Counter(x for row in grid for x in row) == dict(enumerate(counts))


def rebuild(cxx, cert, weights):
    """Regenerate all three tables. The cached tables only enter the comparisons."""
    with TemporaryDirectory() as tmp:
        tmp = Path(tmp)

        def run(name, *files):
            exe = tmp / (name + ".exe")
            subprocess.run([cxx, "-std=c++17", "-O3", str(ROOT / (name + ".cpp")),
                            "-o", str(exe)], check=True)
            subprocess.run([str(exe), *(str(tmp / f) for f in files)], check=True)

        def write(name, rows):
            (tmp / name).write_text("".join(" ".join(map(str, row)) + "\n" for row in rows),
                                    encoding="ascii")

        write("words", (sum(grid, []) for grid in cert["axis_word_tests"]))
        write("diagrams", (sum(grid, []) for grid in cert["bracket_slots"]))
        write("group", [[weights.cos[p] for p in P], weights.codes, [len(cert["weights"])]])
        run("latin", "counts")
        counts = load("latin.tsv").splitlines()[1:]
        assert [s.split() for s in (tmp / "counts").read_bytes().splitlines()] == [s.split() for s in counts]
        run("brackets", "words", "diagrams", "matrix")
        assert (tmp / "matrix").read_bytes() == bytes(map(int, "".join(load("evaluation.txt").decode().splitlines())))
        run("prefix", "group", "words", "sums")
        assert (tmp / "sums").read_bytes().splitlines() == load("orbit-sums.tsv").splitlines()
        print("Rebuilt from source: 13 Latin rows, 15,376 matrix entries, 4,464 orbit sums")


def sink_cases():
    """Reproduce the three small arithmetic rows of the hyperplane draft."""
    def partitions(total, floor=2):
        yield ()
        for u in range(floor, total + 1):
            for rest in partitions(total - u, u):
                yield (u, *rest)

    survivors = {}
    for n in (7, 8, 9):
        shapes = [s for s in partitions(n - 1) if len(s) >= 3 and min(s) == 2]
        survivors[n] = []
        for g, h in product(shapes, repeat=2):
            J, K = 2*g.count(2) - 1, 2*h.count(2)
            if J + K > n - 2:
                continue
            out_g, out_h = n - 1 - sum(g), n - 1 - sum(h)
            degree = 4 if max(g) == 2 and out_g else 3
            if max(h) < degree:
                out_h -= 1
            if out_h < 0:
                continue
            a, b = max(0, J - out_h), max(0, K - out_g)
            if a*b <= a*max(0, max(h)-3) + b*max(0, max(g)-3):
                survivors[n].append((g, h))
    assert not survivors[7] and not survivors[8]
    assert survivors[9] == [((2, 3, 3), (2, 2, 2)), ((2, 3, 3), (2, 2, 3))]
    return {n: len(v) for n, v in survivors.items()}


def main():
    if not __debug__:
        raise SystemExit("Assertions must be enabled. Remove -O or PYTHONOPTIMIZE.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rebuild", action="store_true", help="recompute tables in C++17")
    parser.add_argument("--cxx", default="g++", help="path to a GCC-compatible C++ compiler")
    args = parser.parse_args()
    cert = json.loads(load("certificate.json"))
    validate(cert)
    weights = Weights(cert)
    assert sum(weights.sizes) == 29928000
    traces = dimension.verify()
    assert traces["source_cycle_types"] == 80
    assert [x["trace"] for x in traces["block_traces"]] == [782, 14, 54, 10]
    if args.rebuild:
        rebuild(args.cxx, cert, weights)
    else:
        print("Using supplied tables. Add --rebuild to regenerate them.")
    print("Matching equations by order:", latin())
    print("Characteristic 3, dimension 124:", characteristic_three(cert))
    print("Sink pairs remaining for the final argument:", sink_cases())
    print("Rank six, separating examples (e, f, h):", separation())


if __name__ == "__main__":
    main()
