# AI-assisted verification code for Sequential Rota placements.
"""Section 6. All six arrivals one at a time. Run beside check.py with assertions enabled."""
from itertools import product
from random import Random
from check import D, P3, alt, basis, det, factors, fifth, fourth, order, sixth, slots

# Each of the first four input rows lists the three outside labels first.
# The subspace is known from the start. It is spanned by the last three axes.
def split(row,r):
    return tuple(x[r:r+3] for x in row[r:r+3])


def second(E,F,mod):
    # The first row stays in its original physical order.
    parts = {}
    for f,r in [('U',0),('T',3)]:
        e = split(E,r)
        for p in P3:
            g = order(split(F,r),p)
            normals = tuple(tuple(det(u,v,a) for a in basis(3)) for u,v in zip(e,g))
            if mod(det(*normals)):
                parts[f] = (e,g,p)
                break
        assert f in parts
    raw = slots('E',(0,1,2),(3,4,5))
    inv = tuple(raw.index(i) for i in D)
    fslots = slots('F',parts['U'][2],tuple(3+j for j in parts['T'][2]))
    return [D,order(fslots,inv)], inv, parts


def third(data,B,mod):
    orders,inv,parts = data
    fixed,ids = {},[]
    for f,r in [('U',0),('T',3)]:
        e,g,_ = parts[f]
        for swap,p in product(range(2 if f == 'T' else 1),P3):
            perm = (1,0,2) if swap else (0,1,2)
            b = order(split(B,r),p)
            test = lambda a,f=f,u=order(e,perm),v=order(g,perm),b=b: factors(f,u,v,a,b,det)
            c = mod(alt(test,basis(3)))
            if c:
                fixed[f] = (None,test,c)
                ids.append(tuple(r+i for i in p))
                break
        assert f in fixed
    if swap:  # the T choice changes only the interpretation of columns 2 and 3
        inv = order((0,1,3,2,4,5),inv)
        for role in ('E','F'):
            pu,pt = [((0,1,2) if role=='E' else parts[f][2]) for f in 'UT']
            raw = slots(role,pu,(3+pt[1],3+pt[0],3+pt[2]))
            assert order(raw,inv) == orders[0 if role=='E' else 1]
    return (orders+[order(slots('B',*ids),inv)], inv, fixed), bool(swap)


def sample(q,force=False):
    rng = Random(918+q)
    mod = (lambda x:x%q) if q else (lambda x:x)
    def fresh(n):
        while True:
            a = tuple(tuple(rng.randrange(q or 4) for _ in range(n)) for _ in range(n))
            if mod(det(*a)):
                return a
    def adapted(i):
        u,t = fresh(3),fresh(3)
        if force and i < 2:
            u = t = order(basis(3),((1,2,0),(2,0,1))[i])
        if force and i == 2:
            u,t = basis(3),((1,0,0),(0,1,1),(0,1,-1))
        return (tuple(v+tuple(rng.randrange(q or 4) for _ in range(3)) for v in u) +
                tuple((0,0,0)+v for v in t))
    E = adapted(0)                       # original order
    F = adapted(1)
    pair = second(E,F,mod)
    B = adapted(2)
    prefix,swap = third(pair,B,mod)
    A = adapted(3)
    orders,h = fourth(prefix,A,mod)
    assert orders[:2] == pair[0] and orders[:3] == prefix[0]
    assert orders[0] == D and all(sorted(p)==list(D) for p in orders)
    if force:
        assert swap
    cols = list(zip(*(order(a,p) for a,p in zip([E,F,B,A],orders))))
    W = fresh(6)
    for p,N in fifth(cols,W,h,mod).values():
        Z = fresh(6)
        z = sixth(N,Z,mod)
        assert all(mod(det(*cols[j],W[p[j]],Z[z[j]])) for j in D)
    print('Q' if not q else 'GF(%d)'%q, 'forced swap' if force else 'seeded',
          'swap =',swap,'h =',h,'both fifth parities verified')


if __name__ == '__main__':
    for q in (0,2,3,5):
        sample(q)
        if q != 2:
            sample(q,True)
