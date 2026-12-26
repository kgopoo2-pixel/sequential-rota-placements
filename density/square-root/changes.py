"""Exact cross-tabulation of trigger probabilities on the X side and the Y side.
The abstract rules here test inequalities for functions, independently of matroid recovery.
"""
from itertools import product
from fractions import Fraction as Q
from collections import Counter
import json
if not __debug__:raise RuntimeError('Enable assertions')
counts=Counter()
examples={}
def trial(g,extra,fixed=False):
    m=3
    n=g+extra+1
    beta=Q(m-1,m)
    I=range(g)
    alph=range(m)
    X=list(product(alph,repeat=n))
    Y=list(product(alph,repeat=g))
    N,M=len(X),len(Y)
    for level in (0,1,3):
        def failure(y):return y[0]==y[1] and y[0]<level
        nf=sum(failure(y) for y in Y)
        for mask in range(1<<g):
            for typ in range(3):
                tab={}
                triggers=Counter()
                for y in Y:
                    if failure(y):
                        z=(1,2)+(1,)*(g-2)
                        changed=set()                     # Entire event handled separately
                    else:
                        def choose(i):
                            if typ==0:return y[i]==0
                            if typ==1:return (y[i]+y[(i+1)%g])%3==0
                            return y[i]==min(y) and sum(y)%2==1
                        changed={i for i in I if mask>>i&1 and choose(i)}
                        z=tuple((v+int(i in changed))%3 for i,v in enumerate(y))
                        if failure(z):
                            z=(z[0],(z[1]+1)%3)+z[2:]
                            changed.add(1)
                        assert all(z[i]==y[i] for i in I if i not in changed)
                    z=z+((1 if fixed else sum(z)%3),)*extra+(0,)
                    assert not failure(z)
                    tab[y]=(z,changed)
                    for i in changed:triggers[i,y[i]]+=1
                avgD=Q(sum(triggers.values()),M)
                qi={(i,t):Q(triggers[i,t]*m,M) for i,t in product(I,alph)}
                assert all(0<=v<=1 for v in qi.values())
                score=[sum(qi[i,x[i]] for i in I) for x in X]
                var=sum((w-avgD)**2 for w in score)/N
                assert sum(score)/N==avgD
                assert var==sum(sum(qi[i,u]**2 for u in alph)/m-(sum(qi[i,u] for u in alph)/m)**2 for i in I)<=avgD
                # Count exactly using independent original-labelled words. Histogram of uncovered
                # coordinates constructs the joint events without a conditional independence shortcut.
                events=[]
                for x in X:
                    hits=fresh=changed_hit=0
                    for y,(col,erased) in tab.items():
                        escape=all(a!=b for a,b in zip(x,col))
                        orig=all(x[i]!=y[i] for i in I)
                        billed=sum(x[i]==y[i] for i in erased)
                        if escape:
                            assert x[-1]!=0 and (orig or failure(y) or billed)
                        hits+=escape
                        fresh+=orig
                        changed_hit+=billed
                    events.append((hits,fresh,changed_hit))
                assert all(Q(row[1],M)==beta**g for row in events)
                assert sum(row[0] for row in events)==M*(m-1)**n
                counts['maps']+=1
                counts['cartesian_pairs']+=M*N
                for test in range(10):
                    def special(x):
                        if test<g:return x[test]==0
                        if test==g:return sum(x[:g])%m==0
                        if test==g+1:return all(u!=2 for u in x)
                        if test==g+2:return x[0]==x[-2]
                        if test==g+3:return x[-2]==0
                        if test==g+4:return sum(x)==2
                        if test==9:return False
                        return x[1]==2
                    bad=[j for j,x in enumerate(X) if failure(x) or (x[-1]!=0 and special(x))]
                    A=[j for j in bad if X[j][-1]!=0]
                    assert all(not (failure(col) or (col[-1]!=0 and special(col))) for col,e in tab.values())
                    p=Q(len(bad),N)
                    prob=Q(len(A),N)
                    z=m*prob
                    assert Q(nf,M)<=p and z==m*p-Q((len(bad)-len(A))*m,N)
                    b={(i,t):Q(m*sum(X[j][i]==t for j in A),N) for i,t in product(range(n),alph)}
                    proj=sum((v-prob)**2 for v in b.values())
                    assert proj<=m*prob*(1-prob)<=z
                    cost=sum(score[j] for j in A)/Q(N)
                    assert cost==Q(m*sum(events[j][2] for j in A),M*N)
                    assert cost==sum(b[i,y[i]] for y,(_,D) in tab.items() for i in D)/Q(M)
                    u=prob*avgD
                    assert (cost-u)**2<=prob*(1-prob)*var<=u
                    before=z*beta**(1-(n-g))
                    after=Q(sum(events[j][0] for j in bad),M*(m-1)**(n-1))
                    actual=[Q(sum(all(X[j][i]!=col[i] for i in range(n)) for j in A),(m-1)**(n-1)) for col,_ in tab.values()]
                    assert min(actual)<=after==sum(actual)/M<=before+beta**(1-n)*(z*Q(nf,M)+cost)
                    assert max(0,(after-before)*beta**(n-1)-z*p-u)**2<=u
                    counts['cases']+=1
                    counts['fallback_present']+=int(nf>0)
                    counts['zero_A']+=int(not A)
                    counts['adaptive_bias']+=int(cost>u)
                    counts['not_pointwise']+=int(max(actual)>after)
                    counts['wrong_skip']+=int(extra>0 and after>z+beta**(1-n)*(z*Q(nf,M)+cost))
                    false_bound=before+beta**(1-n)*(z*p+u)
                    if after>false_bound:
                        counts['wrong_factorization']+=1
                        examples.setdefault('biased',dict(g=g,n=n,mask=mask,typ=typ,level=level,test=test,
                            true_mean=str(after),false_bound=str(false_bound),true_cost=str(cost),naive_cost=str(u)))
                    if nf and after>before+beta**(1-n)*cost:
                        counts['wrong_no_fallback']+=1
                        examples.setdefault('fallback',dict(g=g,n=n,mask=mask,typ=typ,level=level,test=test,
                            true_mean=str(after),false_bound=str(before+beta**(1-n)*cost)))
trial(2,0)
trial(3,1)
trial(3,1,True)   # constant ignored letter tests the cost of skipping this row
for name in ['wrong_factorization','wrong_no_fallback','wrong_skip','zero_A','adaptive_bias','fallback_present','not_pointwise']:
    assert counts[name]>0,name
print(json.dumps(dict(counts=counts,examples=examples),sort_keys=True))
