"""Balanced dealing, single-block domination, and negative controls on pathwise and joint claims."""
from fractions import Fraction as Q
from itertools import combinations,combinations_with_replacement,product
from collections import Counter
from math import comb,perm,prod
import json
if not __debug__:raise RuntimeError('Enable assertions')
c=Counter()
# All sorted positive integer lists of length at most twelve and entries at most six.
for size in range(13):
    for seq in combinations_with_replacement(range(1,7),size):
        w=seq[::-1]
        for k in range(2,8):
            piles=[w[j::k] for j in range(k)]
            load=list(map(sum,piles))
            peak=max(w,default=0)
            assert max(map(len,piles))-min(map(len,piles))<=1
            assert k*max(load)<=k*peak+sum(w)
            assert max(load)-min(load)<=peak
            for i,row in enumerate(piles):
                for j in range(1,len(row)):
                    assert k*row[j]<=sum(w[i+(j-1)*k:i+j*k])
            c['ordered_deals']+=1
reverse=(6,1,6,1,6,1,6,1)
assert 2*sum(reverse[::2])>sum(reverse)+2*max(reverse)
# Compute the marginal distribution by placement of labelled marks in actual slots.
# The subsets of marked labels are keys. An injection is sampled uniformly across blocks.
for m,k,M in [(24,12,2),(35,17,2),(56,28,3),(80,40,4)]:
    for loc in combinations_with_replacement(range(3),M):
        labels=[tuple(t for t in range(M) if loc[t]==i) for i in range(3)]
        for b in sorted(set((m//k,(m+k-1)//k))):
            marginal={():Q(1)}
            for members in labels:
                table={}
                for cnt in range(len(members)+1):
                    for sub in combinations(members,cnt):
                        table[sub]=Q(perm(b,cnt)*perm(m-b,len(members)-cnt),perm(m,len(members)))
                assert sum(table.values())==1
                marginal={u+v:p*q for u,p in marginal.items() for v,q in table.items()}
            assert sum(marginal.values())==1 and Q(M*b,m)<Q(21,100)
            for sub,prob in marginal.items():
                if not sub:
                    inj=Q(perm(k-1,M),perm(k,M))
                elif len(sub)==1:
                    inj=Q(perm(k-1,M-1),perm(k,M))
                else:inj=0
                assert inj<=2*prob
                c['marginal_cells']+=1
# n=m=40000, k=200 and 22 marks in distinct rows. Under the uniform row
# partition their block numbers are iid. Under injection the collision event is impossible.
k=200
M=22
no_collision=Q(perm(k,M),k**M)
assert no_collision<Q(1,2) and Q(M,k)<Q(21,100)
# Independent exact verification of sampling without replacement on integer weight lists.
# All subset sizes, using polynomial coefficients rather than a product bound on ordered tuples.
for length in range(1,9):
    for w in combinations_with_replacement(range(1,6),length):
        coef=[1]+[0]*length
        for v in w:
            for j in range(length,0,-1):coef[j]+=v*coef[j-1]
        for b in range(1,length+1):
            assert coef[b]*length**b<=comb(length,b)*sum(w)**b
            if b>1 and min(w)<max(w):assert coef[b]*length**b<comb(length,b)*sum(w)**b
            c['symmetric_means']+=1
# Check the entropy identity exactly by exponentiating counts.
# On a uniform product of size N with event size B, the information left
# after summing marginal contributions is log(L/R) / B.
sizes=(2,2,3)
words=list(product(*(range(d) for d in sizes)))
N=len(words)
for mask in range(1,1<<N):
    good=[w for j,w in enumerate(words) if mask>>j&1]
    B=len(good)
    freq=[Counter(w[i] for w in good) for i in range(len(sizes))]
    L=B**((len(sizes)-1)*B)
    R=prod(v**v for hist in freq for v in hist.values())
    assert L>=R
    assert (L==R)==(prod(len(hist) for hist in freq)==B)
    c['entropy_identities']+=1
    c['entropy_strict']+=int(L>R)
print(json.dumps(dict(counts=c,joint_control=dict(k=k,marks=M,ordinary=str(no_collision),injection=1),
    unsorted_control=dict(weights=reverse,first=sum(reverse[::2]),bound=sum(reverse)//2+max(reverse))),sort_keys=True))
