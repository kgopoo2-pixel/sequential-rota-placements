# AI-assisted verification code for Three exchanges for rainbow bases.
"""A direct selector for Theorems 1 and 2. Python 3.10+, no packages.
A board is a tuple of columns, each indexed by row, with (row,local) labels.
The rank oracle takes a tuple of original labels, never their set of values.
Use complete for Theorem 1 and improve for Theorem 2.
"""
from itertools import combinations, product
from functools import lru_cache

def canonical(n):
    return tuple(tuple((r,c) for r in range(n)) for c in range(n))

def swap(board,move):
    i,a,b=move
    B=list(board)
    A,B0=list(B[a]),list(B[b])
    A[i],B0[i]=B0[i],A[i]
    B[a],B[b]=tuple(A),tuple(B0)
    return tuple(B)

def rank_score(n,rank):
    @lru_cache(maxsize=30000)
    def single(C):
        k=rank(C)
        f=(k==n-1 and all(rank(C[:i]+C[i+1:])==n-1 for i in range(n)))
        return int(k==n),-int(f),n-k
    return lambda board: tuple(map(sum,zip(*(single(C) for C in board))))

def improve(board,score):
    """First shortest improvement (depth at most three). Require a full circuit."""
    n=len(board)
    moves=[(r,a,b) for r in range(n) for a,b in combinations(range(n),2)]
    initial=score(board)
    if initial[1]>=0:raise ValueError('No full circuit')
    def visit(B,v,depth):
        for m in moves:
            T=swap(B,m)
            w=score(T)
            if w[0]<v[0] or w[2]>v[2]:continue
            if w[:2]>initial[:2]:return (m,)
            if depth>1:
                more=visit(T,w,depth-1)
                if more:return (m,)+more
    for d in (1,2,3):
        word=visit(board,initial,d)
        if word:return word
    raise AssertionError('Check oracle and hypotheses of Theorem 2')

def paired_step(B, rank, bad):
    """In the rainbow setting, pay at most one move per repair until b < 2."""
    n = len(B)
    a = bad[0]
    X = B[a]

    def outside(label, column):
        return rank(column + (label,)) == n

    def both(board, i, j):
        # Different bad hyperplanes have intersection of rank at most n-2.
        U, V = board[i], board[j]
        for r in range(n):
            if outside(U[r], V) and outside(V[r], U):
                return (r, i, j)
        raise ValueError("Check the rainbow independence hypothesis")

    for j in bad[1:]:
        if any(outside(t, X) for t in B[j]):
            return (both(B, a, j),)

    # All bad columns span the same hyperplane. Find two outsiders.
    for j, Y in enumerate(B):
        rows = [r for r in range(n) if outside(Y[r], X)]
        if len(rows) >= 2:
            first = (rows[0], a, j)
            T = swap(B, first)
            if rank(T[j]) == n:
                return (first,)
            return (first, both(T, j, bad[1]))
    raise ValueError("Check the input bases")


def complete(B, rank):
    """Theorem 1. Assume all rainbow (n-1)-sets are independent.

    Return the final placement and the ordered moves, with original labels
    and the score (g, -f, D) after each move. Indices are zero-based.
    """
    n = len(B)
    assert n >= 2 and all(len(c) == n for c in B)
    for r in range(n):
        row = tuple(c[r] for c in B)
        assert sorted(row) == [(r, i) for i in range(n)] and rank(row) == n
    score = rank_score(n, rank)
    initial = score(B)[2]
    trace = []
    while True:
        bad = [j for j, c in enumerate(B) if rank(c) < n]
        b = len(bad)
        if b == 0:
            break
        assert score(B) == (n-b, -b, b)
        word = paired_step(B, rank, bad) if b >= 2 else improve(B, score)
        for i, a, j in word:
            prev = score(B)
            pair = B[a][i], B[j][i]
            B = swap(B, (i, a, j))
            v = score(B)
            assert v[0] >= prev[0] and v[2] <= prev[2]
            trace.append(((i, a, j), pair, v))
        assert b - score(B)[2] >= (len(word) if b >= 2 else 1)
    assert len(trace) <= initial + 2
    return B, trace

