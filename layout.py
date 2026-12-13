# AI-assisted verification code for Sequential Rota placements.
"""Check the all-field online extension of Sequential Rota placements.

Python 3.10+, standard library. Keep check.py beside this file.
Run python -B layout.py. All 7 identities are checked as polynomials.
The assertions for the second layout in the paper use the physical
column maps directly. No random sampling or elimination is required.
"""
from collections import Counter
from math import prod
from itertools import permutations, product, combinations_with_replacement
from check import D, P3, F4, alt, basis, det, order, sign, unit_h, fifth, sixth

if not __debug__:
    raise SystemExit("Assertions required")

J = (0, 1, 2)
UNITS = basis(3)
AXES = tuple(product(J, repeat=3))
FOURIER = tuple(tuple(F4((1,2,3)[i*j % 3]) for i in J) for j in J)
LAYOUT = {0:D, 3:(2,5,0,3,4,1), 4:(1,0,5,3,4,2), 7:(5,2,1,3,4,0)}
# Physical rows E,F,B,A. Entries in each list give the columns occupied by
# the corresponding triple in the letter order of the paper.
POSITIONS = {
    'U':((0,2,3), (1,3,5), (2,4,5), (3,4,5)),
    "T":((5,4,1), (4,2,0), (3,1,0), (1,2,0))
}
# T row B carries (u',v',w') and row A carries (x',y',z').
# Check grade masks.
for r in range(4):
    assert sorted(POSITIONS['U'][r]+POSITIONS['T'][r]) == list(D)


def H(first, second, third, fourth):
    e,f,g = first
    u,v,w = second
    b,c,d = third
    x,y,z = fourth
    return (det(g,v,x)*det(w,d,z)
            * (det(f,b,e)*det(c,y,u) + det(f,b,u)*det(c,y,e)))


def odd():
    # In this test, each physical triple is in order of increasing column.
    # The sign differs by a fixed minus from ordering both grades by letters.
    rows = {}
    sums = {}
    for grade in 'UT':
        table = []
        for p in product(P3, repeat=3):
            slots = []
            letters = []
            for r,t in enumerate((J,)+p):
                ids = POSITIONS[grade][r]
                placed = dict(zip(sorted(ids), t))
                slots.append(placed)
                letters.append(tuple(UNITS[placed[j]] for j in ids))
            if grade == 'T':
                letters[1],letters[2] = letters[2],letters[1]
            table.append((slots, H(*letters), prod(sign(q) for q in p)))
        rows[grade] = table
        sums[grade] = sum(h*s for _,h,s in table)
    distribution = Counter()
    for u,h,s in rows['U']:
        for t,k,r in rows['T']:
            m = tuple(tuple(u[i][j] if j in u[i] else 3+t[i][j] for j in D) for i in range(4))
            value = unit_h(m)
            assert value == -h*k
            distribution[s*r*value] += 1
    assert sum(distribution.values()) == 6**6
    total = sum(n*k for k,n in distribution.items())
    assert total == -sums['U']*sums['T'] == 16
    print("Signed integer sum in increasing-column order:", total, sorted(distribution.items()))


def read_fixed(grade, i, E, F):
    pos = POSITIONS[grade]
    placed = [dict(zip(pos[k],row)) for k,row in enumerate((E,F))]
    phi = LAYOUT[i]
    assert sorted(phi) == list(D)
    return tuple(tuple(placed[r ^ int(i>=4)][phi[j]] for j in pos[r]) for r in (0,1))


def factor(grade, i, E, F, B, A):
    first,second = read_fixed(grade, i, E, F)
    return H(first,second,B,A) if grade == 'U' else H(first,B,second,A)


def binary_coeff(grade,i,F,B):
    return int(alt(lambda a:factor(grade,i,UNITS,F,B,a),UNITS)) % 2


def ordinary():
    # The two tables must agree as trilinear polynomials, including repeated axes.
    for grade in 'UT':
        for F in product(UNITS, repeat=3):
            u,v,w = F
            if grade=='U':
                rhs = u[1]*v[0]*w[2] + u[2]*v[1]*w[0]
            else:
                rhs = u[2]*v[1]*w[0] + u[0]*v[2]*w[1]
            for i in [0,3]:
                assert sum(binary_coeff(grade,i,F,B) for B in permutations(UNITS))%2 == rhs%2
    print("Ordinary grades: 108 coefficient comparisons")


# A digit string r stands for X_{r[0]} Y_{r[1]} Z_{r[2]}.
# A coefficient 2 is omega, a coefficient 3 is omega squared.
CERTS = {
    ('U',0,3): ('102 3*121 2*200 210', '2*020 120 3*211'),
    ('U',0,4): ('021 102', '210'),
    ('U',0,7): ('020 3*100 102 2*210', '2*002 100 3*120'),
    ('U',3,4): ('2*011 012 2*121 2*201', '3*011 3*021 3*112'),
    ('U',3,7): ('012 120', '201'),
    ('T',0,3): ('2*021 102 201', '012 021 3*201'),
    ('T',4,7): ('012 021 122 211', '102 3*112 2*121 201 221')
}


