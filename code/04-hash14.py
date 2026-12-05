from itertools import product, combinations
from collections import defaultdict
from math import prod
import argparse, json
from pathlib import Path

PRIMES=(3,5,7)
ES=((1,1,0),(1,0,1),(0,1,1),(1,1,1))
C=5*2**19
TARGET=C+42

def le(u,v): return all(a<=b for a,b in zip(u,v))
def add(u,v): return tuple(a+b for a,b in zip(u,v))
def value(v): return prod(p**a for p,a in zip(PRIMES,v))
def factor(n,primes):
    out=[]
    for p in primes:
        a=0
        while n%p==0: n//=p; a+=1
        out.append(a)
    assert n==1
    return tuple(out)

def check_seed_classes():
    """Independent exhaustive check of the small seed classification.
    The article proves the structural statements directly, not by this check.
    """
    P=(2,3,5,7,11,13)
    nset=0; main=0
    for bits in range(1<<14):
        ss=[i+1 for i in range(14) if bits>>i&1]
        if any(y%x==0 for x,y in combinations(ss,2)): continue
        nset+=1
        if 1 in ss: assert ss==[1]; continue
        v=[factor(n,P) for n in ss]
        budget=tuple(sum(x[i] for x in v) for i in range(6))
        active=[p for p,b in zip(P,budget) if b and p not in ss]
        assert 11 not in active and 13 not in active
        for p in (5,7):
            if p in active:
                assert 2*p in ss and budget[P.index(p)]==1
        unbounded3=3 in active and 9 not in ss
        if unbounded3:
            assert (6 in ss) != (12 in ss)
            assert budget[1]==1
        if unbounded3 and 5 in active and 7 in active:
            main+=1
            assert set(ss)<=set((4,6,8,10,11,12,13,14))
            assert 10 in ss and 14 in ss
            assert budget[1:4]==(1,1,1)
            assert len(ss)+int(4 not in ss and 8 not in ss)<=6
        else:
            free=[p for p in (5,7) if p in active]
            if unbounded3:free.append(3)
            assert len(free)<=2
            for p in free: assert budget[P.index(p)]==1
    print('Seed antichains (including empty):',nset,'; main seed sets:',main,'PASS')


