from functools import lru_cache
from itertools import permutations, combinations
import json
from pathlib import Path

L=()
def node(*cs): return tuple(sorted(cs))
@lru_cache(None)
def size(t): return 1+sum(map(size,t))
@lru_cache(None)
def path(n): return L if n==1 else (path(n-1),)
def star(n): return node(*([L]*n))
def y(s,a,b):
    t=node(path(a),path(b))
    for _ in range(s): t=(t,)
    return t
def d(a,b,c): return node(path(a),y(0,b,c))
def q(a,b,c,e): return node(y(0,a,b),y(0,c,e))

@lru_cache(None)
def emb(a,b):
    if size(a)>size(b): return False
    if a==b or not a: return True
    # Match immediate source branches into distinct target branches.
    if len(a)<=len(b):
        if len(a)==1:
            if any(emb(a[0],c) for c in b): return True
        elif len(a)==len(b)==2:
            if (emb(a[0],b[0]) and emb(a[1],b[1])) or (emb(a[0],b[1]) and emb(a[1],b[0])): return True
        elif any(all(emb(x,z) for x,z in zip(a,cs)) for cs in permutations(b,len(a))): return True
    return any(emb(a,c) for c in b)

@lru_cache(None)
def addleaf(t,cap):
    ans=set()
    if len(t)<cap: ans.add(node(*t,L))
    for i,c in enumerate(t):
        if i and c==t[i-1]: continue
        for cc in addleaf(c,cap): ans.add(node(*(t[:i]+(cc,)+t[i+1:])))
    return tuple(sorted(ans))

def domains(forbidden,cap,N):
    out={1:(L,) if not any(emb(f,L) for f in forbidden) else ()}
    for n in range(2,N+1):
        out[n]=tuple(sorted({t for a in out[n-1] for t in addleaf(a,cap) if not any(emb(f,t) for f in forbidden)}))
    return out

def code(t): return '('+''.join(map(code,t))+')'

def ids(mask):
    while mask:
        bit=mask&-mask
        yield bit.bit_length()-1
        mask-=bit

# Each variable is a size. Each unassigned variable carries all compatible
# values, and each assigned variable is marked -1. Count every completion.
def count_csp(ds, enumerate_all=False):
    ds=tuple(ds)
    if any(not d for d in ds): return 0,0,None
    n=len(ds)
    if not n: return 1,1,()
    full=tuple((1<<len(d))-1 for d in ds)
    @lru_cache(None)
    def allowed(i,k,j):
        t=ds[i][k]
        if i<j: return sum(1<<l for l,u in enumerate(ds[j]) if not emb(t,u))
        return sum(1<<l for l,u in enumerate(ds[j]) if not emb(u,t))
    calls=0
    @lru_cache(None)
    def solve(st):
        nonlocal calls
        calls+=1
        if any(m==0 for m in st): return 0,None
        act=[i for i,m in enumerate(st) if m!=-1]
        if not act: return 1,()
        i=min(act,key=lambda j:(st[j].bit_count(),-j))
        total=0; witness=None
        for k in ids(st[i]):
            new=list(st);new[i]=-1
            for j in act:
                if i!=j: new[j]&=allowed(i,k,j)
            if 0 in new: continue
            cnt,w=solve(tuple(new))
            total+=cnt
            if cnt and witness is None: witness=((i,k),)+w
        return total,witness
    cnt,w=solve(full)
    if enumerate_all:
        def walk(st):
            act=[i for i,m in enumerate(st) if m!=-1]
            if not act:
                yield ();return
            i=min(act,key=lambda j:(st[j].bit_count(),-j))
            for k in ids(st[i]):
                new=list(st);new[i]=-1
                for j in act:
                    if i!=j:new[j]&=allowed(i,k,j)
                new=tuple(new)
                if 0 in new or not solve(new)[0]:continue
                for tail in walk(new):yield ((i,k),)+tail
        ans=tuple(tuple(ds[i][k] for i,k in sorted(w)) for w in walk(full))
        assert len(set(ans))==len(ans)==cnt
        return cnt,calls,ans
    return cnt,calls,None if w is None else tuple(ds[i][k] for i,k in sorted(w))

# Independent direct injection check on small trees.
def parent_array(t):
    pa=[]
    def rec(u,p):
        i=len(pa);pa.append(p)
        for v in u:rec(v,i)
    rec(t,-1)
    return pa

def lca_table(pa):
    anc=[]
    for i in range(len(pa)):
        aa=set();j=i
        while j>=0:aa.add(j);j=pa[j]
        anc.append(aa)
    return [[max(anc[i]&anc[j]) for j in range(len(pa))] for i in range(len(pa))]

def brute(a,b):
    A=lca_table(parent_array(a));B=lca_table(parent_array(b))
    if len(A)>len(B): return False
    def extend(im,used):
        i=len(im)
        if i==len(A): return True
        for x in range(len(B)):
            if x in used: continue
            if all(B[x][im[j]]== (x if A[i][j]==i else im[A[i][j]]) for j in range(i)):
                if extend(im+[x],used|{x}):return True
        return False
    return extend([],set())

# Independent delete-leaf / compress-unary relation.
@lru_cache(None)
def minor1(t):
    ans=set()
    if len(t)==1:ans.add(t[0])
    for i,c in enumerate(t):
        if not c:ans.add(node(*(t[:i]+t[i+1:])))
        else:
            for v in minor1(c):ans.add(node(*(t[:i]+(v,)+t[i+1:])))
    return tuple(ans)
@lru_cache(None)
def minors(t,n):
    if size(t)<n:return frozenset()
    if size(t)==n:return frozenset([t])
    return frozenset(a for u in minor1(t) for a in minors(u,n))

