# AI-assisted verification code for Sequential Rota placements.
"""Exact checks for sequential placement in dimension six. Python 3.10+, standard library."""
from functools import lru_cache
from itertools import combinations, permutations, product
from math import prod
from random import Random

if not __debug__:
    raise SystemExit("Run without -O to enable checks.")
D = tuple(range(6))
P3, P6 = list(permutations(range(3))), list(permutations(D))
edges = list(combinations(D, 2))
parts = [((0,)+s, tuple(i for i in D[1:] if i not in s)) for s in combinations(D[1:], 2)]


def sign(p):
    return (-1)**sum(x > y for i,x in enumerate(p) for y in p[i+1:])


def order(row, p):
    return tuple(row[i] for i in p)


def basis(n):
    return tuple(tuple(int(i == j) for i in range(n)) for j in range(n))


def factors(f, e, g, a, b, det):
    """The two factors, with the same letter ordering as the table in the paper."""
    d,l,x = e
    r,s,y = g
    u,v,z = a
    i,j,k = b
    if f == 'U':
        return det(d,r,u)*det(l,s,v)*(det(z,y,k)*det(i,x,j)+det(z,x,j)*det(i,y,k))
    return det(d,r,k)*det(l,s,z)*(det(i,x,u)*det(j,y,v)+det(j,x,u)*det(i,y,v))


def slots(role, u, t):
    d,e,x = u
    p,q,y = t
    return dict(E=(d,e,p,q,y,x), F=(d,e,p,q,x,y), B=(p,q,y,d,x,e), A=(d,e,x,y,p,q))[role]


def unit_h(rows):
    """Integral mixed Pfaffians on unit-vector columns, using signed missing pairs."""
    pairs, overall = [], 1
    for col in zip(*rows):
        if len(set(col)) < 4:
            return 0
        missing = tuple(i for i in D if i not in col)
        overall *= sign(col + missing)
        pairs.append(missing)
    def mixed(triple):
        p = sum(order(pairs, triple), ())
        return sign(p) if len(set(p)) == 6 else 0
    return overall*sum(mixed(x)*mixed(y) for x,y in parts)


def coefficients():
    # Normalize E in each grade. The remaining nine occurrences per grade
    # must use each axis three times. Within-column repetitions kill both sides.
    def prepare(f):
        def det(*cols):
            return sign(cols) if len(set(cols)) == 3 else 0
        bank = []
        for w in product(range(3), repeat=9):
            if any(w.count(i) != 3 for i in range(3)):
                continue
            rows = ((0,1,2), w[:3], w[3:6], w[6:])
            value = factors(f, *rows, det)
            active = tuple(slots(role, r, (-1,)*3) if f == 'U' else
                           slots(role, (-1,)*3, tuple(i+3 for i in r))
                           for role,r in zip("EFAB",rows))
            repeated = any(len(set(c)-{-1}) != 4-c.count(-1) for c in zip(*active))
            if repeated:
                assert value == 0
            bank.append((None if repeated else active, value))
        return bank
    u, t = prepare('U'), prepare('T')
    assert len(u) == len(t) == 1680
    counts = {}
    for a,m in u:
        for b,n in t:
            value = 0 if (a is None or b is None) else unit_h(
                tuple(tuple(max(i,j) for i,j in zip(x,y)) for x,y in zip(a,b)))
            assert value == m*n
            counts[value] = counts.get(value,0)+1
    print("Balanced integer coefficients:", len(u)*len(t), sorted(counts.items()))


class F4(int):
    """0,1,w,w+1 in order, with w^2=w+1. Plain integer operands are scalars."""
    def __add__(self, other):
        return F4(int(self) ^ (int(other) if isinstance(other,F4) else other%2))
    __radd__ = __sub__ = __rsub__ = __add__
    def __neg__(self):
        return self
    def __mul__(self, other):
        j = int(other) if isinstance(other,F4) else other%2
        return F4(0 if not self or not j else 1+(int(self)+j-2)%3)
    __rmul__ = __mul__


def det(*rows):
    @lru_cache(None)
    def minor(cols):
        if not cols:
            return 1
        row = rows[-len(cols)]
        return sum((-1)**k * row[j] * minor(cols[:k]+cols[k+1:])
                   for k,j in enumerate(cols) if row[j])
    return minor(tuple(range(len(rows))))


def alt(test, A):
    return sum(sign(p)*test(order(A,p)) for p in P3)


def low_dimensional_identities():
    # The following expressions are multilinear, so test unit-vector inputs.
    unit = basis(3)
    for i,j,k in P3:
        for x,y,z in product(unit,repeat=3):
            left = det(z,y,unit[k])*det(unit[i],x,unit[j]) + det(z,x,unit[j])*det(unit[i],y,unit[k])
            assert left == x[k]*y[i]*z[j]+x[i]*y[j]*z[k]-2*x[k]*y[j]*z[i]
    for x,y,b,c in product(unit,repeat=4):
        for j in range(3):
            def term(a):
                u,v,w = a
                return (det(b,x,u)*det(c,y,v)+det(c,x,u)*det(b,y,v))*w[j]
            assert alt(term,unit) == det(b,x,y)*c[j]+det(c,x,y)*b[j]
    print("Signed three-dimensional identities verified")


