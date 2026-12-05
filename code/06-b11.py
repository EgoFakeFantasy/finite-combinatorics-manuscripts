from fractions import Fraction as Q
from math import isqrt
from functools import lru_cache
from pathlib import Path
import json

# First-round constants, recomputed without importing old code.
s=5
old=[s]
for _ in range(11):
    s+=s*s//25+1
    old.append(s)
m=s*s//50-3*s
assert s==2422190985396235731810
assert m==117340183394695749196875871461071417722092
print('R1 constants:',s,m)

# All indices in the explicit prefix are global, starting with 1.
x=[Q(0)]*9
assert len(x)+1==10

def emit_repeated_grid(a,w,reps):
    u=len(x)+1
    count=(w*u*u).__floor__()+1
    block=[a+Q(j,u*u) for j in range(count) for _ in range(reps)]
    assert block[0]>=a and block[-1]<=a+w
    x.extend(block)
    return len(x)+1

# The [25/100,34/100] outer interval contains five subintervals
# J_j=[(25+2j)/100,(26+2j)/100]. First two are explicit rank-7 blocks.
J=[(Q(25+2*j,100),Q(1,100)) for j in range(5)]
assert J[-1][0]+J[-1][1]==Q(34,100)
assert all(J[j+1][0]-(J[j][0]+J[j][1])>=Q(1,100) for j in range(4))
assert emit_repeated_grid(*J[0],6)==22
assert emit_repeated_grid(*J[1],6)==52
print('First two warm-up blocks: 10 -> 22 -> 52')
# Third subinterval: eleven smaller intervals, each rank <=6.
u=52
w=Q(1,u*u)
a=J[2][0]
assert 21*w<=J[2][1]
hist=[len(x)+1]
for j in range(11):
    hist.append(emit_repeated_grid(a+2*j*w,w,5))
assert hist==[52,62,72,82,97,117,147,187,252,372,632,1372]
assert len(x)==1371 and hist[-1]>=8*10*10
assert all(Q(0)<=v<=Q(1) for v in x)
assert all(a<=b for a,b in zip(x,x[1:]))
print('Third warm-up block:', ' -> '.join(map(str,hist)))

# Exact dynamic programming for the longest good index list in the prefix.
# pref[j][h] = max length of a good list ending (r,j) with 1<=r<=h.
# pref[j][0]=0. If n/d is the distance between the last pair (i,j),
# the legal previous indices h satisfy h*h*n < d, computed exactly.
def max_good_length(vals):
    nums=[0]+[v.numerator for v in vals]
    dens=[1]+[v.denominator for v in vals]
    pref=[[0],[0]]
    best=1 if vals else 0
    for j in range(2,len(vals)+1):
        row=[0]*j
        for i in range(1,j):
            n=abs(nums[j]*dens[i]-nums[i]*dens[j])
            d=dens[i]*dens[j]
            h=i-1 if n==0 else min(i-1,isqrt((d-1)//n))
            candidate=2
            if h>0:
                candidate=max(candidate,pref[i][h]+1)
            row[i]=max(row[i-1],candidate)
        pref.append(row)
        best=max(best,row[-1])
    return best

best=max_good_length(x)
assert best<=10
print('Actual rational prefix:',len(x),'entries; exact longest good index list =',best)
# Verify the DP independently by brute-force subsets for small prefixes.
from itertools import combinations
for n in range(1,11):
    vals=x[:n]
    brute=0
    for r in range(1,n+1):
        for K in combinations(range(1,n+1),r):
            if all(abs(vals[K[i+1]-1]-vals[K[i]-1])*K[i-1]**2<1 for i in range(1,r-1)):
                brute=max(brute,r)
    assert brute==max_good_length(vals)
print('DP cross-check on all subsets of first 1..10 entries: PASS')

# All four outer blocks after the first index, exactly separated by 1/4.
outer=[(Q(0),Q(0)),(Q(25,100),Q(34,100)),(Q(59,100),Q(67,100)),(Q(92,100),Q(1))]
assert all(c-b>=Q(1,4) for (a,b),(c,d) in zip(outer,outer[1:]))
assert all(b-a>=Q(1,16) for a,b in outer[2:])
print('Outer interval separation and all rational packing constants: PASS')

# General preheating lemma: check small instances only; proof is in note.
for D in range(8,501):
    u=D
    for _ in range(3*D):
        if u>=8*D*D: break
        u+=u*u//(D*D)+1
    assert u>=8*D*D
print('Preheating finite instances D=8..500: PASS')

# Exact optimality check for the abstract slot system on small actual
# instances and on a strictly increasing linear branching surrogate.
def make_solver(c):
    @lru_cache(None)
    def p(r,t):
        if r==0: return t+1
        z=t+1
        for _ in range(c(t)):
            z=p(r-1,z)
        return z
    def potential(t,state):
        for r in state:
            t=p(r,t)
        return t
    @lru_cache(None)
    def exhaustive(t,state):
        if not state: return t
        outcomes=[]
        for r in set(state):
            rem=list(state);rem.remove(r)
            if r: rem += [r-1]*c(t)
            outcomes.append(exhaustive(t+1,tuple(sorted(rem))))
        return max(outcomes)
    return p,potential,exhaustive

p,pot,ex=make_solver(lambda t:t*t+1)
cases=0
for t in range(1,4):
    for a in range(4):
        for b in range(3):
            if b==2 and (t+a)>3: continue
            st=(0,)*a+(1,)*b
            # Bound the exhaustive toy calculation to small actual cases.
            if pot(t,st)>100: continue
            assert pot(t,st)==ex(t,st)
            cases+=1
assert p(2,1)==74 and ex(1,(2,))==74
cases+=1
print('Actual quadratic-branch slot system exhaustive small-state checks:',cases,'PASS')

p,pot,ex=make_solver(lambda t:t)
cases=0
for t in range(1,3):
    for st in [(2,), (0,2), (1,2),(0,1,2),(0,0,2),(1,1,2)]:
        if pot(t,st)>100: continue
        assert pot(t,st)==ex(t,st)
        cases+=1
print('Linear-branch surrogate small-state checks:',cases,'PASS')

# Finite base arithmetic for the final seven-arrow comparison.
assert 2**16>4*16**2+1
assert 3*16**2+16+4<=4*16**2
assert 2**16>16**2+16+1
print('Seven-arrow comparison base inequalities: PASS')

# Retain the full finite rational witness with exact numerator/denominator.
path=Path(__file__).with_name('B11_R2_prefix_certificate.json')
path.write_text(json.dumps({'index_origin':1,'entries':[[v.numerator,v.denominator] for v in x], 'longest_good_length':best},ensure_ascii=False,separators=(',',':')),encoding='utf-8')
print('Certificate:',path.name)
print('PASS. All astronomical stages and universal bounds are proved symbolically, not enumerated.')
