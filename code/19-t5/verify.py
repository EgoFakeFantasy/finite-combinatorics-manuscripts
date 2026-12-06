#!/usr/bin/env python3
"""Finite verification of the tree recurrence. Standard library only.
No X, target integer, or enormous log iterations are expanded.
"""
from fractions import Fraction
from itertools import product
from math import isqrt

# Independent endpoint recursion using the LAST occupied label, not next label.
def last(h,t):
    if h==0: return t
    v=t
    for _ in range(t):
        v=last(h-1,v+1)
    return v

# Compressed last-label recurrence with a closed formula at height <=2.
def last_macro(h,t):
    if h==0: return t
    if h==1: return 2*t
    if h==2: return ((t+2)<<t)-2
    v=t
    for _ in range(t):
        v=last_macro(h-1,v+1)
    return v

# Explicit scan of the original right-end string rewrite rule.
def erase(h,t):
    s=[h]; n=t
    while s:
        k=s.pop()
        if k: s += [k-1]*n
        n+=1
    return n-1

cases=list(product(range(3),range(1,13)))+[(3,1),(3,2)]
# h=3,t=2 already gives >22 trillion vertices, do not expand.
cases.remove((3,2))
for h,t in cases:
    assert last(h,t)==last_macro(h,t)==erase(h,t)
assert [last_macro(k,1) for k in range(5)]==[1,2,4,14,22539988369406]
print('Independent last-label vs literal string rewrite:',len(cases),'small instances PASS')
print('Exact sequence through height 4: PASS')

D=97*2**95-1
assert D==3842565881941820373286881591295
assert D.bit_length()==102
assert 2**101<D+2<2**102
assert 5*(D+4)<4*2**102
assert D>65536 and 2*D+1<2**65536
assert D+2>5*2**99
# Because x0=(D+2)*2^D and D>1100, 5/x0 < 2^(-D-99) < 2^-1100.
assert D+99>1100
print('Seed, old coefficient margins, new error margin: PASS')

# For w>=64: log2(w+3)<=floor(sqrt(w)), by the integer induction in the proof.
assert (8+1)**2+2 <= 2**8
# To show 8*sqrt(x)<2^(x/2) for integers x>=64, use 64*x<2^x.
assert 64*64<2**64
for w in range(64,2049):
    assert 64*w<2**w
    assert w+3<=2**isqrt(w)
    assert ((w+3)<<(w+1))-2>=4*w
print('Small-instance growth inequalities: 1985 PASS (proof universal)')

# Rigorous binary interval for log2(q), q=(D+2)/2^101.
# For z=(r-1)/(r+1), ln(r)=2*sum_{k>=0} z^(2k+1)/(2k+1).
# Sum 400 terms in directed, scaled integer arithmetic; remainder <1 unit.
P=1024; SCALE_BITS=1100; S=1<<SCALE_BITS; N=400

def ln_bounds(n,d):
    assert d<n<=2*d
    p=n-d; q=n+d
    assert 3*p<=q
    lo=0; a=p; b=q
    for k in range(N):
        lo+=(2*S*a)//((2*k+1)*b)
        a*=p*p; b*=q*q
    # tail <=2*(p/q)^(2N+1)/((2N+1)*(1-(p/q)^2))
    assert 2*S*a*q*q < (2*N+1)*b*(q*q-p*p)
    return lo,lo+N+1

lq,uq=ln_bounds(D+2,1<<101)
l2,u2=ln_bounds(2,1)
lo=Fraction(lq,u2)
# Extra positive error from the theorem is <1/S.
hi=Fraction(uq,l2)+Fraction(1,S)
assert 0<lo<hi<1
assert hi-lo < Fraction(1,1<<1080)
L=(lo.numerator<<P)//lo.denominator
U=(hi.numerator<<P)//hi.denominator
assert L==U
print('Rigorous log series interval width < 2^-1080: PASS')
print('Unique 1024-bit fractional prefix (256 hex digits):')
print(f'{L:0256x}')
print('Exact floor of 2^1024 times fractional part:',L)
# Output rational bounds as well, to permit independent floor checks.
print('Scaled ln(q) bounds at scale 2^1100:',lq,uq)
print('Scaled ln(2) bounds at scale 2^1100:',l2,u2)
print('No giant tower or X computed; the proof of the error bound is analytic.')
