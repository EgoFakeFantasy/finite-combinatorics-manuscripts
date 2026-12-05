from math import isqrt
from itertools import product, combinations

MODES = ('L1','L2','both')
def sq(v): return sum(x*x for x in v)
def goodpair(u,v,p):
    if not all(x<=y for x,y in zip(u,v)): return True
    return (p=='L2' or sum(v)<2*sum(u)) and (p=='L1' or sq(v)<4*sq(u))
def check_path(path,p):
    assert len(path)==len(set(path))
    assert all(all(c>=0 for c in u) for u in path)
    assert all(sum(abs(x-y) for x,y in zip(u,v))==1 for u,v in zip(path,path[1:]))
    assert all(goodpair(u,v,p) for u,v in combinations(path,2))
def Q(h,t,c,p):
    a=2*c+h+t-1
    b=isqrt(4*c*c+3*h*h+3*t*t-1)
    return a if p=='L1' else b if p=='L2' else min(a,b)
def entries(p):
    return [(a,b) for a,b in product(range(2,8),repeat=2) if goodpair((2,2,2),(2,a,b),p)]
def row_bounds(a,b,p):
    I=7 if p=='L1' else 6
    z=max(I,Q(1,a,b,p))
    out=[]
    for t in range(a-1,1,-1):
        z=Q(1,t,z,p);out.append((t,z))
    return out

def phase1_upper(p):
    bounds=[]
    for a,b in entries(p):
        L1=[11]; L2=[47]
        if p!='L2': L1.append(2*(1+a+b)-1)
        if p!='L1':
            central2=4*(1+a*a+b*b)-1
            L1.append(1+isqrt(2*(central2-1)))
            L2.append(central2)
        for t,z in row_bounds(a,b,p)+row_bounds(b,a,p):
            L1.append(1+t+z);L2.append(1+t*t+z*z)
        bounds.append((max(L1),max(L2),a,b))
    return len(bounds),max(r[0] for r in bounds),max(r[1] for r in bounds)

# Actual first phase witnesses, independent pointwise verification.
seed={}
for p in MODES:
    M=7 if p=='L1' else 6
    path=[(2,t,2) for t in range(2,M+1)]
    z=2; ends=[]
    for t in range(M,1,-1):
        d=Q(1,t,z,p);ends.append(d)
        path.extend((1,t,c) for c in range(z,d+1));z=d
    check_path(path,p)
    count,A,B=phase1_upper(p)
    assert max(map(sum,path))==A
    if p!='L1': assert max(map(sq,path))==B
    seed[p]=z
    print(f'{p}: entry cases={count}, prefix vertices={len(path)}, max L1={A}, max L2 squared={B if p!="L1" else "not used"}, endpoints={ends}; PASS')
assert seed=={'L1':512,'L2':184,'both':168}

# Exact endpoint recurrence for the SECOND plane: only the row endpoints are evaluated.
Klower={'L1':520,'L2':190,'both':173}
for p in MODES:
    c=1
    for t in range(seed[p],1,-1):
        d=Q(1,t,c,p)
        assert d>=c and goodpair((1,t,c),(1,t,d),p)
        c=d
    assert c>=2**Klower[p]
    if p=='L1': assert c==2**520
    print(f'{p}: second-plane endpoint V1={c}; floor(log2 V1)={c.bit_length()-1}; PASS')

# Check the endpoint formulas, including the final zero-fuel row.
checks=0
for p in MODES:
    for h,t,c in product(range(2),range(1,40),range(25)):
        d=Q(h,t,c,p)
        assert d>=c
        assert goodpair((h,t,c),(h,t,d),p)
        assert not goodpair((h,t,c),(h,t,d+1),p)
        if c>=1: assert d>=2*c
        if t>=3 and c==0: assert d>=t-1
        checks+=1
    for M in range(4,100):
        assert Q(1,M,1,p)>=M+2
        assert Q(0,M,1,p)>=M+1
        assert Q(0,M,0,p)>=M-1
    for c in range(1,100):
        assert Q(0,0,c,p)==2*c-1
print(f'endpoint and macro checks: {checks} PASS')

# Finite initial upper parameters. The proof explains why these cover all paths.
R1={'L1':516,'L2':185,'both':172}
C2={'L1':510,'L2':188,'both':172}
R2={'L1':1032*2**510,'L2':372*2**188-2,'both':344*2**172}
Kupper={'L1':521,'L2':198,'both':181}
assert 640*2**320 < R2['L1']
assert C2['L2']==6+(187-1-4)
assert C2['both']==6+(171-1-4)
for p in MODES:
    assert R2[p]>=16*R1[p] and R2[p]>=256
    t=2**Kupper[p]
    # c R_2 <= (15/16) E(K); c=5/4 for L1 cap, 2 for L2.
    if p=='L2': assert 32*R2[p]<=15*t
    else: assert 20*R2[p]<=15*t
    print(f'{p}: upper seed K={Kupper[p]}, second-phase capacity={C2[p]}; PASS')
# Rational coefficient estimates for j>=3, using geometric growth ratio >=16.
assert 16*8+15 < 150 # 16/15+1/8 < 5/4 (equivalent 143<150)
assert 8*40+5*5 < 400 # 8/5+1/8 < 2, also proved algebraically in text
for r in range(256,4097):
    assert 2**(r//16)>=2*r+2
print('ALL FINITE CHECKS PASSED. The full lower and upper proofs are symbolic; no huge path or R3 is evaluated.')
