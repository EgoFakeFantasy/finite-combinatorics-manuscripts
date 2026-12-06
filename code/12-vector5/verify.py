#!/usr/bin/env python3
"""Finite regression of compressed macros; huge values stay symbolic."""
from itertools import product

def step(v):
    i=next((i for i in range(3,-1,-1) if v[i]),None)
    if i is None: return None
    u=list(v); u[i]-=1; u[i+1]=sum(v)
    return tuple(u)

def Q(p,s):
    assert (s*(s+2*p+3))%2==0
    return s*(s+2*p+3)//2-1

def R(p,s):
    t=2*s-1; count=1
    for j in range(s):
        count+=1+t
        t=Q(p+s-1-j,t)
    return t,count

def until(v,stop):
    count=0
    while not stop(v):
        v=step(v); assert v is not None
        count+=1
    return v,count

cnt=0
for a,b,c,d,e in product(range(3), repeat=5):
    v=(a,b,c,d,e)
    w,k=until(v,lambda w:w[3]==0)
    assert k==d and w==(a,b,c,0,e+d*(a+b+c)+d*(d+1)//2)
    cnt+=1
print('last-coordinate flush: PASS',cnt,'cases')
cnt=0
for a,b,c,e in product(range(4),repeat=4):
    if not c:continue
    v=(a,b,c,0,e);s=sum(v);p=a+b+c-1
    w,k=until(v,lambda w:w[2]==c-1 and w[3]==0)
    assert w[:4]==(a,b,c-1,0) and sum(w)==Q(p,s) and k==s+1
    cnt+=1
print('third-coordinate macro: PASS',cnt,'cases')
cnt=0
for a,b,e in product(range(4),repeat=3):
    s=a+b+e
    if not b or s>3:continue
    v=(a,b,0,0,e);p=a+b-1
    w,k=until(v,lambda w:w[1]==b-1 and w[2]==w[3]==0)
    assert w[:4]==(a,b-1,0,0) and (sum(w),k)==R(p,s)
    cnt+=1
print('second-coordinate macro: PASS',cnt,'cases')
# Direct original process, stopping at (1,1,0,0,e).
v=(2,0,0,0,0)
w,k=until(v,lambda w:w[:4]==(1,1,0,0))
assert w==(1,1,0,0,440382) and k==984
assert R(2,3)==(440384,983)
print('actual initial prefix: PASS',k,'steps, state',w)
t=5
track=[t]
for p in [4,3,2]:
    t=Q(p,t);track.append(t)
assert track==[5,39,935,440384]
print('macro totals:',track)
# finite checks of symbolic comparison constants (not expansion of X)
u=t
assert 2*u-1>2*(2**16) and 4*u-2<2**32
assert u+4==440388 and u+5==440389
assert 65536<u+4<u+5<2**65536-1
assert 1000000<2**(u+4)
print('tower comparison seed inequalities: PASS')
print('No enormous iteration or final integer evaluated; general inequalities proved in text.')

from fractions import Fraction

def log_interval(m):
    scale = 2**100
    z = (m - 1) / (m + 1)
    assert 2*z**65 / (65*(1-z*z)) < Fraction(1, scale)
    lower = sum(int(scale*2*z**(2*i+1)/(2*i+1)) for i in range(32))
    return Fraction(lower, scale), Fraction(lower+33, scale)

x = 2*u-1
for j in range(2):
    x = x*(x+2*(u-j)+3)//2 - 1
assert x == 300896133696268015382400
yl, yh = log_interval(Fraction(x, 2**77))
zl, zh = log_interval(Fraction(2))
assert Fraction("19.24840293789572") < (76+yl/zh)/4
assert (76+yh/zl)/4 + Fraction(2*u+3, x) < Fraction("19.24840293789573")
print("Certified seed interval: (19.24840293789572, 19.24840293789573)")
