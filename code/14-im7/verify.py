from itertools import combinations, combinations_with_replacement, product
from functools import lru_cache

# Exponent-pair description of monomial ideals.
def le(a, b):
    return all(x <= y for x, y in zip(a, b))

def contains(I, J):
    return all(any(le(g, h) for g in I) for h in J)

def principal_prefix(t):
    out = []
    for a in range(t, -1, -1):
        for b in range(t - a, -1, -1):
            if (a,b) == (0,0):
                continue
            out.append((a,b))
            t += 1
    return out, t

P,t=principal_prefix(8)
assert len(P)==1012 and t==1020
assert all(sum(p)<=8+i for i,p in enumerate(P))
assert all(p!=(0,0) for p in P)
assert all(not le(p,q) for p,q in combinations(P,2))
print('Principal prefix:', len(P), 'ideals, next degree cap', t)
print('Principal noncontainment pairs:',len(P)*(len(P)-1)//2)

@lru_cache(None)
def F(d,s):
    if d==1: return 2*s+2
    v=0
    for _ in range(s+1): v=F(d-1,v)
    return v

def decreasing_partitions(d,s):
    if d==1: return [(a,) for a in range(s,-1,-1)]
    out=[]
    for a in range(s,-1,-1):
        b=s+len(out)-a
        out.extend(tuple(x+a for x in z)+(a,) for z in decreasing_partitions(d-1,b))
    return out

def gens(z):
    return tuple((i,a) for i,a in enumerate(z))+((len(z),0),)

cases=[(1,s) for s in range(11)]+[(2,s) for s in range(5)]+[(3,0),(3,1),(4,0)]
pairs=0
for d,s in cases:
    rows=decreasing_partitions(d,s)
    assert len(rows)==F(d,s)-s-1
    for i,z in enumerate(rows):
        assert len(z)==d and all(a>=b>=0 for a,b in zip(z,z[1:]))
        assert 0<=z[0]<=s+i
        assert max(sum(g) for g in gens(z))<=max(d,d-1+s+i)
    for z,w in combinations(rows,2):
        assert not le(z,w)
        assert not contains(gens(z),gens(w))
        pairs+=1
    assert rows[-1]==(0,)*d
print('Partition recurrence:',len(cases),'finite instances,',pairs,'pairs')

# Independent ideal membership test and finite diagram word encoding.
def strips_and_core(G,t):
    a=min(x for x,y in G); b=min(y for x,y in G)
    core=[]
    for x in range(a,t):
        height=min(y for u,y in G if u<=x)-b
        if height==0: break
        core.append(height)
    return a,b,tuple(core)

def boundary(z):
    z=tuple(x for x in z if x)
    if not z:return ''
    y=z[0];w=''
    for x in z:
        w+='S'*(y-x)+'E';y=x
    return w+'S'*y

def subword(u,v):
    it=iter(v)
    return all(c in it for c in u)

# All antichains of monomials of total degree <= 4, except the empty set.
T=4;points=[(x,y) for x in range(T+1) for y in range(T+1-x)]
ideals=[]
for mask in range(1,1<<len(points)):
    G=tuple(points[i] for i in range(len(points)) if mask>>i&1)
    if any(le(u,v) or le(v,u) for u,v in combinations(G,2)): continue
    a,b,C=strips_and_core(G,T)
    w=boundary(C)
    assert 0<=a<=T and 0<=b<=T and len(w)<=2*T
    for x,y in product(range(T+3),repeat=2):
        direct=not any(le(g,(x,y)) for g in G)
        encoded=x<a or y<b or (0<=x-a<len(C) and 0<=y-b<C[x-a])
        assert direct==encoded
    ideals.append((G,a,b,w))
implications=0
for (G,a,b,w),(J,A,B,W) in product(ideals,repeat=2):
    if a<=A and b<=B and subword(w,W):
        assert contains(G,J)
        implications+=1
print('Strip/core representation:',len(ideals),'small ideals')
print('Boundary-word order implications:',implications)

# Greedy residual split for binary words.
words=[''.join(z) for n in range(5) for z in product('ES',repeat=n)]
count=0
for u,v in product(words,repeat=2):
    if not u or subword(u,v):continue
    j=0;run=[0]
    for c in v:
        if c==u[j]:
            j+=1;run.append(0)
        else:run[-1]+=1
    assert j<len(u)
    rec=''.join(('S' if u[i]=='E' else 'E')*n+(u[i] if i<j else '') for i,n in enumerate(run))
    assert rec==v
    assert len(run)==j+1 and sum(run)+j==len(v)
    count+=1
print('Binary-word residual representations:',count)
assert all(b+1+6*b**3 <= (b+2)**4 for b in range(1,1001))
print('PASS: finite regression checks only; giant bounds proved by induction in the accompanying paper.')

# Principal ideals preceding the 36 distinct strip profiles.
allowance = 8
prefix = []
for a in range(8, -1, -1):
    row = [(a,b) for b in range(allowance-a, 8-a-1, -1)]
    assert len(row) == allowance-7
    prefix.extend(row)
    allowance += len(row)
assert allowance == 519 and len(prefix) == 511
assert all(8 <= a+b <= 8+i for i,(a,b) in enumerate(prefix))
profiles = sorted(((a,b) for a in range(8) for b in range(8-a)),
                  key=lambda u:(sum(u),u[0]), reverse=True)
assert len(profiles) == 36 and profiles[-3:] == [(1,0),(0,1),(0,0)]
assert allowance-sum(profiles[0])-1 == 511
assert all(not le(u,v) for u,v in combinations(prefix+profiles, 2))
for budget in range(1,101):
    cubic = 2*budget**3 + 4*budget**2 + budget + 1
    assert cubic < (budget+2)**4
    for t in range(1,budget+1):
        assert 2*t*(budget-t)**2 + 2*t*(budget+t) + budget+1 <= cubic
print("511 principal ideals, 36 strip profiles and the cubic budget checks passed.")
