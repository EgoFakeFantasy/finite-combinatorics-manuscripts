"""Check the finite Ferrers-diagram blocks and their allowance accounting."""
from itertools import combinations

def diagrams(d, s):
    if d == 1:
        return [(h,) for h in range(s,-1,-1)]
    out = []
    for h in range(s,-1,-1):
        tails = diagrams(d-1, s+len(out)-h)
        out.extend(tuple(x+h for x in v)+(h,) for v in tails)
    return out

def F(d,s):
    if d == 1:
        return 2*s+2
    r = 0
    for _ in range(s+1):
        r = F(d-1,r)
    return r

for d,s in ((1,5),(2,0),(2,3),(3,1)):
    seq = diagrams(d,s)
    assert len(seq) == F(d,s)-s-1
    assert all(max(v)<=s+j and sorted(v,reverse=True)==list(v) for j,v in enumerate(seq))
    assert all(any(x>y for x,y in zip(a,b)) for a,b in combinations(seq,2))
assert F(2,0)+2-1 == 3
assert F(3,2) == 65534
print("Ferrers allowances, noncontainment and strip transition 2 -> 3 -> 65534 verified.")
