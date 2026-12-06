#!/usr/bin/env python3
"""Exact extremizer enumeration with all possible values, plus direct LIS checks.
Standard library only. The pruning bound is proved in the accompanying paper.
The extremizer enumeration never uses the predicted macro pattern as a constraint.
"""
from functools import lru_cache
from itertools import product
from pathlib import Path
import json

ROOT=Path(__file__).resolve().parent
INF=10**12  # only used for the small finite checks below, where all finite capacities < 10**6

def value_at(R,v):
    for i,c in reversed(R):
        if i<=v:return c
    raise AssertionError

def update(t,R,v,k):
    old=value_at(R,v)
    assert old>0 and 0<=v<t
    r=min(old-1,max(k,t)-2)
    # R is encoded by breakpoints of the exact nonincreasing residual function.
    return tuple([(i,c) for i,c in R if i<v]+[(v,r)]+[(i,c) for i,c in R if i>v and c<r])

def stats(R):
    c=R[-1][1];assert c!=INF
    m=R[1][0] if R[0][1]==INF else 0
    S=sum((j-i)*(r-c) for (i,r),(j,_) in zip(R,R[1:]) if r!=INF)
    return m,c,S

@lru_cache(None)
def loss(m,c):
    if not m+c:return 0
    d=2**(m+c-1)
    opts=[]
    if m:opts.append(d*(c+1)+loss(m-1,c))
    if c:opts.append(d*m+loss(m,c-1))
    return min(opts)

def relaxed(t,R,k):
    if t<k or R[-1][1]==INF:return None
    m,c,S=stats(R)
    return (t+S)*2**(m+c)-loss(m,c)

def count_full(a,T,k):
    # stack enumerates all legal children (not merely the largest v per plateau).
    # The pruning bound is valid for arbitrary residual states, no equality or
    # optimal macro assumptions. Search only the known extremal terminal layer.
    count=0;visited=0;rejected=0;sol=[]
    stack=[(a,((0,INF),),())]
    while stack:
        t,R,prefix=stack.pop();visited+=1
        if t==T:
            count+=1;sol.append(prefix);continue
        for v in range(t):
            if value_at(R,v)==0:break
            R2=update(t,R,v,k)
            b=relaxed(t+1,R2,k)
            if b is not None and b<T:
                rejected+=1;continue
            stack.append((t+1,R2,prefix+(v,)))
    return count,visited,rejected,sol

def macro_witness(a,word):
    t=a+1;m=a-1;c=max(a,3)-2;w=[a-1]
    for op in word:
        if op=='A':
            assert m>0 and t>=3
            n=t-1-c;assert n>0
            w.extend([m-1]*n);t+=n;m-=1
        else:
            assert c>0 and t>m
            w.extend(range(t-1,m-1,-1));t=2*t-m;c-=1
    assert m==c==0 and t==a+len(w)
    return tuple(w)

def words(a):
    if a==1:return ['B']
    if a==2:return ['BA']
    return [''.join(p)+'A' for p in product(('AB','BA'),repeat=a-2)]

def check_direct(a,w,k=3):
    # Original condition: LIS starting at i. A suffix-max Fenwick tree
    # computes this exactly from all already processed later indices.
    n=max(w,default=0)+1
    bit=[0]*(n+1);lens=[]
    for i in reversed(range(len(w))):
        v=w[i];assert 0<=v<a+i
        j=n-v;z=j;vmax=0
        while z:
            vmax=max(vmax,bit[z]);z-=z&-z
        L=vmax+1;assert L<max(k,a+i);lens.append(L)
        z=j
        while z<=n:
            bit[z]=max(bit[z],L);z+=z&-z
    return list(reversed(lens))

cert={}
for a in range(1,8):
    T={1:4,2:9}.get(a,(4**a-1)//3)
    expected={macro_witness(a,word):word for word in words(a)}
    assert len(expected)==(1 if a<3 else 2**(a-2))
    for w in expected:
        assert len(w)==T-a
        check_direct(a,w)
    print(f'a={a}: {len(expected)} distinct predicted witnesses; all {sum(map(len,expected))} direct suffix-LIS checks PASS',flush=True)
    if a<=5:
        n,vis,rej,sol=count_full(a,T,3)
        assert n==len(set(sol))==len(expected) and set(sol)==set(expected)
        print(f'  full legal-value enumeration at target {T}: {n} solutions, {vis} surviving prefixes, {rej} pruned transitions PASS',flush=True)
        if a==5:
            cert={'a':a,'b':T-1,'count':n,'witnesses':[{'schedule':expected[w],'values':list(w),'suffix_LIS':check_direct(a,w)} for w in sorted(sol)]}
assert json.loads((ROOT/'all_extremizers_a5.json').read_text(encoding='utf-8')) == cert

# Independent check of the very small shifted source-version boundary cases:
# We expand every initial prefix up to t>=k, then compute exact max of the
# relaxed bound; for the stated values verify a real bad witness exists and
# no longer prefix (using the same full legal-value search with proved bound).
def cap_early(a,k):
    stack=[(a,((0,INF),))];v=[]
    while stack:
        t,R=stack.pop();b=relaxed(t,R,k)
        if b is not None:v.append(b);continue
        for x in range(t):
            if value_at(R,x)==0:break
            stack.append((t+1,update(t,R,x,k)))
    return max(v)

for a,k,T in [(2,2,5),(1,4,8),(2,4,17),(3,4,37)]:
    assert cap_early(a,k)==T
    n,vis,rej,sol=count_full(a,T,k)
    assert n>0
    for w in sol:check_direct(a,w,k)
    print(f'shifted variant K=max(t,{k}), start={a}: exact forced endpoint {T}, {n} witnesses, {vis} surviving prefixes, {rej} pruned transitions PASS')
print('ALL CHECKS PASSED')
