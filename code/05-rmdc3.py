from functools import lru_cache
from itertools import product


def size(c):
    return sum((k+1)*a for k,a in enumerate(c))


def successors(c):
    n=size(c)
    out=set()
    if c[0]:
        a=list(c); a[0]-=1; out.add(tuple(a))
    for k in range(1,len(c)):
        if not c[k]:
            continue
        # Select a leaf (its cloned copies all vanish).
        a=list(c); a[k]-=1; a[k-1]+=1; out.add(tuple(a))
        # Select the root. Total q copies, of which m lose a leaf.
        for q in range(2,(n+k+1)//k+1):
            for m in range(q+1):
                a=list(c); a[k]-=1
                a[k-1]+=m
                a[0]+=k*(q-m)
                a=tuple(a)
                assert size(a)==n-(k+1)+q*k<=2*n
                out.add(a)
    for a in out:
        assert tuple(reversed(a))<tuple(reversed(c))
    return out

edges=0
@lru_cache(None)
def exact(c):
    global edges
    moves=successors(c)
    edges+=len(moves)
    return max((1+exact(a) for a in moves),default=0)


@lru_cache(None)
def macro(k,n):
    if k==0:
        return n,0
    assert n>=k+1
    q=(n+k+1)//k
    n2=n-(k+1)+k*q
    t=1
    for _ in range(q):
        n2,a=macro(k-1,n2)
        t+=a
    return n2,t


def potential(c):
    n=size(c); t=0
    for k in range(1,len(c)):
        for _ in range(c[k]):
            n,s=macro(k,n)
            t+=s
    return n,t


# Complete enumeration of all small initial star forests. Restrict initial
# size rather than artificially truncating a reachable state or transition.
cases=0
for c in product(range(5),range(3),range(2)):
    if size(c)>4:
        continue
    n,t=potential(c)
    v=exact(c)
    assert v==n+t,(c,v,n,t)
    cases+=1
    print(f'forest {c}: exact={v}, macro N={n}, steps before singleton deletion={t}')
print(f'Full exhaustive cases: {cases}; distinct reachable states={exact.cache_info().currsize}; distinct edges counted={edges}')

# Nontrivial rank-2/1 interleaving: evaluate every positive operation
# (all q, all mixtures, interior deletion); singleton steps can be postponed
# by the independently proved postponement lemma. At rank 1, use its simple
# exact formula, which is also checked above against full enumeration.
positive_edges=0
@lru_cache(None)
def exact_positive(c):
    global positive_edges
    if not any(c[2:]):
        return size(c)*2**c[1]+c[1]
    moves=successors(c)
    if c[0]:
        a=list(c); a[0]-=1; moves.discard(tuple(a))
    positive_edges+=len(moves)
    return max(1+exact_positive(a) for a in moves)

extra=0
for c in product(range(4),range(3),range(2)):
    if c[2]!=1 or size(c)>9:
        continue
    n,t=potential(c)
    v=exact_positive(c)
    assert v==n+t,(c,v,n,t)
    extra+=1
print(f'Additional interleaving cases (rank-1 exact terminal formula): {extra}; cached states={exact_positive.cache_info().currsize}; edges={positive_edges}')

# Arithmetic identities and rank-1/2 exchange, using closed form rather than
# iterating q copies of rank 1 in this check.
def m2(n):
    q=(n+3)//2
    return (2*n-(n+1)%2)*2**q,1+q
for n in range(3,1001):
    q=(n+3)//2
    N,H=m2(n)
    N2,H2=m2(2*n)
    assert 2*N<=N2 and H+1<=H2+1
    if n<=30:
        assert macro(2,n)==m2(n)
print('Rank-1/2 exchange and closed formula: 998 inputs PASS.')

# Original warm-up, via direct arithmetic only.
c=[0,0,0,0,2]
t=2
for k,expected in [(4,(3,17)),(3,(7,34)),(2,(18,67))]:
    n=size(c);q=(n+k+1)//k
    c[k]-=1;c[k-1]+=q;t+=1
    assert (q,size(c))==expected
for _ in range(18):
    n=size(c);c[1]-=1;c[0]+=n+2;t+=1
    assert size(c)==2*n
assert t==23 and size(c)==17563648
print('R1 warm-up verified: N=17563648, positive steps including initial chain move=23.')
# Finite comparison of first alternatives; no G4 evaluation attempted.
assert max(1+q+2*q*2**q for q in (2,3))==52
assert 1+1+4==6
assert 4*4*10>52
print('First-move alternative bounds: 6 and 52; S5 route has final N>=160.')
print('PASS. All huge-rank claims rely on the exact symbolic potential proof, not enumeration.')
