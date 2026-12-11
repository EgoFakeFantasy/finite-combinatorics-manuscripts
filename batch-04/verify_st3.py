#!/usr/bin/env python3
"""Verify ST3(2)'s lower witness and enumerate all four-point bad maps.
No SMT dependency. The upper bound 5 has a separate mathematical proof.
"""
from itertools import permutations

T=[[1,1,3,1],[2,1,2,4],[3,1,1,1],[2,4,2,1]]
for a in range(4):
    for b in range(4):assert 1<=T[a][b]<=max(a,b)+1
for a,b,c in permutations(range(4),3):
    x,y=T[a][b],T[b][c]
    assert (x-y)%2 or x>y,(a,b,c,x,y)

n=4
edges=sorted(((a,b) for a in range(1,n+1) for b in range(1,n+1) if a!=b),key=lambda e:(max(e),e))
by_edge={e:[] for e in edges}
for a,b,c in permutations(range(1,n+1),3):
    by_edge[a,b].append(((a,b),(b,c)))
    by_edge[b,c].append(((a,b),(b,c)))
values={};solutions=[];nodes=0

def rec(i):
    global nodes
    nodes+=1
    if i==len(edges):
        solutions.append(dict(values));return
    edge=edges[i]
    for value in range(1,max(edge)+1):
        values[edge]=value
        valid=True
        for e,f in by_edge[edge]:
            if e in values and f in values:
                x,y=values[e],values[f]
                if x%2==y%2 and x<=y:valid=False;break
        if valid:rec(i+1)
    del values[edge]

rec(0)
assert len(solutions)==2,len(solutions)
plain={(a,b):T[a-1][b-1] for a,b in edges}
swap={1:2,2:1,3:3,4:4}
other={(a,b):plain[swap[a],swap[b]] for a,b in edges}
assert plain in solutions and other in solutions
print('24 ordered triples checked; two non-diagonal four-point bad maps, related by swapping 1 and 2.')
print('Backtracking nodes:',nodes)