def prefix(first, reduce):
    """Look only at the first three rows, with U labels first in each input."""
    for roles in P3:
        fixed = {}
        for f in ('U','T'):
            r = 0 if f == 'U' else 3
            E,F,B = (tuple(x[r:r+3] for x in first[i][r:r+3]) for i in roles)
            for pe,pf,pb in product(P3,repeat=3):
                e,g,b = order(E,pe),order(F,pf),order(B,pb)
                test = lambda a,e=e,g=g,b=b,f=f: factors(f,e,g,a,b,det)
                c = reduce(alt(test,basis(3)))
                if c:
                    fixed[f] = ((pe,pf,pb),test,c)
                    break
            else:
                break
        if len(fixed) == 2:
            raw = [slots(role,pu,tuple(3+i for i in pt))
                   for role,pu,pt in zip('EFB',fixed['U'][0],fixed['T'][0])]
            inv = tuple(raw[roles.index(0)].index(i) for i in D)
            orders = [order(raw[roles.index(i)],inv) for i in range(3)]
            return orders, inv, fixed
    raise AssertionError("No adapted prefix")


def fourth(data, row, reduce):
    orders, inv, fixed = data
    choices = []
    value = 1
    for f,r in [('U',0),('T',3)]:
        a = tuple(x[r:r+3] for x in row[r:r+3])
        _,test,c = fixed[f]
        assert reduce(alt(test,a)) == reduce(c*det(*a)) != 0
        p = next(p for p in P3 if reduce(test(order(a,p))))
        choices.append(tuple(i+r for i in p))
        value *= test(order(a,p))
    return orders+[order(slots('A',*choices),inv)], reduce(value)


def forms_and_h(cols):
    pairs = [{(i,j): det(*c,basis(6)[i],basis(6)[j]) for i,j in edges} for c in cols]
    terms = [(sign(a+b+c), (a,b,c)) for a,b,c in product(edges,repeat=3)
             if len(set(a+b+c)) == 6]
    def mixed(t):
        return sum(s*prod(pairs[j][e] for j,e in zip(t,pattern)) for s,pattern in terms)
    return pairs, sum(mixed(x)*mixed(y) for x,y in parts)


def fifth(cols, row, h, reduce):
    pairs, actual = forms_and_h(cols)
    assert h == reduce(actual) != 0
    def normal(j,v):
        a = [0]*6
        for (r,s),w in pairs[j].items():
            a[s] += w*v[r]
            a[r] -= w*v[s]
        return tuple(a)
    norm = [[normal(j,x) for x in row] for j in D]
    sums, chosen = {1:0,-1:0}, {}
    for p in P6:
        matrix = tuple(norm[j][p[j]] for j in D)
        d = det(*matrix)
        s = sign(p)
        sums[s] += d
        if reduce(d) and s not in chosen:
            chosen[s] = (p,matrix)
    for s in (1,-1):
        assert reduce(sums[s]) == reduce(s*det(*row)*h) != 0
    return chosen


def sixth(N,row,reduce):
    hit = [[reduce(sum(x*y for x,y in zip(n,v))) != 0 for v in row] for n in N]
    return next(p for p in P6 if all(hit[j][p[j]] for j in D))


def sample(q, special=False):
    rng = Random(37+q+special)
    reduce = (lambda x:x if isinstance(x,F4) else F4(x%2)) if q == 4 else (
        (lambda x:x%q) if q else (lambda x:x))
    def entry():
        return F4(rng.randrange(4)) if q == 4 else rng.randrange(q or 5)
    def fresh(n):
        while True:
            a = tuple(tuple(entry() for _ in range(n)) for _ in range(n))
            if reduce(det(*a)):
                return a
    def adapted(i):
        u = fresh(3)
        if special and i == 0:
            u = basis(3)
        if special and i == 1:
            w = F4(2) if q == 4 else 2
            u = tuple(tuple((1,w,w*w)[i*j%3] for i in range(3)) for j in range(3))
        return (tuple(v+tuple(entry() for _ in range(3)) for v in u) +
                tuple((0,0,0)+v for v in fresh(3)))
    first = [adapted(i) for i in range(3)]
    data = prefix(first,reduce)
    A = adapted(3)
    orders,h = fourth(data,A,reduce)
    cols = list(zip(*(order(r,p) for r,p in zip(first+[A],orders))))
    W = fresh(6)
    choices = fifth(cols,W,h,reduce)
    assert orders[0] == D and all(sorted(p) == list(D) for p in orders)
    for s,(p,N) in choices.items():
        Z = fresh(6)
        z = sixth(N,Z,reduce)
        for j in D:
            assert reduce(det(*cols[j],W[p[j]],Z[z[j]]))
    print('Q' if not q else 'GF(%d)'%q, 'Fourier' if special else 'seeded',
          'h =', h, 'both fifth parities, all final columns verified')


if __name__ == '__main__':
    coefficients()
    low_dimensional_identities()
    for q in (0,2,3,4,5,7):
        sample(q)
        if q in (4,7):
            sample(q,True)
