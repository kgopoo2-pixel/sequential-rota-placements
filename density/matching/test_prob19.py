"""Exact finite checks of shifts, adaptive charges, absorption and constants."""
from fractions import Fraction as F
from itertools import product, permutations
from math import comb
from collections import Counter
import json


def means(w,k,seed,out):
    # Force 0 in part 0. Count in the full product, no matroid assumption.
    words=list(product(range(w),repeat=k))
    bad={v for j,v in enumerate(words)
         if ((j*j+seed*j*7+3*seed+5*(j//4))%31 < 5+seed%8 or
             (v[0]==0 and (sum(v)+seed)%3==0))}
    A=[v for v in bad if v[0]]
    n=len(words)
    p=F(len(bad),n)
    z=F(w*len(A),n)
    factor=F(w,w-1)**(k-1)
    charge=suml=suml2=0
    changed=Counter()
    failures=0
    for y in words:
        # Erase at most two letters adaptively, testing the charge only.
        D=[]
        if y not in bad:
            D=sorted(range(1,k),key=lambda i:-sum(x[i]==y[i] for x in A))[:2]
        t=(0,)+tuple((y[i]+int(i in D))%w for i in range(1,k))
        old=sum(all(x[i]!=y[i] for i in range(1,k)) for x in A)
        new=sum(all(a!=b for a,b in zip(x,t)) for x in bad)
        hits=sum(x[i]==y[i] for x in A for i in D)
        for i in D:
            changed[i,y[i]]+=1
        assert new<=old+hits
        failures+=new>old
        charge+=hits
        L=F(w*old,n)*factor
        suml+=L
        suml2+=L**2
    assert suml/n==z
    assert suml2/n-z*z<=F(w,w-1)**2*p
    W={x:sum((F(w*changed[i,x[i]],n) for i in range(1,k)),F()) for x in words}
    d=sum(W.values())/n
    assert d<=2 and sum(t*t for t in W.values())/n-d*d<=d
    actual=F(w*charge,n*n)
    assert actual==sum((W[x] for x in A),F())/n
    assert max(0,actual-2*p)**2<=2*p
    out.update(trial_profiles=1,trial_words=n,no_charge_failures=failures,
               false_independence_failures=int(actual>d*len(A)/n))


def drift(w,d,seed,out):
    # Uniform marginals, typically highly dependent across parts.
    words=list(product(range(w),repeat=d))
    bad=[x for j,x in enumerate(words) if (j*j*11+3*j+seed)%23<7+seed%3]
    p=F(len(bad),w**d)
    theta=F(w-1,w)**d
    vals=[]
    for v in range(w):
        edge=tuple((v+(i+1)*seed+i*i)%w for i in range(d))
        sub=F(sum(all(a!=b for a,b in zip(x,edge)) for x in bad),(w-1)**d)
        assert abs(sub-p)<=1-theta<=F(d,w)
        vals.append(sub)
    bias=abs(sum(vals)/w-p)
    assert bias<=F(comb(d,2),w*w)/theta
    out.update(drift_profiles=1,nonzero_drift=int(bias>0))


def absorb(k,out):
    # x has label k in every row. Other labels are placed bijectively.
    for a in permutations(range(k)):
        y=tuple(a[j] for j in range(k))
        S=[{j:a[i] for j in range(k) if j!=i} for i in range(k)]
        old=[tuple(S[i].get(j,y[i]) for j in range(k)) for i in range(k)]
        new=[tuple(S[i].get(j,k) for j in range(k)) for i in range(k)]+[y]
        assert all(sorted(row)==list(range(k)) for row in zip(*old))
        assert all(sorted(row)==list(range(k+1)) for row in zip(*new))
        out.update(absorber_layouts=1)


def bounds():
    u=F(1,10)
    assert 8*u**3+F(3,4)<8*u**3+F(15,16)<1
    assert F(4,5)<F(24,25)**5 and 200<3**5
    assert F(1,1000)/F(98,100)<F(11,10000)
    p=F(11,10000)
    assert (F(101,100))**2*p<F(34,1000)**2
    assert 2*p<F(47,1000)**2
    assert F(34,1000)+3*(2*p+F(47,1000))<F(182,1000)
    assert 1-p-F(182,230)>F(1,5) and F(1,3)-F(23,100)>F(1,10)
    assert 8*F(2,100)<F(55,100)**3 and F(55,100)**50<F(1,5)
    assert (1-F(103,100*1000))**1000>F(1,3)


if __name__=='__main__':
    if not __debug__: raise RuntimeError('Assertions required')
    ans=Counter()
    for s in range(9):
        for w,k in ((2,4),(3,4),(4,3),(5,3)):
            means(w,k,s,ans)
        for w in range(3,8):
            for d in range(1,5):
                drift(w,d,s,ans)
    for k in range(3,8):
        absorb(k,ans)
    bounds()
    assert ans['false_independence_failures'] and ans['nonzero_drift'] and ans['no_charge_failures']
    print(json.dumps(dict(ans,constants=True),sort_keys=True))

