from functools import lru_cache
from itertools import combinations, permutations
from collections import Counter
from fractions import Fraction
import json
from pathlib import Path
HERE=Path(__file__).resolve().parent

def canon_parent(parent):
    """Canonical parenthesis forest string; -1 denotes no parent."""
    n=len(parent); children=[[] for _ in range(n+1)]
    for i,p in enumerate(parent): children[p if p>=0 else n].append(i)
    def tree(v): return '('+''.join(sorted(tree(c) for c in children[v]))+')'
    return ''.join(sorted(tree(r) for r in children[n]))

@lru_cache(None)
def parent_of(s):
    p=[]; stack=[]
    for a in s:
        if a=='(': p.append(stack[-1] if stack else -1); stack.append(len(p)-1)
        else: stack.pop()
    assert not stack
    return tuple(p)

@lru_cache(None)
def forests(n):
    # Every nonempty forest has a leaf. Inserting one leaf generates ALL types.
    if n==0: return ('',)
    ans=set()
    for s in forests(n-1):
        p=parent_of(s)
        for i in range(-1,n-1): ans.add(canon_parent(p+(i,)))
    return tuple(sorted(ans))

@lru_cache(None)
def ancestors(p):
    out=[]
    for v in range(len(p)):
        a=[]; u=p[v]
        while u>=0:
            assert u not in a and u!=v
            a.append(u); u=p[u]
        out.append(tuple(a))
    return tuple(out)

def induced(p,vertices):
    # Direct ancestral-order restriction, not iterative node deletion.
    idx={v:i for i,v in enumerate(vertices)}
    aa=ancestors(p)
    return canon_parent(tuple(next((idx[a] for a in aa[v] if a in idx),-1) for v in vertices))

@lru_cache(None)
def subtypes(s,k):
    p=parent_of(s)
    return frozenset(induced(p,c) for c in combinations(range(len(p)),k))

