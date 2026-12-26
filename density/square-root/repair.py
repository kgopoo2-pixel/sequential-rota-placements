"""Test the local construction on labelled binary squares using a rank oracle and an independent span oracle."""
from itertools import product,combinations
from functools import lru_cache
from collections import Counter
from fractions import Fraction as Q
from hashlib import sha256
import json
if not __debug__:raise RuntimeError("Enable assertions")
N=10
indices=range(N)
# The column slot j is the occurrence ID within its physical row i.
def value(i,j):
    val=1<<j
    if (i,j)==(0,6):val^=1<<8
    if (i,j)==(6,2):val^=1<<3
    if (i,j)==(2,8):val^=1<<9
    return val

@lru_cache(maxsize=80000)
def rk(U):
    # Binary Gaussian elimination on the values of a set of occurrences.
    basis=[0]*N
    for x in U:
        while x:
            i=x.bit_length()-1
            if not basis[i]:
                basis[i]=x
                break
            x^=basis[i]
    return sum(v!=0 for v in basis)
def indep(a):
    return rk(frozenset(value(i,j) for i,j in a.items()))==len(a)
def span(items):
    # For the independent completion check we form actual XOR closures.
    U={0}
    for x in items: U.update([u^x for u in U])
    return U
def run(mode,i0,e,role):
    C=Counter()
    digest=sha256()
    history=[]
    if mode:history.append(list(indices))
    if mode>=2:
        v=[(i+5)%N for i in indices]
        if mode==3:v[1],v[5]=v[5],v[1]  # spoils current pair (0,1)
        if mode==4:v[9],v[3]=v[3],v[9]  # spoils later pair (8,9)
        history.append(v)
    for h in history:
        assert len(span(value(i,j) for i,j in enumerate(h)))==1<<N
    s=len(history)
    rows=[tuple(j for j in indices if all(y[i]!=j for y in history)) for i in indices]
    m=N-s
    for i in indices:
        assert len(rows[i])==m and len(span(value(i,j) for j in indices))==1<<N
    assert e in rows[i0]
    current=set(range(6))
    J=tuple(sorted(current-{i0}))
    G=tuple(sorted(set(indices)-current-{i0}))
    future=[(6,7),(8,9)] if role!='past' else [(6,7)]
    def intact(pair,d):
        return rk(frozenset(value(i,z) for i in pair for z in rows[i] if z!=d.get(i)))==N
    damage=[p for p in [(0,1),(2,3),(4,5)]+future if not intact(p,{})]
    assert len(damage)<=s
    protected=[p for p in future if p not in damage and i0 not in p]
    if role=='future':assert any(i0 in p for p in future)
    partner={i:p for p in protected for i in p}
    ok={}
    for l,r in protected:
        P=(l,r)
        for i,j in (P,P[::-1]):
            first=[a for a in rows[i] if not intact(P,{i:a})]
            assert len(first)<=s
            unsafe=0
            for a in rows[i]:
                ok[i,a,None]=a not in first
                bad=[b for b in rows[j] if not intact(P,{i:a,j:b})]
                unsafe+=len(bad)
                if a not in first:
                    assert len(bad)<=s+1
                    C['second_exceeds_s']+=int(len(bad)>s)
                for b in rows[j]:ok[i,a,b]=b not in bad
            assert unsafe<=m*(2*s+1)
            C['oriented_pairs']+=1
    # Build all current list unions before any contraction.
    tests=[]
    for length in range(len(J)+1):
        for sub in combinations(J,length):
            d=len(J)-length
            union=frozenset(value(i,v) for i in sub for v in rows[i])
            if d<s:
                assert rk(union)==N
            if rk(union)<N:tests.append((d,union))
    @lru_cache(None)
    def finish(prefix):
        I=frozenset(value(i,t) for i,t in prefix)
        assert len(I)==rk(I)==N-len(J)
        for d,U in tests:assert rk(I|U)>=N-d
        # An independent representative search by incremental subset sums.
        def find(j,S):
            if j==len(J):return ()
            i=J[j]
            for z in rows[i]:
                x=value(i,z)
                if x in S:continue
                tail=find(j+1,S|{v^x for v in S})
                if tail is not None:return ((i,z),)+tail
            return None
        rest=find(0,span(I))
        assert rest is not None
        full=dict(prefix+rest)
        assert len(full)==N and full[i0]==e and all(full[i] in rows[i] for i in indices)
        assert len(span(value(i,full[i]) for i in indices))==2**N
        assert all(intact(p,full) for p in protected)
        return bytes(full[i] for i in indices)
    for Y in product(*(rows[i] for i in G)):
        original=dict(zip(G,Y))
        raw=[p for p in protected if not ok[p[0],original[p[0]],original[p[1]]]]
        C['raw_unsafe']+=bool(raw)
        if not indep(original):
            C['fallback']+=1
            erased=set()
            work={i0:e}
        else:
            work={**original,i0:e}
            circuit_drop=None
            # Recover the fundamental circuit by testing deletion of each member.
            if not indep(work):
                alternatives=[i for i in G if indep({u:v for u,v in work.items() if u!=i})]
                assert alternatives
                circuit_drop=alternatives[0]
                C['circuits']+=1
                C['circuit_at_least_three']+=len(alternatives)>1
            erased={i for p in raw for i in p}
            C['pair_and_circuit_overlap']+=circuit_drop in erased
            C['unsafe_pairs']+=len(raw)
            C['two_unsafe_pairs']+=len(raw)==2
            for p in raw:
                C['individually_safe_joint_failure']+=all(ok[i,original[i],None] for i in p)
            if circuit_drop is not None:
                if circuit_drop in partner and circuit_drop not in erased:C['safe_one_missing']+=1
                erased.add(circuit_drop)
            for i in erased:del work[i]
            C['erased']+=len(erased)
        assert indep(work)
        for i in G:
            if i in work:continue
            allowed=[z for z in rows[i] if indep({**work,i:z})]
            assert len(allowed)>=m-len(work)>=len(J)+1-s>s+1
            if i in partner:
                a,b=partner[i]
                other=work.get(a+b-i)
                allowed=[z for z in allowed if ok[i,z,other]]
            assert allowed
            work[i]=allowed[0]
        out=finish(tuple(sorted(work.items())))
        digest.update(out)
        C['outputs']+=1
    C['partial_sets_checked']=finish.cache_info().currsize
    assert C['outputs']==m**len(G)
    assert Q(C['erased'],C['outputs'])<=1+Q(2*len(protected)*(2*s+1),m)
    return dict(mode=mode,prescribe=[i0,e],role=role,damaged=damage,protected=protected,
                profile=C,ordered_completed_columns_sha256=digest.hexdigest())

cases=[run(m,0,6,'current') for m in (0,1,2,3,4)]
cases+= [run(2,6,2,'future'),run(3,8,7,'past'),run(2,2,8,'current')]
total=sum((c['profile'] for c in cases),Counter())
for k in ('fallback','circuits','circuit_at_least_three','second_exceeds_s','safe_one_missing',
          'unsafe_pairs','two_unsafe_pairs','individually_safe_joint_failure','pair_and_circuit_overlap'):
    assert total[k]>0,k
print(json.dumps(dict(totals=total,cases=cases),sort_keys=True))
