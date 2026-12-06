"""Build each complete window of the eleven-segment obstruction from its coordinates."""
from collections import Counter, defaultdict
from itertools import combinations

segments=[((0,-1),(0,1)),((-3,0),(3,0)),((-2,0),(-2,2)),((2,0),(2,2)),
          ((-2,1),(-1,1)),((2,1),(3,1))]
segments.extend(((0,i+10),(1,i+10)) for i in range(7,12))

def on(p,s):
    return all(min(a,b)<=x<=max(a,b) for x,a,b in zip(p,*s))

def intersect(s,t):
    if (s[0][0]==s[1][0])==(t[0][0]==t[1][0]):
        shared=set(p for p in s+t if on(p,s) and on(p,t))
        assert len(shared)<=1, "overlapping collinear segments"
        return shared
    v,h=(s,t) if s[0][0]==s[1][0] else (t,s)
    p=(v[0][0],h[0][1])
    return {p} if on(p,v) and on(p,h) else set()

for i,s in enumerate(segments):
    hits=set().union(*(intersect(s,t) for t in segments[:i]))
    assert len(hits)<=1

def signatures(window):
    graph=defaultdict(set)
    for s in window:
        vertices=set(s)
        for t in window:
            if t!=s:
                vertices.update(intersect(s,t))
        ordered=sorted(vertices)
        for p,q in zip(ordered,ordered[1:]):
            graph[p].add(q)
            graph[q].add(p)
    todo=set(graph)
    types=[]
    while todo:
        queue=[todo.pop()]
        component=set(queue)
        while queue:
            v=queue.pop()
            for w in graph[v]&todo:
                todo.remove(w)
                queue.append(w)
                component.add(w)
        assert sum(len(graph[v]) for v in component)==2*(len(component)-1)
        branches=tuple(sorted(len(graph[v]) for v in component if len(graph[v])>=3))
        types.append(branches)
    return Counter(types)

windows=[signatures(segments[i-1:2*i]) for i in range(1,6)]
assert windows==[Counter({(4,):1}),Counter({(3,3):1}),Counter({(3,):2}),
                Counter({(3,):1,():3}),Counter({():6})]
print("All eleven additions and the exact component degrees of all five windows verified.")
