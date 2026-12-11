#!/usr/bin/env python3
"""Independent finite checks of the FC2(2,n) lower witness, n=3..6.
N means nonnegative integers; count distinct images strictly below q_n(m).
This script checks the finite certificates, not the general mathematical proof.
"""
from itertools import combinations
from math import isqrt

def primes_up_to(B):
    return [a for a in range(2,B+1) if all(a%d for d in range(2,isqrt(a)+1))]

def prime_factors(m):
    ps=[];d=2
    while d*d<=m:
        if m%d==0:
            ps.append(d)
            while m%d==0:m//=d
        d+=1
    if m>1:ps.append(m)
    return ps

def divisors(m):
    return [d for d in range(1,m+1) if m%d==0]

def check(n):
    ps=primes_up_to(2000)
    high=[p for p in ps if p>n]
    q=high[0]
    M=high[q-3]*high[q-2]
    B=M-1
    def color(p):
        if p<=n:return 1
        j=high.index(p)+1
        return j+1 if j<=q-3 else q-1
    f={1:0}
    for p in ps:
        if p<=B:f[p]=color(p)
    pairs=[]
    for a,b in combinations([p for p in ps if p<=B],2):
        if a*b>B:continue
        if b<=n:continue
        assert f[a]!=f[b]
        f[a*b]=min(set(range(1,q))-{f[a],f[b]})
        assert len({f[1],f[a],f[b],f[a*b]})==4
        pairs.append((a,b))
    for a in range(1,B+1):f.setdefault(a,0)
    checked=[]
    for m in range(1,B+1):
        factors=prime_factors(m)
        if len(factors)!=2 or max(factors)<=n:continue
        threshold=min(p for p in factors if p>n)
        images={f[d] for d in divisors(m) if f[d]<threshold}
        assert len(images)>=4,(n,m,factors,images)
        checked.append(m)
    upper=[2]+high[:q-1]
    assert len(upper)==q
    products=[a*b for a,b in combinations(upper,2)]
    assert max(products)==M
    assert all((a>n or b>n) for a,b in combinations(upper,2))
    assert len([0]+upper)==q+1
    print(f'n={n}, q={q}, M={M}, lower_two_prime_integers={len(checked)}, squarefree_pairs={len(pairs)}, upper_products={products}')

if __name__=='__main__':
    for n in (3,4,5,6):check(n)
    print('All finite certificate checks passed.')
