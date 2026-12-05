from functools import lru_cache
from fractions import Fraction
import json
from pathlib import Path

# Independent recurrence in the symmetric splitting variable r.
# f[z] counts internal vertices, rather than the full node count in the prior code.
def min_core_grid(k, zmax):
    q=1<<k
    f=[None]*(zmax+1); pairs=[None]*(zmax+1); f[0]=0
    for z in range(q//2,zmax+1):
        mid=z-q//2
        best=None
        for r in range(min(mid,q//2-1)+1):
            a,b=mid-r,mid+r
            assert 0<=a<=b<z and a+b==2*z-q and b-a<q
            if f[a] is None or f[b] is None: continue
            w=1+f[a]+f[b]
            if best is None or w<best:
                best=w; pairs[z]=(a,b)
        f[z]=best
    return f,pairs

def certificate(k):
    q=1<<k; target=3*q+1
    f,pairs=min_core_grid(k,target)
    assert f[target] is not None
    dag={}
    def add(z):
        if z==0 or z in dag:return
        a,b=pairs[z]; dag[z]=(a,b); add(a);add(b)
    add(target)
    # Independent arithmetic and size evaluation of actual expression (sharing counts twice).
    @lru_cache(None)
    def evaluate(z):
        if z==0:return Fraction(0),0
        a,b=dag[z]
        x,s=evaluate(a);y,t=evaluate(b)
        assert abs(x-y)<1
        v=(x+y+1)/2
        assert v==Fraction(z,q)
        return v,1+s+t
    val,size=evaluate(target)
    assert size==f[target]
    return {'k':k,'q':q,'target':target,'core_size':size,'full_size':2*size+1,
            'dag':{str(z):list(pair) for z,pair in sorted(dag.items())}}

certs={k:certificate(k) for k in range(7,11)}
assert [certs[k]['full_size'] for k in certs]==[129,131,135,141]
print('Exact independent grid minima and legal witness DAGs:')
for c in certs.values(): print(c['k'],c['target'],c['core_size'],c['full_size'],len(c['dag']))
Path(__file__).with_name('fusible3_R2_grid_certificates.json').write_text(json.dumps(list(certs.values()),indent=2)+'\n')

# Each generic row family has size S+a+b, and 1<=a<=b.
# Compute count independently by running all rows, and check the closed form.
def row_count(t,S,a):
    assert a>=1 and t>=S+2*a
    first=t-S-2*a+1
    start=t; prev=None
    for r in range(a,0,-1):
        b=t-S-r
        ell=b-r+1
        assert b>=r and S+r+b==t
        if prev is not None:assert ell==2*prev+2
        t+=ell;prev=ell
    assert t-start==(first+2)*((1<<a)-1)-2*a
    return t

# Audit the four stages of the supplied 140 candidate: S=full size+8.
t=141
print('Supplied tree(140) schedule:')
for k,a in [(7,2),(8,3),(9,12),(10,8187)]:
    old=t;t=row_count(t,certs[k]['full_size']+8,a)
    print(k,a,old if old.bit_length()<50 else 'large', 'next bits',t.bit_length())
assert t==(1<<8189)+146
assert t >= (1<<6146)+4*6146+8

# Improved prefix: degrees 6,5,4,4; in degree 4 stages 3 then 2 such vertices.
t=7
prefix=[]
prefix.append(('degree6_star',1));t+=1
for name,S,a in [('degree5_spider',4,2),('three_degree4_chain',9,2),('two_degree4_chain',6,6)]:
    old=t;t=row_count(t,S,a);prefix.append((name,t-old))
assert prefix==[('degree6_star',1),('degree5_spider',5),('three_degree4_chain',5),('two_degree4_chain',177)]
assert t==195
print('New tree(6) prefix:',prefix,'next budget',t)
# Start at k=7,8. New single marker wrapper size=core size+4+a+b.
t=row_count(t,certs[7]['core_size']+4,63)
assert t >= certs[8]['core_size']+4+2*1540
print('after k=7, bits',t.bit_length())
t=row_count(t,certs[8]['core_size']+4,1540)
e9=3*(1<<9)+2
assert t >= (1<<e9)+4*e9+8
print('after k=8, bits',t.bit_length(), 'next required bits',((1<<e9)+4*e9+8).bit_length())
# Symbolic inequalities for the general step are proved in the text.
for e in range(4,25):
    C=1<<e; Cnext=C*C//4; enext=2*e-2
    assert C*C-1>=Cnext+4*enext+8
print('All finite arithmetic and witness checks passed.')

# Independent graph-level check of all 188 prefix trees (not used in the theorem).
# Root a source at a maximum-degree vertex. Under an unrooted topological embedding
# its image must be one of the target vertices of at least this degree. For each
# such vertex test root-preserving inf embedding by matching child branches.
def tr(*children): return tuple(sorted(children))
@lru_cache(None)
def rooted_any(s,t):
    return rooted_fixed(s,t) or any(rooted_any(s,c) for c in t)
@lru_cache(None)
def rooted_fixed(s,t):
    if len(s)>len(t):return False
    # Enumerate all injective branch matches; arbitrary root movement below the root.
    opts=[tuple(j for j,c in enumerate(t) if rooted_any(a,c)) for a in s]
    opts.sort(key=len)
    def match(i,used):
        if i==len(opts):return True
        return any(not (used>>j)&1 and match(i+1,used|(1<<j)) for j in opts[i])
    return match(0,0)
def make_graph(d,j,a,b):
    # j=1: spider center of degree d; j>=2: chain of degree-four centers.
    g=[[] for _ in range(j)]
    def edge(u,v):g[u].append(v);g[v].append(u)
    def arm(u,L):
        for _ in range(L):
            v=len(g);g.append([]);edge(u,v);u=v
    for i in range(j-1):edge(i,i+1)
    if j==1:
        arm(0,a);arm(0,b)
        for _ in range(d-2):arm(0,1)
    else:
        arm(0,a);arm(0,b);arm(0,1)
        for i in range(1,j):
            for _ in range(3 if i==j-1 else 2):arm(i,1)
    return g

def root_graph(g,r,p=-1):return tr(*(root_graph(g,c,r) for c in g[r] if c!=p))

def graph_rows(t,S,A,d,j):
    result=[]
    for a in range(A,0,-1):
        u=t
        for b in range(u-S-a,a-1,-1):
            g=make_graph(d,j,a,b)
            assert len(g)==S+a+b<=t
            result.append(g);t+=1
    return result,t

G=[make_graph(6,1,1,1)]
t=8
for S,A,d,j in [(4,2,5,1),(9,2,4,3),(6,6,4,2)]:
    new,t=graph_rows(t,S,A,d,j);G.extend(new)
assert len(G)==188 and t==195
roots=[root_graph(g,0) for g in G]
maxdeg=[max(map(len,g)) for g in G]
# Source root is a max-degree marker by construction.
assert all(len(g[0])==m for g,m in zip(G,maxdeg))
targets=[[(len(adj),root_graph(g,r)) for r,adj in enumerate(g) if len(adj)>=4] for g in G]
checks=0
for i,g in enumerate(G):
    for j in range(i+1,len(G)):
        if len(g)<=len(G[j]):
            assert not any(d>=maxdeg[i] and rooted_fixed(roots[i],T) for d,T in targets[j]),(i,j)
        checks+=1
print('Independent unrooted topological nonembedding checks of prefix:',checks)