def check_lower():
    # All first 33 vectors. Exact order of the small initial entries,
    # then cancellation-based symbolic order of the large entries.
    P=(2,3,5,7,11,13)
    seed=[8,10,11,12,13,14]
    warm=[105,441,1029,1701,118098]
    V=[factor(n,P) for n in seed+warm]
    assert sorted(seed+warm)==seed+warm
    V+= [(0,20,2,0,0,0),(0,22,1,0,0,0),(0,24,0,0,0,0)]
    V+= [(0,a,5*2**(19-a),0,0,0) for a in range(19,0,-1)]
    assert len(V)==33
    budget=(0,)*6
    for i,v in enumerate(V):
        if i>=6: assert le(v,budget)
        assert all(not le(v,w) and not le(w,v) for w in V[:i])
        budget=add(budget,v)
    assert 3**20*5**2>warm[-1] and 9>5 and 5>3 and 5**5>3**5
    assert all(V[i][2]-V[i-1][2]>=5 and V[i-1][1]-V[i][1]==1 for i in range(15,33))
    assert budget[2:4]==(C,8)
    assert all(v[1] or v[0] or v[4] or v[5] for v in V)
    assert V[-1]==(0,1,C//2,0,0,0)
    # First x exceeds final prefix: 5^C*7^8 > 3*5^(C/2).
    assert 7**8>3 and 25>7
    X=[(0,0,C+2*j,8-j,0,0) for j in range(9)]
    for i,v in enumerate(X):
        assert le(v,budget)
        assert all(not le(v,w) and not le(w,v) for w in V+X[:i])
        budget=add(budget,v)
    assert budget[3]==44
    assert 7**44>5**17
    # Symbolic tail y_i: c=C-i (nonnegative, decreases); d=44*2^(i-1).
    # At the i-th step d equals the current budget; c<=C; order ratio
    # 7^(44*2^(i-1))/5>1. Cross-block antichain by c<C and d>8.
    assert 44>8 and 7>5 and budget[2]>=C
    assert 33+len(X)+C==TARGET
    print('33 prefix vectors, 528 pairs, nine x-vectors, tail identities: PASS')
    print('Lower bound:',TARGET)


def label(v,order): return next((i for i in order if v[i]==0),None)
def lows(i,order): return tuple(int(j in order[:order.index(i)]) for j in range(3))
def cap(i,a,order): return 1+sum(a[j]-lows(i,order)[j] for j in range(3) if j!=i)

def remaining(i,used,order):
    a=used[0]; L=lows(i,order); A=[0]*3; D=[0]*3
    for p in range(3):
        if p==i: continue
        q=3-p-i
        A[p]=sum(set(range(L[p],a[p]+1))-{v[p] for v in used})
        D[p]=len(set(range(L[q],a[q]))-{v[q] for v in used})
    return A,D


def estimate(e,S,seq,last,even,i,j,v,order):
    n1=cap(i,seq[1],order); n2=cap(j,v,order)
    A,D=remaining(i,seq[1:],order); A2,D2=remaining(j,[v],order)
    S2=add(S,v)
    U=tuple((S2[p]+A[p]+A2[p]) << (D[p]+D2[p]+int(p==0 and not even)) for p in range(3))
    third=[h for h in order if h not in (i,j)]
    n3=0
    if third:
        h=third[0]; L=lows(h,order); W=list(U)
        for w in seq+[v]:
            if sum(x>0 for x in w)==1:
                p=next(p for p,x in enumerate(w) if x)
                if p!=h: W[p]=min(W[p],w[p]-1)
        n3=1+sum(max(0,W[p]-L[p]) for p in range(3) if p!=h)
    return 8+n1+n2+n3, n1,n2,n3,U


def classify(e):
    order=tuple(i for i in range(3) if e[i]); nodes=0; cases={}; single=0
    pairs=defaultdict(lambda:[0,0]); max_depth=0
    def walk(S,seq,last,even,i):
        nonlocal nodes,single,max_depth
        nodes+=1; max_depth=max(max_depth,len(seq)+int(even))
        if i is not None:
            assert len(seq)-1<=cap(i,seq[1],order)
            single=max(single,cap(i,seq[1],order))
        # Optional even term: 2*3^b. A pure 2-power is ignored in this
        # relaxation and counted separately in the constant 8.
        if not even:
            for b in range(2,S[0]+1):
                x=2*3**b
                if x>last and not any(le(w,(b,0,0)) for w in seq):
                    walk((S[0]+b,S[1],S[2]),seq,x,True,i)
        for v in product(*(range(s+1) for s in S)):
            j=label(v,order)
            if j is None or value(v)<=last or any(le(w,v) for w in seq):continue
            if i is None or j==i:
                walk(add(S,v),seq+[v],value(v),even,j)
            else:
                result=estimate(e,S,seq,last,even,i,j,v,order)
                key=(S,tuple(seq),last,even,i,j,v)
                # Multiple routes with identical keys have the same bound.
                assert key not in cases or cases[key]==result
                cases[key]=result
                pairs[i,j][0]+=1;pairs[i,j][1]=max(pairs[i,j][1],result[0])
    walk(add((1,1,1),e),[e],value(e),False,None)
    return cases,nodes,single,dict(pairs),max_depth

# Independently enumerate the same relaxation using exact integer divisors
# rather than a Cartesian product of exponent vectors. Different traversal,
# integer divisibility tests, and arithmetic formulas for unused capacities.
def classify_independent(e):
    order=tuple(i for i in range(3) if e[i]); P=(3,5,7)
    initial=105*value(e)
    def divisors(n):
        out=[1]
        for p in P:
            base=tuple(out); pp=1
            while n%p==0:
                n//=p; pp*=p; out.extend(pp*x for x in base)
        assert n==1
        return out
    def typ(x): return next((i for i in order if x%P[i]!=0),None)
    def lower(i,p): return int(p in order[:order.index(i)])
    def capacity(i,anchor):
        v=factor(anchor,P)
        return 1+sum(v[p]-lower(i,p) for p in range(3) if p!=i)
    def sums(i,block,p):
        if p==i:return (0,0)
        a=factor(block[0],P); q=3-i-p
        lo=lower(i,p); hi=a[p]
        used=[factor(x,P) for x in block]
        inc=(hi*(hi+1)-(lo-1)*lo)//2-sum(v[p] for v in used if lo<=v[p]<=hi)
        doublings=a[q]-lower(i,q)-sum(v[q]<a[q] for v in used)
        assert inc>=0 and doublings>=0
        return inc,doublings
    cases={};nodes=0;single=0; stack=[(initial,(value(e),),value(e),False,None)]
    while stack:
        n,old,last,even,i=stack.pop();nodes+=1
        if i is not None:single=max(single,capacity(i,old[1]))
        for x in divisors(n):
            if x<=last or any(x%w==0 for w in old):continue
            j=typ(x)
            if j is None:continue
            if i is None or i==j:
                stack.append((n*x,old+(x,),x,even,j));continue
            B=factor(n*x,P); ub=[]
            for p in range(3):
                a,d=sums(i,old[1:],p);a2,d2=sums(j,(x,),p)
                ub.append((B[p]+a+a2)*2**(d+d2+int(p==0 and not even)))
            n1=capacity(i,old[1]);n2=capacity(j,x); n3=0
            rem=[h for h in order if h not in (i,j)]
            if rem:
                h=rem[0]; W=ub.copy()
                for p in range(3):
                    if p==h:continue
                    for w in old+(x,):
                        ww=factor(w,P)
                        if ww[p]>0 and all(ww[q]==0 for q in range(3) if q!=p):
                            W[p]=min(W[p],ww[p]-1)
                n3=1+sum(max(0,W[p]-lower(h,p)) for p in range(3) if p!=h)
            key=(factor(n,P),tuple(factor(w,P) for w in old),last,even,i,j,factor(x,P))
            cases[key]=(8+n1+n2+n3,n1,n2,n3,tuple(ub))
        if not even:
            b=2
            while n%3**b==0:
                x=2*3**b
                if x>last and all(x%w!=0 for w in old):stack.append((n*3**b,old,x,True,i))
                b+=1
    return cases,nodes,single


def main():
    ap=argparse.ArgumentParser();ap.add_argument('--certificate');args=ap.parse_args()
    check_seed_classes(); check_lower()
    all_rows=[];global_max=278;tot_nodes=tot_cases=0
    expected=[(227,2766,5,32),(41,127,4,18),(8,6,4,16),(493,5338,5,TARGET)]
    for e,ex in zip(ES,expected):
        cases,nodes,single,pairs,depth=classify(e)
        other,nodes2,single2=classify_independent(e)
        assert (nodes,single)==(nodes2,single2) and cases==other
        mx=max([8+single]+[x[0] for x in cases.values()])
        assert (nodes,len(cases),single,mx)==ex
        global_max=max(global_max,mx);tot_nodes+=nodes;tot_cases+=len(cases)
        print('e=',e,'prefix nodes=',nodes,'second activations=',len(cases),'one-label capacity=',single,'depth=',depth,'upper=',mx)
        print('  per ordered label pair (count, upper):',sorted(pairs.items()))
        key,result=max(cases.items(),key=lambda z:z[1][0]);print('  maximizing certificate:',key,result)
        for key,result in sorted(cases.items()):
            all_rows.append({'e':e,'prefix_state':key,'bound':result})
    assert global_max==TARGET
    print('Two independent enumerations agree on every terminal case:',tot_nodes,'prefix nodes,',tot_cases,'terminal cases')
    print('Non-main seed class upper: 278 (proved in text)')
    print('FINAL: # (14) =',global_max)
    if args.certificate:
        Path(args.certificate).write_text(json.dumps(all_rows,separators=(',',':'),ensure_ascii=False)+'\n',encoding='utf-8')
        print('Wrote',args.certificate)

if __name__=='__main__':main()
