#!/usr/bin/env python3
"""Independent arithmetic check of the finite capacity relaxation for KM_2(6).
The mathematical proof in the accompanying paper shows that every bad colouring
induces a trace in this relaxation. No graph search and no external solver.
"""
from functools import lru_cache
from math import comb
from fractions import Fraction

J,R,T0=35,37,40
OLD=41*2**37-1
LOWER=5*2**16-3
UPPER=1529008095229
K=UPPER+2
# To prove g<=UPPER, exclude bad colourings on [2,N] for N>=UPPER.

# Recursive complete refutation. True means no completion can reach K.
def refute(K,J,R,T0):
    @lru_cache(None)
    def f(j,r,T,D):
        if (D << (R-r)) < K:
            return True
        if ((T+R-r) << (J-j)) < K:
            return True
        if T>=K:
            return False
        if j<J and not f(j+1,r,2*T,D):
            return False
        if r<R and not f(j,r+1,T+1,D+T):
            return False
        return True
    ans=f(0,0,T0,T0)
    return ans,f.cache_info()

# Alternative traversal: topological DP on (j,r), Pareto pruning.
# This does not call or import refute; the states have the same semantics.
def reachable(K,J,R,T0):
    cells={(0,0):[(T0,T0)]}; counts=[]
    for j in range(J+1):
        for r in range(R+1):
            pairs=cells.pop((j,r),[])
            good=[]; best_D=-1
            for T,D in sorted(set(pairs),reverse=True):
                if D*(2**(R-r))<K: continue
                if (T+R-r)*(2**(J-j))<K: continue
                if D<=best_D: continue
                best_D=D;good.append((T,D))
            counts.append(len(good))
            for T,D in good:
                # Completing with the remaining ordinary-group openings
                # only preserves the D-capacity and may achieve K.
                if T*(2**(J-j))>=K:
                    return True,sum(counts),max(counts)
                if j<J:cells.setdefault((j+1,r),[]).append((2*T,D))
                if r<R:cells.setdefault((j,r+1),[]).append((T+1,D+T))
    return False,sum(counts),max(counts)

# Exhaustive small-scale regression of pruning and both traversals.
def brute(K,J,R,T0):
    def run(j,r,T,D):
        if D*2**(R-r)<K: return False
        if T>=K: return True
        return ((j<J and run(j+1,r,2*T,D)) or
                (r<R and run(j,r+1,T+1,D+T)))
    return run(0,0,T0,T0)

checks=0
for j in range(5):
  for r in range(5):
    for t in (3,4,7):
      for k in range(1,(t+r)*2**j+2):
        x=brute(k,j,r,t)
        assert refute(k,j,r,t)[0] == (not x)
        assert reachable(k,j,r,t)[0] == x
        checks+=1
print('Small exhaustive abstract systems / targets checked:',checks)

# Core refutation and an adjacent feasible target in the relaxation.
# Feasibility at K-1 is not asserted for the original colouring problem.
for k,expected_refute in ((K,True),(K-1,False)):
    a,info=refute(k,J,R,T0)
    b,nfront,maxfront=reachable(k,J,R,T0)
    assert a==expected_refute and b!=a
    print(f'K={k}: recursive refutes={a}; states={info.currsize}; cache_hits={info.hits}')
    print(f'  Pareto DP feasible={b}; retained={nfront}; largest frontier={maxfront}')

# The other cases in the proof.
small=6*2**21-2
late=37+37*comb(34,3)
assert late == 221445
assert 78*2**34 - 2 < UPPER
assert small<UPPER and late<UPPER
assert all(37-b<=b for b in range(19,38))
assert all(b+1+(37-b)==38 for b in range(19,37))
assert LOWER==327677 and OLD==5634997092351
assert UPPER==1529008095229 and K==1529008095231
assert LOWER<UPPER<OLD
print('Small second-root case max endpoint:',small)
print('Late second-root case max endpoint:',late)
print('Published lower:',LOWER)
print('Published upper:',OLD)
print('Upper bound:',UPPER)
print('Exact relative reduction:',Fraction(OLD-UPPER,OLD))
print('Reduction percent:',100*(OLD-UPPER)/OLD)
print('PASS: finite arithmetic proof obligations and both refutations.')
