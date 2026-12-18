"""Independent reference encoding for rank six. Arithmetic is set membership.
Numbering is read as a bijection, never as asserted clauses. No search engine import.
"""
from pathlib import Path
from itertools import combinations,product,permutations
import sys,json,hashlib
base=Path(__file__).resolve().parent
I=tuple(range(6))
E=frozenset(range(18))
Rows=tuple(frozenset(range(3*i,3*i+3))for i in I)
X,Y,Z=(tuple(range(i,18,3)) for i in range(3))
pure=set((X,Y,Z))
all6=list(product(*Rows))
five={frozenset(t) for omit in I for t in product(*(Rows[j] for j in I if j!=omit))}
def unpack(x):
    assert 0<x<2**18
    return frozenset(j for j in E if x&(1<<j))
P={};B={};W={};U={};V={}
def vocab(data):
    seen=set()
    for line in data.splitlines():
        key,*ids=line.split()
        *v,idx=map(int,ids)
        assert idx not in seen;seen.add(idx)
        if key==b'P':P[unpack(v[0])]=idx
        elif key==b'B':B[unpack(v[0])]=idx
        elif key in (b'W',b'U'):
            x,y=map(unpack,v);t,=y
            (W if key==b'W' else U)[x,t]=idx
        else:
            assert key==b'V'
            a,b,c=map(unpack,v)
            assert len(a|b|c)==18 and all(t in B for t in (a,b,c))
            V[a,frozenset((b,c))]=idx
    assert set(P)==five and set(B)==set(map(frozenset,all6))
    assert set(U)=={(t,x) for t in B for x in E-t}
    assert set(W)=={(p,x)for p in P for x in E-p if p|{x} not in B}
    assert seen==set(range(1,25736))
    assert len(seen)==sum(map(len,(P,B,W,U,V)))
    assert len(V)==220 and min(V.values())==25516
    # Reconstruct the exact set of pointed partitions used in the paper.
    expected=set()
    for perm in product(*(permutations(row) for row in Rows[1:])):
        parts=tuple(map(frozenset,zip((0,1,2),*perm)))
        for j,m in enumerate(parts):
            cd=frozenset(parts)-{m}
            if m==frozenset(X) or any(c in map(frozenset,pure) for c in cd):
                expected.add((m,cd))
    assert set(V)==expected
def w(p,x):
    assert x not in p
    return W[p,x] if (p,x)in W else B[p|{x}]
class Writer:
    def __init__(self):self.buf=bytearray();self.n=0
    def add(self,*clause):
        c=set(clause)
        assert c and 0 not in c
        if any(-a in c for a in c):return
        self.buf.extend((' '.join(map(str,sorted(c)))+' 0\n').encode())
        self.n+=1
def general():
    out=Writer();emit=out.add
    for p in sorted(P,key=sorted):
        for a in sorted(E-p):
            emit(-w(p,a),P[p])
        for basis in [Y,Z]:
            emit(-P[p],*(w(p,x)for x in basis if x not in p))
    # Two fives with the same five row names, differing in one occurrence.
    for miss in I:
        for choice in I:
            if choice==miss:continue
            for h in product(*(Rows[j]for j in I if j not in (miss,choice))):
                for a,b in combinations(sorted(Rows[choice]),2):
                    p=frozenset(h+(a,));q=frozenset(h+(b,))
                    s,t=w(p,b),w(q,a)
                    emit(-s,t);emit(-t,s)
                    for x in sorted(E-p-q):
                        emit(-P[p],s,-w(q,x),w(p,x))
                        emit(-P[q],s,-w(p,x),w(q,x))
    # Every rainbow six and its deletions.
    for seq in all6:
        c=frozenset(seq);sub=[c-{x} for x in seq]
        for i,j in combinations(I,2):
            for l in I:
                if l not in (i,j):emit(P[sub[i]],P[sub[j]],-P[sub[l]])
        for x in sorted(E-c):
            for p in sub:
                emit(B[c],-P[p],-U[c,x],w(p,x))
                emit(B[c],-w(p,x),U[c,x])
        if not c.intersection(Z) or seq==Z:
            for i in I:
                for q in (1,2):
                    for a in combinations(sorted(Rows[i]-c),q):
                        for h in combinations([j for j in I if j!=i],q-1):
                            emit(-B[c],*(w(sub[j],x)for j in I if j!=i and j not in h for x in a))
    # All 6^5 partitions, justified by sorting destinations within this triple only.
    arrays=0
    for perm in product(*(permutations(row)for row in Rows[1:])):
        cols=tuple(map(frozenset,zip((0,1,2),*perm)))
        emit(*(-B[c]for c in cols));arrays+=1
    assert arrays==7776
    emit(-B[frozenset(X)]);emit(B[frozenset(Y)]);emit(B[frozenset(Z)])
    return out
