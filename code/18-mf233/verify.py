#!/usr/bin/env python3
"""MF2(3,3): compressed, independent certificate. Standard library only.
The verification uses no search algorithm. Sorted parity masks supply the
indices of three fixed strings; all other layers are given by formulas.
"""
from collections import Counter
from itertools import combinations, combinations_with_replacement
from math import prod
from pathlib import Path
import json
R=3126

def factors(n):
    result=[]; p=2
    while p*p<=n:
        while n%p==0:
            result.append(p); n//=p
        p+=1
    if n>1:result.append(n)
    return tuple(result)

F=[()] + [factors(n) for n in range(1,R+1)]
P=[n for n in range(2,R+1) if F[n]==(n,)]
assert P[15]*P[16]==3127
strings=json.loads(Path(__file__).with_name('colors.json').read_text())
assert set(strings)=={'3','4','5'}
limits={3:41,4:29,5:19}
# Enumerate the small quotient directly, without generating original edges.
# Cap q,r in a triple cannot collide, because cap * next_prime > R/2^(d-2).
quot={}; tables={}
for d,cap in limits.items():
    j=P.index(cap); ps=P[:j+1]; ix={p:i for i,p in enumerate(ps)}
    assert cap*P[j+1]*2**(d-2)>R
    Q=set(); smooth_count=0
    for htuple in combinations_with_replacement(ps,d-2):
        h=prod(htuple)
        if h*3*5>R:continue
        z=0
        for p in htuple:z^=1<<ix[p]
        for p,q,r in combinations(ps,3):
            if h*q*r>R:continue
            smooth_count+=1
            a,b,c=(1<<ix[x] for x in (p,q,r))
            Q.add(tuple(sorted((z^a^b,z^a^c,z^b^c))))
    V=sorted({v for e in Q for v in e}); s=strings[str(d)]
    assert len(V)==len(s) and set(s)<=set('012')
    C=dict(zip(V,map(int,s))); assert all(len(set(e))==3 for e in Q)
    assert all(len({C[v] for v in e})>=2 for e in Q)
    quot[d]=Q;tables[d]=C
    print(f'Omega={d}: cap={cap}, smooth triples={smooth_count}, parity vertices={len(V)}, quotient triples={len(Q)} PASS')
assert [(len(tables[d]),len(quot[d])) for d in (3,4,5)]==[(177,1179),(98,686),(50,262)]
# GF(16) auxiliary check (the proof of sum-freeness is algebraic).
powers=[1]
for _ in range(14):
    u=powers[-1]<<1;powers.append(u^19 if u>=16 else u)
assert sorted(powers)==list(range(1,16))
GF={v:i%3 for i,v in enumerate(powers)}
assert all(len({GF[a^b],GF[a^c],GF[b^c]})>1 for a,b,c in combinations(range(16),3))
idx={p:i for i,p in enumerate(P)}
def signature(fs,cap):
    z=0
    for p in fs:z^=1<<min(idx[p],idx[cap])
    return z

def color(n):
    fs=F[n];d=len(fs)
    if d<2:return 0
    if d==2:
        u,v=(min(idx[p],15) for p in fs)
        return GF[u^v] if u!=v else 0
    if d<=5:return tables[d].get(signature(fs,limits[d]),0)
    return sum(0 if p<=3 else 1 if p<=7 else 2 for p in fs)%3

C=[color(n) for n in range(1,R+1)]
# Independently enumerate by largest selected divisor n, using divisors q*r|n.
# This is different from the direct smooth common-factor enumeration above.
H=Counter(); images={d:set() for d in limits}; E=set()
for n in range(1,R+1):
    for q,r in combinations(sorted(set(F[n])),2):
        h=n//(q*r)
        for p in P:
            if p>=q:break
            e=(h*p*q,h*p*r,n)
            assert e[0]<e[1]<e[2]<=R
            assert e not in E; E.add(e)
            assert len({C[v-1] for v in e})>=2
            d=len(F[n]); assert all(len(F[v])==d for v in e)
            H[d]+=1
            if d in limits:images[d].add(tuple(sorted(signature(F[v],limits[d]) for v in e)))
assert images==quot
assert H=={2:2338,3:2531,4:1434,5:566,6:190,7:61,8:11,9:3}
print('Independent largest-divisor enumeration:',len(E),'triples PASS')
print('All three projected domains exactly equal the directly generated domains.')
print('Counts by Omega:',dict(sorted(H.items())))
print('Colors:',dict(sorted(Counter(C).items())))
print('Stored color digits:',sum(map(len,strings.values())))
print('Stored quotient triples checked:',sum(map(len,quot.values())))
print('ALL CHECKS PASSED: MF2(3,3)>=3127; upper bound is elementary Ramsey.')
assert len(C) == R