def emb(a,b): return a in subtypes(b,len(a)//2)

FIRST={'chain':'((()))','fork':'(()())','edge+isolated':'(())()','antichain':'()()()'}

def kind_avoids(s,kind):
    p=parent_of(s); aa=ancestors(p); nonleaf=set(p)-{-1}
    if kind=='chain':return all(len(a)<=1 for a in aa)
    if kind=='fork':return all(p.count(i)<=1 for i in range(len(p)))
    if kind=='antichain':return len(p)-len(nonleaf)<=2
    if kind=='edge+isolated':
        return all(i==j or i in aa[j] or j in aa[i] for i in nonleaf for j in range(len(p)))
    raise AssertionError(kind)

def search():
    counts=[len(forests(n)) for n in range(12)]
    assert counts==[1,1,2,4,9,20,48,115,286,719,1842,4766]
    assert set(FIRST.values())==set(forests(3))
    print('Forest counts:',counts)
    rows={}; maxima=[]
    for kind,a in FIRST.items():
        domains={n:[s for s in forests(n) if kind_avoids(s,kind)] for n in range(4,12)}
        # Check all four hereditary classifications against all induced triples.
        assert all(kind_avoids(s,kind)==(not emb(a,s)) for n in range(4,12) for s in forests(n))
        current=[(a,)]; sizes=[1]; end=[]
        for n in range(4,12):
            current=[q+(s,) for q in current for s in domains[n] if all(not emb(b,s) for b in q)]
            sizes.append(len(current))
            if n==10: end=current[:]
        assert not current
        maxima.extend(end)
        rows[kind]={'counts':sizes,'domains':[len(domains[n]) for n in range(4,12)]}
        print(kind, rows[kind])
    assert len(maxima)==20
    print('All relaxed extremal sequences:',len(maxima))
    for i,q in enumerate(maxima,1):print(i,' '.join(q))
    return rows,maxima

P=(0,3,4,0,10,9,8,0,4,4,0,0,8,0,0,0,0,0,0)
p=tuple(x-1 for x in P)
def windows(p):return tuple(induced(p,tuple(range(i-1,2*i))) for i in range(2,10))

def verify_witness(p):
    assert len(p)==19
    ancestors(p)
    q=windows(p)
    assert [len(s)//2 for s in q]==list(range(3,11))
    assert all(not emb(a,b) for a,b in combinations(q,2))
    return q

def restrict(p,vs):
    aa=ancestors(p); idx={v:i for i,v in enumerate(vs)}
    return tuple(next((idx[a] for a in aa[v] if a in idx),-1) for v in vs)

def extend(p):
    n=len(p)
    for par in range(-1,n):
        kids=[i for i,x in enumerate(p) if x==par]
        for bits in range(1<<len(kids)):
            q=list(p)+[par]
            for j,k in enumerate(kids):
                if bits>>j&1:q[k]=n
            yield tuple(q)

@lru_cache(None)
def next_windows(p,target):
    overlap=restrict(p,tuple(range(1,len(p))))
    if canon_parent(overlap) not in subtypes(target,len(overlap)):return ()
    mid=subtypes(target,len(overlap)+1)
    out=[]
    for q in extend(overlap):
        if canon_parent(q) not in mid:continue
        for r in extend(q):
            if canon_parent(r)==target:out.append(r)
    assert len(set(out))==len(out)
    return tuple(out)

def initial(s):
    p=parent_of(s);n=len(p)
    out=set()
    for perm in permutations(range(n)):
        q=[-1]*n
        for j,x in enumerate(p):q[perm[j]]=perm[x] if x>=0 else -1
        out.add(tuple(q))
    return sorted(out)

# Completion of positive and negative comparisons on all active/forgotten labels.
# Index labels 2..2i by 0..2i-2.  p(v) = closest ancestor.
def add_constraints(pos,neg,w,i):
    offset=i-2;n=2*i-1
    p=list(pos)+[0]*(n-len(pos));m=list(neg)+[0]*(n-len(neg))
    aa=ancestors(w)
    mask=((1<<len(w))-1)<<offset
    for v,a in enumerate(aa):
        vv=v+offset;yes=sum(1<<(x+offset) for x in a)
        p[vv]|=yes;m[vv]|=mask^yes
    return tuple(p),tuple(m)

@lru_cache(None)
def complete(pos,neg):
    n=len(pos);a=list(pos)
    # least transitive extension of required ancestor relation
    for k in range(n):
        for v in range(n):
            if a[v]>>k&1:a[v]|=a[k]
    if any((a[v] & (neg[v]|(1<<v))) for v in range(n)):return None
    # all ancestors of each v must form a chain; branch if an orientation not forced.
    for v in range(n):
        aa=[i for i in range(n) if a[v]>>i&1]
        for x,y in combinations(aa,2):
            if (a[x]>>y&1) or (a[y]>>x&1):continue
            for child,par in ((x,y),(y,x)):
                if neg[child]>>par&1:continue
                b=a[:];b[child]|=1<<par
                r=complete(tuple(b),neg)
                if r is not None:return r
            return None
    return tuple(max((i for i in range(n) if a[v]>>i&1),key=lambda i:a[i].bit_count(),default=-1) for v in range(n))

def circle_coordinates(p):
    """Realize any labeled forest by strictly nested/disjoint rational circles."""
    n=len(p);coords=[None]*n
    def place(v,x,r):
        coords[v]=(x,r)
        kids=[i for i,a in enumerate(p) if a==v];d=len(kids)
        for j,u in enumerate(kids,1):
            place(u,x+r*Fraction(2*j-d-1,2*(d+1)),r/Fraction(4*(d+1)))
    for j,v in enumerate(i for i,a in enumerate(p) if a==-1):
        place(v,Fraction(4*j),Fraction(1))
    aa=ancestors(p)
    for i,j in combinations(range(n),2):
        x,r=coords[i]; y,s=coords[j];dist=abs(x-y)
        if i in aa[j]: assert dist+s<r
        elif j in aa[i]: assert dist+r<s
        else: assert dist>r+s
    return [{'label':i+1,'x':str(x),'y':'0','radius':str(r)} for i,(x,r) in enumerate(coords)]

def classify_overlap(maxima):
    table=[]
    for seq in maxima:
        cur={p:1 for p in initial(seq[0])}
        counts=[sum(cur.values())];states=[len(cur)]
        for target in seq[1:]:
            nxt=Counter()
            for p,c in cur.items():
                for w in next_windows(p,target): nxt[w]+=c
            cur=nxt;counts.append(sum(cur.values()));states.append(len(cur))
        table.append({'compatible_paths':counts,'current_states':states})
    for i,row in enumerate(table,1): print('Overlap',i,row['compatible_paths'], 'states',row['current_states'])
    viable=[i for i,row in enumerate(table) if row['compatible_paths'][-1]]
    assert viable==[3]
    seq=maxima[viable[0]]
    certs=[]
    def visit(path,pos,neg):
        i=len(path)+1
        if i==9:
            g=complete(pos,neg)
            assert g is not None, 'a locally consistent path has no global witness'
            full=(-1,)+tuple(x+1 if x>=0 else -1 for x in g)+(-1,)
            # Verify every exact labeled window independently from the completion.
            assert all(restrict(full,tuple(range(j-1,2*j)))==w for j,w in enumerate(path,2))
            assert verify_witness(full)==seq
            circle_coordinates(full)
            certs.append({'window_parents_zero_based':path,'global_parent_1based':[x+1 for x in full]})
            return
        for w in next_windows(path[-1],seq[i-1]):
            p,m=add_constraints(pos,neg,w,i+1)
            visit(path+(w,),p,m)
    for w in initial(seq[0]):
        p,m=add_constraints((),(),w,2)
        visit((w,),p,m)
    assert len(certs)==table[viable[0]]['compatible_paths'][-1]==240
    assert len({tuple(c['window_parents_zero_based']) for c in certs})==240
    print('Overlap classification: exactly 1 of 20 abstract types is realizable.')
    print('All 240 locally consistent labeled window systems have checked global forest witnesses.')
    return table,certs

if __name__=='__main__':
    q=verify_witness(p)
    print('Round 1 witness:',q,'all 28 pairs PASS')
    rows,maxima=search()
    assert q in maxima
    overlap,certs=classify_overlap(maxima)
    (HERE/'circle2_R2_certificates.json').write_text(json.dumps({'upper':rows,'abstract_maxima':maxima,'overlap':overlap,'witness_parent_1based':P,'witness_windows':q,'witness_rational_circles':circle_coordinates(p),'labeled_window_witnesses':certs},indent=2),encoding='utf-8')
    print('Rational-circle geometry checked for the original witness and all 240 global witnesses.')
    print('PASS: B_2=19; T_2=20; unique extremal window shape sequence; 240 labeled window systems')
