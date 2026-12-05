from itertools import product
from math import prod

primes = (2,3,5)
def value(v): return prod(p**e for p,e in zip(primes,v))
def le(v,w): return all(a<=b for a,b in zip(v,w))
def add(v,w): return tuple(a+b for a,b in zip(v,w))

S0=(3,1,1)
old_prefix=[(3,1,1),(6,0,2),(5,0,4),(4,0,8),(3,0,16)]
new_prefix=[(3,1,1),(6,0,2),(12,0,1),(5,0,5),(4,0,10),(3,0,20)]
def check_prefix(xs):
    S=S0; prev=[]; last=5
    for v in xs:
        assert value(v)>last and le(v,S) and all(not le(w,v) for w in prev)
        S=add(S,v);prev.append(v);last=value(v)
    return S
assert check_prefix(old_prefix)==(24,2,32)
assert check_prefix(new_prefix)==(36,2,40)
# Recompute previous proof's finite first phase, symbolically compare consecutive ratios.
S=check_prefix(old_prefix); prev=old_prefix[:]
assert 9*5**16>2 and 3**2>5
for j in range(32):
    v=(2,2**(j+1),32-j)
    assert le(v,S) and all(not le(w,v) for w in prev)
    S=add(S,v);prev.append(v)
assert S==(88,2**33,560)
print('Original finite prefix and phase I: PASS')

head=[(2,2,40),(2,1,41),(2,0,42),(2,5,39)]
assert check_prefix(new_prefix+head)==(44,10,202)
S=check_prefix(new_prefix+head[:3]); prev=new_prefix+head[:3]
assert S==(42,5,163)
assert 3**5>5**3 and 3**5>5
for j in range(39):
    v=(2,5*2**j,39-j)
    assert le(v,S) and all(not le(w,v) for w in prev)
    if j: assert v[1]-prev[-1][1]>=5 and v[2]==prev[-1][2]-1
    S=add(S,v);prev.append(v)
B=5*2**39; G=943; M=G*(G+3)//2
D=(G+1)*B+G*(G-1)+B*(B-1)//2
P=119+G+B
Q=D*(D+3)//2; R=P*(P+3)//2
assert S==(120,B,G)
assert B==320*2**33 and M==446039
assert M-1>=2*G-1 and Q-1>=2*D and R>=2*(P+1)
print('New prefix and all 42 phase-I exponent vectors: PASS')
print('B=',B,'G=',G,'M=',M,'D=',D,'P=',P,'Q=',Q,'R=',R)

# Independent small instances of the general two-wing construction.
# (growth prime, fuel prime, increment in fuel, include zero at end of each wing)
checks=0
for pg,pf,d,zero in [(5,3,2,False),(3,5,1,False),(2,3,1,True)]:
    for g,f in product(range(3,8),range(3,8)):
        sg,sf=g,f; rows=[]; last=0
        rrange=range(g+int(zero))
        for j in rrange:
            v=(g-j,f+d*j); n=pg**v[0]*pf**v[1]
            assert v[0]<=sg and v[1]<=sf and n>last and all(not le(w,v) for w in rows)
            sg+=v[0];sf+=v[1];rows.append(v);last=n
        assert sg==g*(g+3)//2
        m=sg
        # Keep examples small: the largest exponent here is < 3000.
        for j in range(f-1+int(zero)):
            v=(m*2**j,f-1-j); n=pg**v[0]*pf**v[1]
            assert v[0]<=sg and v[1]<=sf and n>last and all(not le(w,v) for w in rows)
            sg+=v[0];sf+=v[1];rows.append(v);last=n
        assert sg==m*2**(f-1+int(zero))
        checks+=1
print('Generic exact small two-wing instances:',checks,'PASS')

# Independently evaluate the analytical first/second plane envelope for each
# feasible first element and every ordered pair of distinct canonical labels.
# No enumeration of legal huge sequences; the envelope is proved in the text.
max_total=0; cases=0; by_first=[0,0,0]
for e in product(*(range(x+1) for x in S0)):
    if value(e)<=5: continue
    s=add(S0,e)
    labels=[(i,h) for i in range(3) for h in range(e[i])]
    for i,h in labels:
        floor=tuple(e[k] if k<i else 0 for k in range(3))
        p,q=[k for k in range(3) if k!=i]
        cap1=(s[p]-floor[p])+(s[q]-floor[q])
        cap=[0]*3
        cap[i]=s[i]+h*(1+cap1)
        for j,k in [(p,q),(q,p)]:
            cap[j]=(s[j]+sum(range(floor[j],s[j]+1)))*2**(s[k]-floor[k])
        for j,l in labels:
            if (j,l)==(i,h):continue
            v=cap[:]
            if i==1 and j==2:
                # zero-5-exponent bound (lemma in proof)
                v[0]=min(v[0],2*(s[0]+sum(range(e[0],s[0]+1))))
            cap2=sum(v[k]-(e[k] if k<j else 0) for k in range(3) if k!=j)
            total=1+(1+cap1)+(1+cap2)
            assert total<=54
            by_first[i]=max(by_first[i],total); max_total=max(max_total,total);cases+=1
