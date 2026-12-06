#!/usr/bin/env python3
"""Independent tests for PHP density of arbitrary sets and extremal trees.
Only Python standard library. No enormous PHP(3,3) tree is expanded.
"""
from functools import lru_cache
from math import factorial, isqrt
from itertools import combinations

# Exact finite greedy decision: return True for dense, False for non-dense.
def greedy_dense(X, n, f):
    N=len(X)
    if not N:return False
    def take(i,r):
        if i==N:return i
        if r==0:return min(N,i+max(f(X[i]),3)-1)
        c=f(X[i])
        for _ in range(c):
            i=take(i,r-1)
            if i==N:break
        return i
    return take(0,n)<N

# Independent definition-level engine. Partitions obtained by choosing the
# entire block containing the smallest remaining element. No interval/block
# contiguity or sorted-potential hypothesis. tree_count treats colors as
# unnamed, includes all independent certificates at lower ranks.
def engine(X,f):
    @lru_cache(None)
    def dense(r,S):
        if not S:return False
        i=(S&-S).bit_length()-1
        if r==0:return S.bit_count()>=max(f(X[i]),3)
        return not possible(r-1,S,f(X[i]))
    @lru_cache(None)
    def possible(r,S,k):
        if not S:return True
        if not k:return False
        if not dense(r,S):return True
        if k==1:return False
        low=S&-S;rest=S^low;sub=rest
        while True:
            B=sub|low
            if not dense(r,B) and possible(r,S^B,k-1):return True
            if not sub:break
            sub=(sub-1)&rest
        return False
    @lru_cache(None)
    def tree_count(r,S):
        assert S
        i=(S&-S).bit_length()-1
        if r==0:return int(S.bit_count()<max(f(X[i]),3))
        return count_parts(r-1,S,f(X[i]))
    @lru_cache(None)
    def count_parts(r,S,k):
        if not S:return 1
        if not k:return 0
        low=S&-S;rest=S^low;sub=rest;ans=0
        while True:
            B=sub|low
            # Only compute nested counts for bad blocks; no lost cases.
            if not dense(r,B):
                ans+=tree_count(r,B)*count_parts(r,S^B,k-1)
            if not sub:break
            sub=(sub-1)&rest
        return ans
    return dense,tree_count

functions=[('id',lambda x:x),('cap2',lambda x:min(x,2)),
           ('cap3',lambda x:min(x,3)),('sqrt',isqrt),
           ('plateau',lambda x:1 if x<4 else 2 if x<8 else 3)]
checks=0
for X in [(1,2,4,5,7,9,12,15,18),(2,3,5,6,8,10,11,13,19)]:
    for name,f in functions:
        dense,count=engine(X,f)
        this=0
        for S in range(1,1<<len(X)):
            Y=tuple(x for i,x in enumerate(X) if S>>i&1)
            for r in range(4):
                assert dense(r,S)==greedy_dense(Y,r,f),(X,name,S,r)
                this+=1
        print('Sparse set',X,'function',name,':',this,'definition-level tests PASS')
        checks+=this
print('Total sparse-set density tests:',checks)

# Independent greedy witness on an infinite increasing sequence, truncated
# ONLY by an explicit small-test guard. The tree consists of ordered tuple
# children, with leaves a tuple of actual integer labels.
def greedy_tree(x,i,r,f,limit=20):
    if i>=limit:raise ValueError('small test guard')
    if r==0:
        j=i+max(f(x(i)),3)-1
        if j>limit:raise ValueError('small test guard')
        return j,tuple(x(k) for k in range(i,j))
    children=[];c=f(x(i))
    for _ in range(c):
        i,T=greedy_tree(x,i,r-1,f,limit)
        children.append(T)
    return i,tuple(children)

id_f=lambda x:x
for label,x,r in [('id interval a=1',lambda i:i+1,4),
                  ('id interval a=2',lambda i:i+2,1),
                  ('id interval a=3',lambda i:i+3,1),
                  ('id sparse a=2',lambda i:2+2*i,1),
                  ('id sparse a=1',lambda i:1+3*i,3)]:
    N,T=greedy_tree(x,0,r,id_f)
    X=tuple(x(i) for i in range(N))
    dense,count=engine(X,id_f);S=(1<<N)-1
    assert not dense(r,S)
    assert count(r,S)==1
    assert greedy_dense(X+(x(N),),r,id_f)
    # Direct proof of density for small successor prefix, not just greedy.
    dense2,_=engine(X+(x(N),),id_f)
    assert dense2(r,(1<<(N+1))-1)
    print('Extremal identity tree:',label,'rank',r,'length',N,'unique; successor dense; PASS')

for k,r in [(1,3),(2,1),(2,2),(3,1),(4,1)]:
    f=lambda x,k=k:k
    b=max(k,3)-1;N=b*k**r
    X=tuple(range(max(1,k),max(1,k)+N));S=(1<<N)-1
    dense,count=engine(X,f)
    I=sum(k**j for j in range(r));expected=factorial(N)//(factorial(b)**(k**r)*factorial(k)**I)
    assert count(r,S)==expected
    assert not dense(r,S)
    assert greedy_dense(X+(X[-1]+1,),r,f)
    print('Constant f=',k,'rank',r,'length',N,'tree count',expected,'PASS')

# Independently compute small interval macros without constructing trees.
def macro(n,t):
    if n==0:return t+max(t,3)-1
    c=t
    for _ in range(c):t=macro(n-1,t)
    return t
assert macro(1,2)==7 and macro(1,3)==17 and macro(2,2)==769
# P_2(3) via arithmetic; symbolic later stages only.
F=lambda t:1+(t-1)*2**t
assert F(3)==17 and F(17)==2097153
Q=F(2097153)
assert Q==1+2**2097174
print('Exact small endpoints P_1(2)=7, P_1(3)=17, P_2(2)=769; Q bit length',Q.bit_length(),'PASS')
print('ALL CHECKS PASSED. General proof in the accompanying paper; no huge tree expanded.')
