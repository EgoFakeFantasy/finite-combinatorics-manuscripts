#!/usr/bin/env python3
"""Exact rational certificate for TS(1)=22.
No floating point, no numerical library, no SAT solver.
Taylor polynomials of degree 161 and Lagrange remainders enclose sin(m),cos(m).
"""
from fractions import Fraction as Q
from math import factorial
from itertools import combinations
import json

# For m>=1, prove k/1000 < tan(m) < (k+1)/1000.
# This is a proposed certificate: every entry is checked below from rational Taylor bounds.
K={1:1557,2:-2186,3:-143,4:1157,5:-3381,6:-292,7:871,
   8:-6800,9:-453,10:648,11:-225951,12:-636,13:463,14:7244,
   15:-856,16:300,17:3493,18:-1138,19:151,20:2237,21:-1528,22:8,23:1588}
N=80

def tan_enclosure(m):
    assert 0<=m<=23
    if m==0:return Q(0),Q(0)
    sin_poly=sum((Q((-1)**j*m**(2*j+1),factorial(2*j+1)) for j in range(N+1)),Q(0))
    cos_poly=sum((Q((-1)**j*m**(2*j),factorial(2*j)) for j in range(N+1)),Q(0))
    error=Q(m**(2*N+2),factorial(2*N+2))
    sl,sh=sin_poly-error,sin_poly+error
    cl,ch=cos_poly-error,cos_poly+error
    assert cl>0 or ch<0,('cos enclosure contains 0',m)
    corners=[s/c for s in (sl,sh) for c in (cl,ch)]
    return min(corners),max(corners)

bounds={0:(Q(0),Q(0))}
for m in range(1,24):
    lo,hi=tan_enclosure(m)
    a,b=Q(K[m],1000),Q(K[m]+1,1000)
    assert a<lo<=hi<b,('proposed decimal enclosure failed',m)
    bounds[m]=(a,b)
    bounds[-m]=(-b,-a)

positive_bands=[(Q(3,5),Q(8,5)),(Q(2),Q(3)),(Q(3),Q(4)),
                (Q(13,2),Q(15,2)),(Q(225),Q(226))]
bands=[(-Q(1,2),Q(1,2))]+positive_bands+[(-b,-a) for a,b in positive_bands]
assert len(bands)==11
assert all(b-a<=1 for a,b in bands)
cover={}
for m in range(-23,24):
    lo,hi=bounds[m]
    suitable=[j for j,(a,b) in enumerate(bands) if a<=lo and hi<=b]
    assert suitable,('not covered',m,lo,hi)
    cover[m]=suitable[0]

w=[0,2,2,0,-5,-5,-2,-2,-4,-4,4,4,11,11,-11,-11,8,8,5,5,-8,-8]
assert len(w)==22
assert all(abs(m)<=i for i,m in enumerate(w,1))
# Structural facts: 11 separated tangent levels, each repeated twice.
assert len(set(w))==11
assert all(w.count(m)==2 for m in set(w))
levels=sorted(set(w),key=lambda m:bounds[m][0])
assert all(bounds[b][0]-bounds[a][1]>1 for a,b in zip(levels,levels[1:]))
# Independently reject every three-position good subsequence.
def positive(m):return bounds[m][0]>0
def negative(m):return bounds[m][1]<0
def known_ge(a,b):return a==b or bounds[a][0]>bounds[b][1]
def known_le(a,b):return a==b or bounds[a][1]<bounds[b][0]
for i,j,k in combinations(range(22),3):
    vals=[w[i],w[j],w[k]]
    # At least one pair is farther than 1 apart.
    assert max(bounds[m][0] for m in vals)-min(bounds[m][1] for m in vals)>1
    # Neither all-positive strictly increasing nor all-negative strictly decreasing.
    assert not all(map(positive,vals)) or known_ge(vals[0],vals[1]) or known_ge(vals[1],vals[2])
    assert not all(map(negative,vals)) or known_le(vals[0],vals[1]) or known_le(vals[1],vals[2])

print('TS(1)=22 certificate passed:')
print('  23 rational sin/cos Taylor enclosures, degree 161; denominator 1000 outer tangent intervals.')
print('  All 47 integer arguments -23..23 covered by 11 intervals of length <=1.')
print('  The 22-term witness obeys |x_i|<=i; all 1540 triples fail all three good conditions.')
print('  Eleven tangent levels each occur twice, and every adjacent level is separated by >1.')
print('  Certificate rows: m, lower numerator / 1000, upper numerator / 1000')
for m in range(1,24):print(m,K[m],K[m]+1)