assert by_first==[47,54,54] and max_total==54
print('First/second canonical plane analytic envelope:',cases,'cases PASS; maxima',by_first)
T=54+1+5*2**54
assert T==90071992547409975 and T+10<2**57
# The later comparisons are symbolic: F(x) < 2^(x+3) for x>=1;
# monotonicity, not expansion, proves 5+F^3(54)<2^(2^(2^57)).
for x in range(1,100):assert x+1+5*2**x<2**(x+3)
print('Final upper-bound finite constants: PASS; F(54)=',T)
print('Huge phases and full upper bound proved symbolically, not enumerated.')

# FINAL stronger lower bound: start with canonical c=0 and b=0 planes.
# Re-check all small entries, and then ratios/antichain/budgets symbolically
# for the 45 steps whose actual integer magnitudes become too large.
start=[(3,1,1),(6,2,0),(5,4,0),(4,8,0),(3,14,0),(24,1,0)]
assert check_prefix(start)==(48,31,2)
head=[(48,0,2),(51,0,1),(54,0,0)]
S=check_prefix(start+head);prev=start+head[:]
assert S==(201,31,5) and 5**5>2**7
for j in range(45):
    v=(47-j,0,5*2**j)
    assert le(v,S) and all(not le(w,v) for w in prev)
    if j:assert v[0]==prev[-1][0]-1 and v[2]-prev[-1][2]>=5
    S=add(S,v);prev.append(v)
F=5*2**45
assert S==(1326,31,F) and len(prev)==54 and F>2**47
G=31; M=G*(G+3)//2
K=(G+2)*F+G*(G+1)//2+F*(F-1)//2
assert M==527 and K>=3 and M>=2*(G+1)
# Symbolic continuation, valid for arbitrary G>=3 and F>=d, is proved in text.
# Three phases: B=527*2^F, C=(K*(K+3)/2)*2^B,
# D=(K+2)*B+K*(K+1)+B*(B-1)/2.  Do not expand B,C,D.
print('Final 54-element prelude: PASS; S=',S, 'M=',M, 'K=',K)

# FINAL stronger upper: additive contributions and doubling counts from up to
# three canonical planes, even when their later uses are interleaved.
def arith_sum(a,b):
    assert 0<=a<=b
    return (a+b)*(b-a+1)//2

def ceil_log2(n):
    assert n>0
    return (n-1).bit_length()

count2=count3=0; cap2max=cap3max=0; max_scaled=0; big_cases=0
for e in product(*(range(x+1) for x in S0)):
    if value(e)<=5:continue
    s=add(S0,e)
    labels=[(i,h) for i in range(3) for h in range(e[i])]
    def info(i,h,W):
        L=[e[k] if k<i else 0 for k in range(3)]
        n=1+sum(W[k]-L[k] for k in range(3) if k!=i)
        A=[];d=[]
        for k in range(3):
            if k==i:A.append(h*n);d.append(0)
            else:
                m=3-i-k
                A.append(arith_sum(L[k],W[k]));d.append(W[m]-L[m])
        return n,A,d
    for i,h in labels:
        n1,A1,d1=info(i,h,s)
        U=[(s[k]+A1[k])*2**d1[k] for k in range(3)]
        for j,l in labels:
            if (j,l)==(i,h):continue
            W=U[:];W[j]=l
            if i==1 and j==2:
                W[0]=min(W[0],2*(s[0]+arith_sum(e[0],s[0])))
            n2,A2,d2=info(j,l,W)
            assert 1+n1+n2<=54
            cap2max=max(cap2max,1+n1+n2);count2+=1
            S=[(s[k]+A1[k]+A2[k])*2**(d1[k]+d2[k]) for k in range(3)]
            for r,t in labels:
                if (r,t) in [(i,h),(j,l)]:continue
                n3,A3,d3=info(r,t,S)
                cap=1+n1+n2+n3
                assert cap<=F+95
                cap3max=max(cap3max,cap);count3+=1
                C=[s[k]+A1[k]+A2[k]+A3[k] for k in range(3)]
                E=[d1[k]+d2[k]+d3[k] for k in range(3)]
                # For each component, either <=2^(F-2), or its coefficient
                # relative to 2^F is an actual small integer <=6600.
                big=[]
                for c,d in zip(C,E):
                    if c==0 or d+ceil_log2(c)<=F-2:continue
                    assert 0<=d-F<=3
                    scaled=c*2**(d-F)
                    assert scaled<=6600
                    big.append(scaled)
                assert len(big)<=1
                if big:big_cases+=1;max_scaled=max(max_scaled,*big)
assert (count2,count3,cap2max,cap3max,big_cases,max_scaled)==(86,156,54,F+95,6,6600)
print('Final canonical-label analysis: PASS')
print('  ordered pairs/triples:',count2,count3)
print('  capacities (including first element):',cap2max,cap3max)
print('  dominant-coordinate cases:',big_cases,'maximum coefficient:',max_scaled)
print('  total budget before fourth plane < 6601 * 2^F')
print('  final upper < 2^(6602*2^F); final lower > 2^(527*2^F)')
