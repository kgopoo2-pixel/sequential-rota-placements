# AI-assisted verification code for Three exchanges for rainbow bases.
"""Two labelled test inputs over GF(32)[w]/(w^2+w+1).
Exactly check independence and the original columns. No third-party packages.
"""
from itertools import combinations,product,permutations
from functools import lru_cache
from exchanges import mul, power, canonical

@lru_cache(maxsize=20000)
def times(a,b):
    x,y=a&31,a>>5
    s,t=b&31,b>>5
    return mul(x,s)^mul(y,t)^((mul(y,s)^mul(x,t)^mul(y,t))<<5)

@lru_cache(maxsize=None)
def inv(a):
    assert a
    z=a
    for _ in range(8):z=times(times(z,z),a)
    z=times(z,z)
    assert times(z,a)==1
    return z

def data(e):
    out={}
    for i in range(6):
        for j in range(6):
            t=4*i+(j if j<4 else 0)
            out[i,j]=tuple(power(t,k) for k in range(4))+((32 if e==i else 0)^(j==4),int(j==5))
    return out

def oracle(table):
    def rank(labels):
        M=[list(table[v]) for v in labels]
        k=0
        for c in range(6):
            j=next((j for j in range(k,len(M)) if M[j][c]),None)
            if j is None:continue
            M[k],M[j]=M[j],M[k]
            x=inv(M[k][c])
            for j in range(k+1,len(M)):
                if M[j][c]:
                    a=times(M[j][c],x)
                    for t in range(c+1,6):
                        M[j][t]^=times(a,M[k][t])
            k+=1
            if k==len(M):break
        return k
    return rank

def demo(e):
    r=oracle(data(e))
    I=range(6)
    assert all(r([(i,j) for j in I])==6 for i in I)
    words=0
    k=5 if e is not None else 4
    for row in combinations(I,k):
        if e is not None and e not in row:continue
        for ids in product(I,repeat=k):
            assert r(zip(row,ids))==k
            words+=1
    cod=tuple(r((i,0) for i in I if i!=a) for a in I)
    assert cod==((5,5,5,5,5,4) if e==5 else (4,)*6)
    print("e",e,"checked",words,"rainbow",k,"first column deletion ranks",cod)
    B=canonical(6)
    print("initial",tuple(map(r,B)))
    # The cyclic shift sends the two extra slots into two distinct rows
    # in every column. A check on this particular example, not a general rule.
    for a in permutations(I):
        C=tuple(tuple((i,(j+a[i])%6) for i in I) for j in I)
        if all(r(c)==6 for c in C):
            print("cyclic offsets",a,"final ranks",tuple(map(r,C)))
            return
    raise AssertionError("no cyclic offset")
if __name__=="__main__":
    if not __debug__:raise SystemExit('Keep assertions enabled')
    assert times(32,32)==33 and all(inv(i) for i in range(1,1024))
    for e in (5,None):demo(e)
    print("PASS")
