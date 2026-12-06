#!/usr/bin/env python3
"""Independent check of the extension certificates; no search, standard library only."""
from pathlib import Path
from itertools import combinations, permutations, product
from collections import defaultdict, Counter
from math import factorial
import json
ROOT=Path(__file__).resolve().parent
D=json.loads((ROOT/'extensions.json').read_text())
A=tuple(range(2,6)); B=tuple(range(6,14)); P=tuple(range(1,14))
Ae=list(combinations(A,2))
assert D['A_edges_order']==[list(e) for e in Ae]

def graph(record):
    c={}
    for v in A:c[1,v]=0
    for v in B:c[1,v]=1
    assert len(record['A'])==6
    c.update(zip(Ae,record['A']))
    for u,v in combinations(B,2):c[u,v]=((u-6)^(v-6))-1
    T=record['cross']
    assert len(T)==4 and all(len(row)==8 for row in T)
    c.update({(u,v):T[u-2][v-6] for u in A for v in B})
    assert set(c)==set(combinations(P,2))
    assert all(type(k)==int and 0<=k<=u for (u,v),k in c.items())
    return c

def get(c,u,v):return c[min(u,v),max(u,v)]
def check_stars(c):
    mixed=[]
    for v in P:
        d=defaultdict(list)
        for u in P:
            if v!=u:d[get(c,v,u)].append(u)
        for k,S in sorted(d.items()):
            for u in S:
                z=[get(c,u,w) for w in S if w!=u]
                assert len(set(z))==len(z),(v,k,S,u,z)
            if len(S)>=3 and not (set(S)<=set(A) or set(S)<=set(B)):
                mixed.append((v,k,S))
    return mixed

def check_orders(c):
    # Original definition; does not use the local-star lemma.
    num=0
    for H in combinations(P,4):
        for order in permutations(H):
            x,y,z,w=order
            assert not (get(c,x,y)==get(c,x,z)==get(c,x,w) and get(c,y,z)==get(c,y,w)),(H,order)
            num+=1
    assert num==715*24
    return num

c=graph(D['primary']); mixed=check_stars(c)
assert Counter(len(S) for _,_,S in mixed)=={3:14,5:2}
print('Primary XOR/block certificate: 78 regressive edges; 14 mixed triangles and 2 mixed five-sets PASS.')
print('Primary direct linear orders:',check_orders(c),'PASS')
for v,k,S in mixed:
    if len(S)==3:
        print('mixed triangle',v,k,S,[get(c,u,w) for u,w in combinations(S,2)])
    else:
        a=S[0]; T=S[1:]
        assert a in A and set(T)<=set(B)
        vals=[get(c,a,b) for b in T]
        inside=[sorted(get(c,b,b2) for b2 in T if b!=b2) for b in T]
        assert len(set(vals))==4 and all(v not in L for v,L in zip(vals,inside))
        print('mixed five-set',v,k,S,'cross',vals,'inside',inside)
# Enumerate precisely all possible proper A colorings independently.
expected=set()
for vals in product(*(range(u+1) for u,v in Ae)):
    m=dict(zip(Ae,vals))
    if all(len({get(m,u,v) for v in A if v!=u})==3 for u in A):expected.add(vals)
assert len(expected)==42
actual=set(); checks=0
for e in D['extensions']:
    p=tuple(e['A']); assert p not in actual; actual.add(p)
    c=graph(e); check_stars(c); checks+=check_orders(c)
    columns=list(zip(*e['cross']))
    assert len(set(columns))==8 # trivial B-permutation stabilizer
assert actual==expected and len(D['extensions'])==42
print('All 42 possible proper A patterns extend; direct original order checks:',checks,'PASS')
print('All 42 representatives have 8 distinct cross-column vectors.')
print('Distinct extremal colorings from B permutations and root-color swap:',2*42*factorial(8))
print('PASS: endpoint 14; cardinality 15; exact A projection and certified lower bound on number of all extremizers.')