def extra(k,e,kind):
    out=Writer();emit=out.add
    for i in I:
        p=P[frozenset(X)-{X[i]}]
        emit(-p if i==e else p)
        flag=w(frozenset(X[1:]),Y[i])
        emit(flag if i<k else -flag)
    # V keyed by a bad candidate and the other two destinations. All are genuine partitions.
    if k<6:
        for (m,cd),a in V.items():
            c,d=sorted(cd,key=sorted)
            emit(B[m],-B[c],-B[d],a)
            for y in sorted(m)[:2]:
                p=m-{y}
                for g in (c,d):
                    for part in combinations(sorted(g),k+1):
                        emit(-a,-P[p],*(-w(p,z)for z in part))
    def arc(i,j):return -w(frozenset(Y)-{Y[j]},X[i])
    if kind==2:
        # Normalize only the no-double-target case.
        emit(-arc(1,0),-arc(2,0))
        for i,j,l in permutations(range(3)):
            emit(-arc(i,j),arc(1,0))
            emit(-arc(i,j),-arc(l,j),arc(2,0))
    if kind==3:
        emit(arc(1,0));emit(arc(2,0));emit(w(frozenset(X[1:]),Z[4]))
    else:
        D=frozenset([X[0],Y[0],Z[0],X[3],X[4],X[5]])
        for p in sorted(P,key=sorted):
            emit(-P[p],*(w(p,x)for x in sorted(D-p)))
        if kind==1 or kind==2:
            for seq in all6:
                r=frozenset(seq)
                if len(r.intersection(Z)) not in (0,5,6):continue
                left=sorted(r-D);right=sorted(D-r)
                d=len(left)
                for l in range(1,d+1):
                    for S in combinations(left,l):
                        for Q in combinations(right,d+1-l):
                            emit(-B[r],*(w(r-{i},j)for i in S for j in Q))
    return out
def cases():
    cases=json.loads((base/'inputs/cases.json').read_bytes())
    assert len(cases)==len(set(row[0] for row in cases))==12
    assert sorted((k,e)for _,k,e,_ in cases)==sorted(
        [(k,e)for k in range(3,7)for e in (-1,k-1)]+[(k,5)for k in range(3,6)]+[(4,3)])
    assert sorted(t for _,k,e,t in cases if (k,e)==(4,3))==[2,3]
    assert all(t in (0,1)for _,k,e,t in cases if (k,e)!=(4,3))
    return cases
def coverage():
    # Check canonicalization in both directions and the basis extension precondition.
    n=arcs=0
    for k in range(3,7):
        for S in combinations(I,k):
            for e in (-1,*I):
                to=k-1 if e in S else (5 if e>=0 else -1)
                move=next(p for p in permutations(I) if set(p[:k])==set(S) and (e<0 or p[to]==e))
                assert tuple(move.index(x) for x in move)==I
                assert e not in move[:2] and 0 in range(k)
                n+=1
    edges=list(permutations(range(3),2))
    for mask in range(64):
        A={t for j,t in enumerate(edges) if mask>>j&1}
        double=any(sum(b==j for a,b in A)==2 for j in range(3))
        sets=[]
        for p in permutations(range(3)):
            U0={(p.index(a),p.index(b))for a,b in A}
            assert {(p[i],p[j])for i,j in U0}==A
            sets.append(U0)
        if double:assert any({(1,0),(2,0)}<=s for s in sets)
        else:assert any((not s or (1,0)in s) and not {(1,0),(2,0)}<=s for s in sets)
        arcs+=1
    print('covered',n,'labelled profiles and',arcs,'directed graphs')
def main(folder):
    assert __debug__
    coverage()
    vocab((folder/'3a.map').read_bytes())
    G=general()
    print('reference axioms',G.n,flush=True)
    for name,k,e,kind in cases():
        T=extra(k,e,kind)
        v=25515 if k==6 else 25735
        head=('%d %d\n'%(v,G.n+T.n)).encode('ascii')
        p=folder/(name+'.cnf')
        with p.open('xb')as f:
            f.write(head);f.write(G.buf);f.write(T.buf)
        print(name,v,G.n+T.n,hashlib.sha256(p.read_bytes()).hexdigest(),flush=True)
if __name__=='__main__':main(Path(sys.argv[1]))
