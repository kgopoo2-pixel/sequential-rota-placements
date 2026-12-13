# AI-assisted verification code for Sequential Rota placements.
"""An adapted-prefix certificate that fails on a fourth basis with two labels in T."""
from collections import Counter
from itertools import permutations
from check import F4, basis, D, P6, order, unit_h, det, forms_and_h
if not __debug__:raise SystemExit("enable assertions")
I=basis(6)
E=(0,1,3,4,5,2)
F=(1,2,4,5,0,3)
B=(4,3,5,0,2,1)
w=F4(2)
def fourier(j):
    return (0,)+tuple((F4(1),w,w*w)[i*j%3]for i in range(3))+(0,0)
A=(I[0],)+tuple(fourier(j)for j in range(3))+(I[4],I[5])
assert det(*A) and sum(not any(v[:3])for v in A)==2
hits={a for a in P6 if unit_h([E,F,B,a])%2}
assert len(hits)==12
allowed={a for a in P6 if all(len(set(c))==4 for c in zip(E,F,B,a))}
assert len(allowed)==18
assert allowed-hits=={tuple(map(int,t))for t in
                      ('240315','250314','301245','351240','502134','542130')}
g=(0,2,3,1,4,5)
reps=[tuple(map(int,t))for t in ('201345','240135','250134','251340','501234','541230')]
assert hits==set(reps)|{order(g,a)for a in reps}
assert [a for a in hits if set(a[:3])=={0,1,2}]==[reps[0]]
def ell(H,a):
    # All fixed column coordinates precede the fourth row.
    cols=tuple((I[h],I[i],I[j],v)for h,i,j,v in zip(*H,a))
    return forms_and_h(cols)[1]
def red(z):
    return int(z) if isinstance(z,F4) else z%2
vals=Counter(red(ell((E,F,B),order(A,r)))for r in P6)
assert vals=={0:720}
print("Prefix 1:",len(hits),"odd axis orders, one adapted block order")
print("Fourier fourth basis, prefix 1:",dict(vals))
H=(D,(1,2,3,4,5,0),(2,3,4,5,0,1))
for i,r in enumerate(P6):
    ans=red(ell(H,order(A,r)))
    if ans:
        assert r==(1,4,5,0,2,3) and ans==3
        print("Prefix 2:",H,"fourth order",r,"h =",ans)
        break
else:raise AssertionError("no alternative")


# Page 7. The six ordered triples in T. All repeated triples vanish by balance.
counts=[]
for x,y,z in permutations((3,4,5)):
    pair=[]
    for j in [1,4]:
        count=0
        for r in permutations((z,0,1,2)):
            a=[x,*r]
            a.insert(j,y)
            count+=unit_h(H+(tuple(a),))%2
        pair.append(count)
    counts.append(tuple(pair))
assert counts==[(1,0),(1,0),(0,1),(3,0),(0,1),(1,0)]
print("Two pinned labels:",counts)