@lru_cache(maxsize=None)
def mul(a,b):
    # Arithmetic modulo x^5 + x^2 + 1.
    ans=0
    while b:
        if b&1:ans^=a
        a<<=1
        if a&32:a^=37
        b>>=1
    return ans

@lru_cache(maxsize=None)
def power(t,j):
    y=1
    for _ in range(j):y=mul(y,t)
    return y

def rank32(cols):
    p={}
    for c in cols:
        a=list(c)
        for i in range(len(a)):
            t=a[i]
            if not t:continue
            if i not in p:
                p[i]=[mul(v,power(t,30)) for v in a]
                break
            a=[x^mul(t,y) for x,y in zip(a,p[i])]
    return len(p)

def test():
    assert __debug__ and len({power(2,k) for k in range(31)})==31
    n=6
    B=canonical(n)
    data={(i,j):tuple(power(5*i+j%5,k) for k in range(5))+(int(j==5),)
          for i,j in product(range(n),repeat=2)}
    rank=lambda c:rank32(data[e] for e in c)
    assert rank(((0,0),(0,5),(1,0),(1,5)))==3
    tests=0
    for rows in combinations(range(n),5):
        for indices in product(range(n),repeat=5):
            assert rank(tuple(zip(rows,indices)))==5
            tests+=1
    score=rank_score(n,rank)
    assert score(B)==(0,-6,6)
    R,trace=complete(B,rank)
    print("GF(32) rank 6, rainbow fives",tests,"nonpaving, initial D=6")
    for (i,a,b),pair,v in trace:
        assert pair==(B[a][i],B[b][i])
        B=swap(B,(i,a,b))
        assert v==score(B)
        print("move",(i,a,b),pair,"score",v)
    assert B==R and score(B)==(6,0,0) and len(trace)<=8
    # Make the last column a basis, leaving five equal bad hyperplanes.
    # The first neutral exchange changes its heights into the values of t.
    # The next exchange repairs two columns simultaneously.
    for i in range(6):
        data[i, 5] = data[i, 5][:-1] + (5*i if i else 1,)
    B = canonical(6)
    score = rank_score(6, rank)
    assert score(B) == (1, -5, 5)
    R, trace = complete(B, rank)
    assert [v[2] for _, _, v in trace[:2]] == [5, 3]
    assert score(R) == (6, 0, 0) and len(trace) <= 7
    print("GF(32) coincident hyperplanes, D", [5] + [v[2] for _, _, v in trace])
    # Arbitrary binary bases seeded deterministically. First column a full
    # circuit. Check exactly one improvement round per input.
    state=1
    def rand(n):
        nonlocal state
        state=(1664525*state+1013904223)&0xffffffff
        return (state>>8)%n
    counts=[0]*4
    trans=0
    for n in range(3,9):
        for _ in range(18):
            mat={}
            def rankb(c):
                p={}
                for e in c:
                    a=mat[e]
                    while a:
                        y=a.bit_length()-1
                        if y not in p:
                            p[y]=a
                            break
                        a^=p[y]
                return len(p)
            for i in range(n):
                mat[i,0]=1<<i if i<n-1 else (1<<(n-1))-1
                for j in range(1,n):
                    while True:
                        mat[i,j]=1+rand((1<<n)-1)
                        if rankb([(i,k) for k in range(j+1)])==j+1:break
            B=canonical(n)
            score=rank_score(n,rankb)
            initial=score(B)
            word=improve(B,score)
            counts[len(word)]+=1
            for m in word:
                prev=score(B)
                B=swap(B,m)
                assert score(B)[0]>=prev[0] and score(B)[2]<=prev[2]
            assert score(B)[:2]>initial[:2]
            trans+=int(initial[0]==score(B)[0])
    print("GF(2) unrestricted tests",sum(counts),"lengths 1,2,3",counts[1:],"g unchanged",trans)
    print('PASS')
if __name__=='__main__':
    if not __debug__:raise SystemExit("Keep assertions enabled")
    test()
