"""Whole-block enumeration with different unmarked widths, using conditional energies on a subset lattice."""
from itertools import product,combinations
from collections import Counter
from fractions import Fraction as Q
from math import prod
import json
if not __debug__:raise RuntimeError('Enable assertions')
c=Counter()
m=7
I=range(3)
marks=((0,0),(0,1),(1,0),(0,2))  # cyclic allocation in this tie order
R=[tuple(u for u in range(m) if (i,u) not in marks) for i in I]
words=list(product(*R))
N=len(words)
omega=list(product(range(m),repeat=3))
actual={(i,0,i) for i in range(3)}|{(i,1+(i+k)%6,(2*i+k+2)%7) for i in range(3) for k in range(4)}
actual.update([(3,0,4),(4,0,5),(5,1,0),(6,2,1)])
hits={(i,u):Q(sum(w[i]==u for w in actual),m*m) for i in I for u in range(m)}
assert max(hits.values())<Q(1,5) and {e for e in hits if hits[e]>Q(1,10)}==set(marks)
assert all(hits[e]==Q(5,49) for e in marks)
multi={w for w in omega if sum((i,u) in marks for i,u in enumerate(w))>=2}
mixed={w for w in omega if (w[0]*w[2]+w[1]+w[2]**2)%5==0}
def run(b,M,bad):
    chosen=[[z for j,z in M if j==i] for i in I]
    d=[b-len(t) for t in chosen]
    assert all(1<=d[i]<=len(R[i]) for i in I)
    pair=sum(len(chosen[i])*len(chosen[j]) for i,j in combinations(I,2))
    if pair<len(M)*(len(M)-1)//2:c['same_row_pairs_impossible']+=1
    def indicators(w):
        return (int(w in bad),)+tuple(int(w[:i]+(u,)+w[i+1:] in bad) for i,u in M)
    tab={w:indicators(w) for w in words}
    F={w:b*v[0]+sum(v[1:]) for w,v in tab.items()}
    total=sum(F.values())
    sums=[Counter() for i in I]
    for w,z in F.items():
        for i in I:sums[i][w[i]]+=z
    # Möbius inversion of E(E[F | X_S]^2), independent of the subset averages tested below.
    W={}
    for size in range(4):
        for sub in combinations(I,size):
            S=frozenset(sub)
            agg=Counter()
            for w,z in F.items():agg[tuple(w[i] for i in sub)]+=z
            energy=Q(sum(a*a for a in agg.values())*prod(len(R[i]) for i in sub),N*N)
            W[S]=energy-sum(v for t,v in W.items() if t<S)
            assert W[S]>=0
    rho=[Q(len(row)-a,a*(len(row)-1)) for row,a in zip(R,d)]
    pred=[sum(v*prod(rho[i] for i in S) for S,v in W.items() if len(S)==s) for s in range(4)]
    assert sum(W.values())==Q(sum(z*z for z in F.values()),N)
    V=sum(W[frozenset([i])]/d[i] for i in I)
    assert V<=sum(W[S] for S in W if len(S)==1)/min(d)
    e=sum(Q(sum(t[i+1] for t in tab.values()),N) for i in range(len(M)))
    assert Q(sum(sum(t[1:])**2 for t in tab.values()),N)<=len(M)*e
    menus=[tuple(combinations(r,u)) for r,u in zip(R,d)]
    cnt=prod(map(len,menus))
    D=prod(d)
    scale=N*D
    lr=r2=l2=er=el=0
    for B in product(*menus):
        allrow=[tuple(v)+tuple(ex) for v,ex in zip(B,chosen)]
        pre=[tab[w] for w in product(*B)]
        by=Counter(tuple((i,u) for i,u in enumerate(w) if (i,u) in M) for w in product(*allrow) if w in bad)
        # Exact zero and single-mark counts. Each replaced function is constant
        # over the dummy coordinate, hence the row-specific divisor.
        assert by[()]==sum(t[0] for t in pre)
        for j,mark in enumerate(M):
            i,u=mark
            assert by[(mark,)]*d[i]==sum(t[j+1] for t in pre)
        two=sum(v for key,v in by.items() if len(key)>=2)
        assert two<=b*pair and all(len(set(i for i,z in key))==len(key) for key in by)
        fsum=b*by[()]+sum(by[(e,)]*d[e[0]] for e in M)
        pb=sum(by.values()) # b*p_B in units 1/b^2
        assert pb*D<=b*b*fsum+b*pair*D
        c['omitting_multiple_fails']+=pb*D>b*b*fsum
        c['wrong_full_denominator_fails']+=pb*b>fsum+pair*b*b
        z=[sum(sums[i][u]*len(R[i])-total for u in B[i]) for i in I]
        l=sum(z[i]*(D//d[i]) for i in I)
        r=fsum*N-total*D-l
        c['wrong_singleton_scaling']+=l*b!=D*sum(z)
        lr+=l*r
        l2+=l*l
        r2+=r*r
        er+=r
        el+=l
    den=cnt*scale**2
    assert lr==er==el==0 and Q(l2,den)==pred[1]
    assert Q(r2,den)==pred[2]+pred[3]<=sum(W.values())/min(d)**2
    c['block_products']+=cnt
    c['functions']+=1
    return [b,d,cnt,str(pred[1]),str(pred[2]),str(pred[3])]
out={}
for tag,bad in [('threshold',actual),('multi_only',multi),('mixed',mixed)]:
    out[tag]=[run(b,S,bad) for b,S in [(4,marks[::2]),(3,marks[1::2]),(4,marks[:3]),(3,marks[3:])]]
for case in ['omitting_multiple_fails','wrong_singleton_scaling','wrong_full_denominator_fails','same_row_pairs_impossible']:
    assert c[case],case
print(json.dumps(dict(counts=c,unmarked_sizes=list(map(len,R)),examples=out,
                      threshold_family_size=len(actual),marked_scores=['5/49']*4),sort_keys=True))
