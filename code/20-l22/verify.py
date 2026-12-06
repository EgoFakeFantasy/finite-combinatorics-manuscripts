#!/usr/bin/env python3
"""Exhaustive evaluation-space computation, independent of geometric proof.
Finite fields GF(2), GF(3), GF(4). No external dependencies.
"""
from functools import lru_cache
from itertools import product
from collections import Counter

def mul4(a,b):
    r=0
    for i in range(2):
        if (b>>i)&1: r ^= a<<i
    if r&4: r ^= 7 # alpha^2 = alpha + 1
    return r

def powq(a,n,q):
    r=1
    for _ in range(n): r=mul4(r,a) if q==4 else r*a%q
    return r

def rank_table(q,d):
    pts=list(product(range(q),repeat=2)); N=q*q
    mons=[(i,j) for i in range(q) for j in range(q) if i+j<=d]
    rows=[]
    for x,y in pts:
        a=[mul4(powq(x,i,q),powq(y,j,q)) if q==4 else powq(x,i,q)*powq(y,j,q)%q for i,j in mons]
        if q==4:
            rows.append((sum(v<<(2*k) for k,v in enumerate(a)),sum(mul4(2,v)<<(2*k) for k,v in enumerate(a))))
        elif q==2: rows.append((sum(v<<k for k,v in enumerate(a)),))
        else: rows.append(tuple(a))
    bases=[()]*(1<<N); ranks=[0]*(1<<N)
    if q in (2,4):
        # Restriction of scalars for GF(4): span includes alpha times each row.
        def ins(B,v):
            for w in B: v=min(v,v^w)
            if v:
                B=tuple(sorted((*B,v),reverse=True))
            return B
        for mask in range(1,1<<N):
            bit=mask&-mask; B=bases[mask^bit]
            for v in rows[bit.bit_length()-1]: B=ins(B,v)
            bases[mask]=B; ranks[mask]=len(B)
            if q==4: assert len(B)%2==0
    else:
        def ins(B,row):
            a=list(row)
            for p,w in B:
                c=a[p]
                if c: a=[(x-c*y)%q for x,y in zip(a,w)]
            p=next((j for j,x in enumerate(a) if x),None)
            if p is not None:
                inv=pow(a[p],-1,q); a=tuple(x*inv%q for x in a)
                B=tuple(sorted((*B,(p,a))))
            return B
        for mask in range(1,1<<N):
            bit=mask&-mask; B=ins(bases[mask^bit],rows[bit.bit_length()-1]); bases[mask]=B; ranks[mask]=len(B)
    return ranks

def solve(q):
    N=q*q; full=(1<<N)-1; deg=[-1]*(full+1)
    for d in range(2*(q-1)+1):
        ranks=rank_table(q,d)
        for S in range(full+1):
            if deg[S]>=0: continue
            missing=full^S; bits=missing
            while bits:
                b=bits&-bits; bits^=b
                if ranks[S|b]==ranks[S]: break
            else: deg[S]=d
    assert min(deg)>=0
    @lru_cache(None)
    def longest(S):
        target=deg[S]+1; best=1
        T=(S-1)&S if S else -1
        while T>=0:
            if deg[T]==target: best=max(best,1+longest(T))
            if T==0: break
            T=(T-1)&S
        return best
    ans=max(longest(S) for S in range(full+1) if deg[S]==2)
    print(f'GF({q}): {full+1} subsets; degree histogram {dict(sorted(Counter(deg).items()))}; max chain {ans}; PASS',flush=True)
    return ans

if __name__=='__main__':
    assert [solve(q) for q in (2,3,4)]==[1,2,2]
    print('All finite-field checks passed. General upper and lower bounds are proved geometrically.')
