#!/usr/bin/env python3
"""Independent exact lower-bound certificate checker; Python standard library.

The proof uses four explicit lattice obstructions, six singular-map
obstructions, and a finite list of full-rank affine maps.  Completeness of
the exploratory matrix enumeration is NOT needed for this lower bound.
"""
from fractions import Fraction as Q
from math import gcd, lcm
from pathlib import Path
import json
import sys


def mv(A, z):
    return tuple(sum(a*x for a, x in zip(row,z)) for row in A)


def affine(A,b,z):
    return tuple(x+y for x,y in zip(mv(A,z),b))


def norm(z):
    return max(map(abs,z),default=0)


def inverse(A):
    n=len(A)
    rows=[[Q(x) for x in row]+[Q(i==j) for j in range(n)]
          for i,row in enumerate(A)]
    for j in range(n):
        pivot=next(i for i in range(j,n) if rows[i][j])
        rows[j],rows[pivot]=rows[pivot],rows[j]
        pivot_value=rows[j][j]
        rows[j]=[x/pivot_value for x in rows[j]]
        for i in range(n):
            if i!=j:
                ratio=rows[i][j]
                rows[i]=[x-ratio*y for x,y in zip(rows[i],rows[j])]
    return [row[n:] for row in rows]


def bounded_coefficients(A,b):
    assert len(A)==len(b)==4 and all(len(row)==4 for row in A)
    assert all(isinstance(x,int) and abs(x)<=1 for row in A for x in row)
    assert all(isinstance(x,int) and abs(x)<=1 for x in b)


def verify(data):
    bound=data['lower_bound']
    assert bound==12681
    cap=bound-1
    mods=[]
    for item in data['modular_obstructions']:
        q,A,v=item['q'],item['A'],item['v']
        assert isinstance(q,int) and q>0
        assert len(v)==4 and all(isinstance(x,int) for x in v)
        inverse(A)  # This independently proves nonsingularity.
        assert mv(A,v)==(q,)*4
        assert norm(v)<=q
        assert gcd(q,*v)==1
        assert [r['r'] for r in item['residues']]==list(range(q))
        for row in item['residues']:
            r,b,z=row['r'],row['b'],row['z']
            assert len(z)==4 and all(isinstance(x,int) for x in z)
            bounded_coefficients(A,b)
            assert affine(A,b,z)==(r,)*4
            assert norm(z)<=r
        mods.append(q)
    period=lcm(*mods)
    assert period==data['mandatory_gap_multiple']==1260

    singular=data['small_t_obstruction']
    A,ell=singular['A'],singular['left_kernel']
    assert sum(ell)==1
    assert tuple(sum(ell[i]*A[i][j] for i in range(4))
                 for j in range(4))==(0,)*4
    assert [p['t'] for p in singular['table']]==list(range(2,8))
    for item in singular['table']:
        t,b,z=item['t'],item['b'],item['z']
        assert len(z)==4 and all(isinstance(x,int) for x in z)
        bounded_coefficients(A,b)
        assert affine(A,b,z)==(t,)*4
        assert sum(a*b_i for a,b_i in zip(ell,b))==t
        assert norm(z)<=t

    profiles=data['profiles']
    for item in profiles:
        A,b=item['A'],item['b']
        bounded_coefficients(A,b)
        inv=inverse(A)
        h=tuple(sum(row) for row in inv)
        c=tuple(-sum(a*x for a,x in zip(row,b)) for row in inv)
        assert mv(A,h)==(1,)*4 and affine(A,b,c)==(0,)*4
        q,r=item['q'],item['r']
        assert 0<=r<q and period%q==0
        assert all((q*x).denominator==1 for x in h)
        assert all((r*x+y).denominator==1 for x,y in zip(h,c))
        slope=Q(item['a'],item['D'])
        offset=Q(item['c'],item['D'])
        assert slope>0
        has_equal_line=False
        for hi,ci in zip(h,c):
            for sign in (-1,1):
                assert slope>=sign*hi
                assert 8*slope+offset>=sign*(8*hi+ci)
                has_equal_line |= slope==sign*hi and offset==sign*ci
        assert has_equal_line

    # A complete union-of-intervals proof for every remaining (t,u) pair.
    # It differs from the greedy witness-selection program used to find
    # the certificate.  No matrix enumeration is trusted here.
    pair_count=0
    covered_triples=0
    for t in range(8,cap-period):
        eligible=[p for p in profiles if t%p['q']==p['r']]
        for u in range(t+period,cap,period):
            intervals=[]
            for p in eligible:
                L=p['a']*t+p['c']
                U=p['a']*u+p['c']
                assert L%p['D']==U%p['D']==0
                lo=max(u+1,L//p['D'])
                hi=min(cap,U//p['D']-1)
                if lo<=hi:
                    intervals.append((lo,hi))
            first_uncovered=u+1
            for lo,hi in sorted(intervals):
                if lo>first_uncovered:
                    break
                first_uncovered=max(first_uncovered,hi+1)
                if first_uncovered>cap:
                    break
            assert first_uncovered>cap,(t,u,first_uncovered)
            pair_count+=1
            covered_triples+=cap-u
    assert pair_count==data['covered_pairs']==57420
    return {
        'status':'PASS',
        'proved_lower_bound':bound,
        'moduli':mods,
        'mandatory_gap_multiple':period,
        'excluded_small_t':list(range(2,8)),
        'explicit_full_rank_obstruction_profiles':len(profiles),
        'remaining_t_u_pairs_covered':pair_count,
        'remaining_t_u_M_triples_covered_by_interval_unions':covered_triples,
        'scope':'All positive x1<t<u<M with M<=12680; exact rational arithmetic; no completeness assumption on the exploratory matrix enumeration.'
    }


if __name__=='__main__':
    path=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('pns4_lower12681_certificate.json')
    result=verify(json.loads(path.read_text()))
    print(json.dumps(result,ensure_ascii=False,indent=2))