def partitions(n,cap=None):
    if n==0:yield ();return
    if cap is None:cap=n
    for a in range(min(n,cap),0,-1):
        for p in partitions(n-a,a):yield (a,)+p

def part_emb(a,b): return len(a)<=len(b) and all(x<=z for x,z in zip(a,b))
def partitions_upper():
    states=[(p,) for p in partitions(4)]
    counts=[len(states)]
    for n in range(5,12):
        states=[s+(p,) for s in states for p in partitions(n) if all(not part_emb(a,p) for a in s)]
        counts.append(len(states))
    assert counts[-1]==0
    print('Partitions: aggregate counts weights 4..11:',counts,flush=True)

def audit_at_most():
    # Only a definition cross-check, not an upper-bound search for weak tree(3).
    # Explicitly expand the first three small Y blocks, then use the proved
    # row-count formula for the huge fourth block.
    seq=[star(3),d(1,1,1)]
    t=3
    for stem,x in [(3,1),(2,2),(1,5)]:
        assert 1+stem+2*x==t+3
        start=t
        for a in range(x,0,-1):
            bmax=t+2-stem-a
            assert bmax>=a
            for b in range(bmax,a-1,-1):
                seq.append(y(stem,a,b));t+=1
        assert t-start==3*(2**x-1)-2*x
    assert t==92 and len(seq)==91
    assert all(size(u)<=i+3 for i,u in enumerate(seq,1))
    assert all(not emb(a,b) for a,b in combinations(seq,2))
    x=47
    assert 1+2*x==t+3
    N=t+3*(2**x-1)-2*x
    M=2*N+2
    assert N==3*2**47-5 and M==3*2**48-8
    print('At-most definition cross-check: 91 actual prefix trees, all 4095 pairs valid;',flush=True)
    print('fourth block by proved row formula: next index =',N,'; total lower bound =',M,flush=True)


def run():
    small=domains((),8,6)
    assert [len(small[n]) for n in range(1,7)]==[1,1,2,4,9,20]
    trees=tuple(t for n in small for t in small[n])
    c=0
    for a in trees:
        for b in trees:
            if size(a)<=size(b):
                assert brute(a,b)==emb(a,b),(a,b)
                c+=1
    print('Direct injective LCA cross-check:',c,'pairs',flush=True)
    partitions_upper()
    first=star(3)
    specs=[('P5',path(5),6),('Y211',y(2,1,1),16),('Y112',y(1,1,2),11),('Y013',y(0,1,3),8),('D111',d(1,1,1),14),('Y022',y(0,2,2),15)]
    assert set(t for _,t,_ in specs)==set(domains((first,),2,5)[5])
    cert={}
    for name,F,m in specs:
        if name!='Y022':
            D=domains((first,F),2,m+4)
            print(name,'domain counts:',[len(D[i]) for i in range(6,m+5)],flush=True)
            cnt,states,_=count_csp([D[n] for n in range(6,m+5)])
            print(name,'refutation',m+1,'solutions',cnt,'states',states,flush=True);assert cnt==0
            cnt2,states2,w=count_csp([D[n] for n in range(6,m+4)],enumerate_all=name=='Y211')
            print(name,'max length',m,'solutions',cnt2,'states',states2,flush=True);assert cnt2>0
            if name=='Y211':
                optima=tuple((first,F)+u for u in w)
                for opt in optima:
                    assert [size(t) for t in opt]==list(range(4,20))
                    assert all(a not in minors(b,size(a)) for a,b in combinations(opt,2))
                w=w[0]
            seq=(first,F)+w
            assert [size(t) for t in seq]==list(range(4,m+4))
            assert all(not emb(a,b) for a,b in combinations(seq,2))
            cert[name]={'max':m,'number':cnt2,'witness':list(map(code,seq))}
            if name=='Y211':cert[name]['all_optima']=[list(map(code,u)) for u in optima]
        else:
            D=domains((first,F),2,6)
            assert len(D[6])==8
            counts=[]
            for p in D[6]:
                # Build actual tree domains; no reliance on a word encoding.
                def forks(t):return (len(t)==2)+sum(map(forks,t))
                mp={0:5,1:11,2:15}[forks(p)]
                DD=domains((first,F,p),2,mp+4)
                cnt,states,_=count_csp([DD[n] for n in range(7,mp+5)])
                assert cnt==0
                cnt2,states2,w=count_csp([DD[n] for n in range(7,mp+4)])
                assert cnt2>0
                seq=(first,F,p)+w
                assert [size(t) for t in seq]==list(range(4,mp+4))
                assert all(not emb(a,b) for a,b in combinations(seq,2))
                counts.append({'third':code(p),'max':mp,'number':cnt2,'witness':list(map(code,seq))})
                print(name,'third',code(p),'max',mp,'solutions',cnt2,'refutation states',states,'count states',states2,flush=True)
            cert[name]=counts
        emb.cache_clear();addleaf.cache_clear()
    # Explicit R1 length-16 construction, independent of solver witness.
    witness=[first,y(2,1,1),y(1,2,2),q(1,1,1,1),d(1,1,4),d(3,1,3),d(5,1,2),d(7,1,1),y(1,1,9),y(0,6,6),y(0,5,8),y(0,4,10),y(0,3,12),y(0,2,14),y(0,1,16),path(19)]
    assert [size(t) for t in witness]==list(range(4,20))
    assert all(not emb(a,b) for a,b in combinations(witness,2))
    print('E(4)=16. All optimal sequences:',cert['Y211']['number'],flush=True)
    print('All optimal sequences checked by independent deletion-compression closure:',len(optima)*120,'pairs (with repetitions)',flush=True)
    Path(__file__).with_name('FFF4_R2_certificates.json').write_text(json.dumps(cert,indent=2))
    audit_at_most()

if __name__=='__main__':run()