def decode(text):
    for word in text.split():
        c,_,digits = word.rpartition('*')
        q = tuple(map(int,digits))
        assert q in AXES
        yield F4(int(c or '1')), q


def tensor(grade,i):
    return {j:F4(alt(lambda a:factor(grade,i,UNITS,FOURIER,order(UNITS,j),a),UNITS))
            for j in AXES}


def verify_certificates():
    # Mixed degrees (2,2,2). A monomial is represented by a sorted pair of
    # indices for each of three independent vector variables. Squares stay squares.
    monomials = tuple(product(combinations_with_replacement(J,2),repeat=3))
    assert len(monomials)==216
    for (grade,i,j),polys in CERTS.items():
        values = dict.fromkeys(monomials,F4(0))
        for label,poly in zip((i,j),polys):
            for q,t in tensor(grade,label).items():
                for c,v in decode(poly):
                    term = tuple(tuple(sorted(z)) for z in zip(q,v))
                    for p in P3:
                        values[order(term,p)] += c*t
        want = {tuple((k,k) for k in p) for p in P3}
        assert set(values)==set(monomials)
        assert all(c==int(key in want) for key,c in values.items())
        print("Verified",grade,i,j,"on all",len(monomials),"coefficients")


def f4(x):
    return x if isinstance(x, F4) else F4(x % 2)


def physical_example(expected, left, right):
    """Two Fourier grades. Use the original label in each physical column."""
    def make_row(U,T):
        # Arbitrary lifts of the quotient vectors in the first three slots.
        row = tuple(tuple(F4(int(x)) for x in v) + tuple(F4((i+2*j+1)%4) for j in J)
                    for i,v in enumerate(U))
        row += tuple((0,0,0)+tuple(F4(int(x)) for x in v) for v in T)
        assert f4(det(*row))
        return row
    def raw(r,i,p=J,q=J):
        ids = POSITIONS['U'][r]+POSITIONS['T'][r]
        source = p+tuple(3+t for t in q)
        arr = dict(zip(order(LAYOUT[i],ids),source))
        return tuple(arr[c] for c in D)
    # Restore the given first order before looking at the second row.
    E = make_row(UNITS,UNITS)
    relabel = tuple(raw(0,0).index(j) for j in D)
    assert order(raw(0,0),relabel)==D
    F = make_row(FOURIER,FOURIER)
    fixed = (D,order(raw(1,0),relabel))
    B = make_row(left,right)
    triples = {'U':tuple(v[:3] for v in B[:3]), 'T':tuple(v[3:] for v in B[3:])}
    def test(g,i,p,a):
        return f4(factor(g,i,UNITS,FOURIER,order(triples[g],p),a))
    for i in LAYOUT:
        moves = {g:next((p for p in P3 if f4(alt(lambda a:test(g,i,p,a),UNITS))),None)
                 for g in 'UT'}
        if all(moves.values()):
            break
    else:
        raise AssertionError("No common virtual order")
    assert i == expected
    third = order(raw(2,i,moves['U'],moves['T']),relabel)
    A = make_row(FOURIER,UNITS)
    h = F4(1)
    selected = []
    for g,j in [('U',0),('T',3)]:
        incoming = tuple(v[j:j+3] for v in A[j:j+3])
        q = next(q for q in P3 if test(g,i,moves[g],order(incoming,q)))
        selected.append(q)
        h *= test(g,i,moves[g],order(incoming,q))
    orders = fixed+(third,order(raw(3,i,*selected),relabel))
    assert orders[0]==D and all(sorted(p)==list(D) for p in orders)
    cols = list(zip(*(order(r,p) for r,p in zip((E,F,B,A),orders))))
    W = basis(6)
    both = fifth(cols,W,h,f4)
    assert set(both)=={1,-1}
    for parity,(p,N) in both.items():
        assert sign(p)==parity and sorted(p)==list(D)
        Z = tuple(reversed(basis(6)))
        z = sixth(N,Z,f4)
        assert sorted(z)==list(D)
        assert all(f4(det(*cols[j],W[p[j]],Z[z[j]])) for j in D)
    print("GF(4) physical map",i,"h =",int(h),"both fifth parities verified")


def examples():
    # On the final two inputs maps 0 and 3 cannot work in both grades.
    physical_example(0, UNITS, UNITS)
    physical_example(3, ('001','123','132'), UNITS)
    physical_example(4, ('001','123','132'), ('001','100','123'))
    physical_example(7, ('001','111','123'), ('001','010','132'))


if __name__ == "__main__":
    odd()
    ordinary()
    verify_certificates()
    examples()
