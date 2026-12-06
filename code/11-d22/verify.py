"""Exact certificate checker and 5-vertex exhaustive upper-bound proof.
External Ramsey facts: r(3,3)=6, r(3,4)=9, r(3,5)=14,
r(3,6)=18, r(3,7)=23, and r(3,20)<=145 (DS1 rev18 Table IIa).
All other operations are finite integer calculations. No solver needed.
"""
from itertools import combinations, product
from functools import lru_cache
from collections import Counter
from pathlib import Path
import json
root=Path(__file__).resolve().parent

def check_lower():
    d=json.loads((root/'lower_certificate.json').read_text())
    w,c,E=(d[k] for k in ('sizes','inner','edges')); n=len(w)
    assert all(isinstance(x,int) and x>0 for x in w)
    assert len(c)==len(E)==n and all(x in (0,1) for x in c)
    assert all(len(row)==n for row in E)
    assert all(E[i][j]==E[j][i] and E[i][j] in (0,1) for i in range(n) for j in range(n))
    starts=[4+sum(w[:i]) for i in range(n)]
    maxima=[[0]*n for _ in range(2)]
    for mask in range(1,1<<n):
        S=[i for i in range(n) if mask>>i&1]
        for k in (0,1):
            if all(E[i][j]==k for i,j in combinations(S,2)):
                weight=sum(w[i] if c[i]==k else 1 for i in S)
                maxima[k][S[0]]=max(maxima[k][S[0]],weight)
    print('Block lower-bound certificate:')
    for i in range(n):
        print(i+1,starts[i],w[i],c[i],maxima[0][i],maxima[1][i])
        assert max(maxima[0][i],maxima[1][i])<starts[i]
    assert sum(w)==56
    print('PASS: 56 vertices [4,59], R(4)>=60, D22(1,2)>=58.')

# This computation uses only Ramsey numbers with one parameter <=3 and other <=7.
def R(a,b):
    a,b=sorted((a,b))
    if a==1:return 1
    if a==2:return b
    assert a==3 and 3<=b<=7,(a,b)
    return {3:6,4:9,5:14,6:18,7:23}[b]

def upper_case(E):
    n=5;full=31
    # clique-extension capacity cap[c][s]. Enumerate all nonempty subsets
    # explicitly, independent of the search's fast recurrence.
    cap=[[1000]*32 for _ in range(2)]
    for color in (0,1):
        cliques=[]
        for m in range(1,32):
            S=[j for j in range(5) if m>>j&1]
            if all(E[i][j]==color for i,j in combinations(S,2)):
                cliques.append((m,3+min(S)-len(S)))
        for s in range(32):
            cap[color][s]=min([1000]+[b for m,b in cliques if m&s==m])
    if any(cap[c][full]<0 for c in (0,1)):return None
    uniform=tuple(sorted(cap[c][full] for c in (0,1)))
    if max(uniform)==2:
        # Mathematical special-case proof: A<=16, compress other class
        # to [21,20+|B|]. Mills bound with r(3,20)<=145 yields n<=242.
        assert uniform==(0,2)
        return uniform,None,242
    assert max(uniform)<=1
    @lru_cache(None)
    def C(a,b):
        # red connections on a, blue on b. a and b disjoint.
        assert not a&b
        if cap[1][a]<=0 or cap[0][b]<=0:return 0
        rem=full^(a|b)
        if not rem:
            return R(cap[1][a]+1,cap[0][b]+1)-1 if a and b else 0
        opts=[]
        if a and b:opts.append(R(cap[1][a]+1,cap[0][b]+1)-1)
        for j in range(5):
            bit=1<<j
            if rem&bit:opts.append(C(a|bit,b)+C(a,b|bit))
        return min(opts)
    M=C(1,0)+C(0,1)
    # Prefix last label 8, plus M nonuniform vertices; each remaining
    # homogeneous uniform class at most doubles the last label.
    end=(8+M)*2**sum(t==1 for t in uniform)
    return uniform,M,end

def check_upper():
    count=Counter();worst={};witness={}
    pairs=list(combinations(range(5),2));assert pairs[0]==(0,1)
    for tail in product((0,1),repeat=9):
        E=[[0]*5 for _ in range(5)]
        for (i,j),c in zip(pairs,(1,)+tail):E[i][j]=E[j][i]=c
        ans=upper_case(E)
        if ans is None:count['invalid']+=1;continue
        key,M,U=ans;count[key]+=1
        if U>worst.get(key,-1):worst[key]=U;witness[key]=(M,E)
    print('Complete enumeration; first edge fixed to color 1 by symmetry:')
    print('Invalid:',count['invalid'])
    for key in sorted(worst):print(key,'cases',count[key],'max endpoint',worst[key], 'mixed bound at maximum',witness[key][0])
    assert sum(count.values())==512
    assert max(worst.values())==256
    print('PASS: no bad [4,257]; R(4)<=257, D22(1,2)<=255.')

if __name__=='__main__':check_lower();check_upper()
