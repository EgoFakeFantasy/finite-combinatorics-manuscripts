from itertools import product, combinations
from collections import Counter
from functools import lru_cache
from pathlib import Path
import json, sys

A = '123'
BASE = Path(__file__).resolve().parent
CERT = BASE / 'sqar4_R2_cover_certificates.json'

def sub(u, v):
    it = iter(v)
    return all(c in it for c in u)

def words(n):
    return [''.join(v) for k in range(1,n+1) for v in product(A, repeat=k)]

def normalize(e):
    # '*' is an empty alphabet star (epsilon). An adjacent literal or star
    # can be absorbed by a star whose alphabet contains all its symbols.
    e = [x for x in e if x != '*']
    while True:
        for k, (x, y) in enumerate(zip(e,e[1:])):
            if y.startswith('*') and set(x.lstrip('*')) <= set(y[1:]):
                del e[k]; break
            if x.startswith('*') and set(y.lstrip('*')) <= set(x[1:]):
                del e[k+1]; break
        else:
            return tuple(e)

def exprs(patterns):
    out = set()
    def walk(state, e):
        nexts = tuple(w[j] for w,j in zip(patterns,state))
        f = e + ('*'+''.join(sorted(set(A)-set(nexts))),)
        out.add(normalize(f))  # stop at this state (after arbitrary loops)
        for c in sorted(set(nexts)):
            nxt = tuple(i+(c==a) for i,a in zip(state,nexts))
            if all(i<len(w) for i,w in zip(nxt,patterns)):
                walk(nxt,f+(c,))
    walk((0,)*len(patterns),())
    return sorted(out)

def ty(e):
    return (sum(x.startswith('*') and len(x)==3 for x in e),
            sum(x.startswith('*') and len(x)==2 for x in e))

@lru_cache(None)
def close(e,m):
    for j,x in enumerate(e):
        if m>>j&1 and x.startswith('*'): m |= 1<<(j+1)
    return m

@lru_cache(None)
def nxt(e,m,c):
    new=0
    for j,x in enumerate(e):
        if m>>j&1:
            if x.startswith('*'):
                if c in x[1:]: new |= 1<<j
            elif c==x: new |= 1<<(j+1)
    return close(e,new)

@lru_cache(None)
def incl(e,f):
    end1=1<<len(e); end2=1<<len(f)
    todo=[(close(e,1),close(f,1))]; seen=set(todo)
    while todo:
        u,v=todo.pop()
        if u&end1 and not v&end2: return False
        for c in A:
            uu=nxt(e,u,c)
            if uu:
                vv=nxt(f,v,c); p=(uu,vv)
                if p not in seen: seen.add(p); todo.append(p)
    return True

def reduce_cover(es):
    kept=[]
    for e in sorted(es,key=lambda e:(ty(e),-len(e),e),reverse=True):
        if any(incl(e,f) for f in kept): continue
        kept=[f for f in kept if not incl(f,e)]
        kept.append(e)
    return kept

def allowed_prefixes():
    for u in ('1','11','12'):
        for v in words(3):
            if sub(u,v): continue
            for w in words(4):
                if not sub(u,w) and not sub(v,w):
                    yield (u,v,w)

def stats(patterns, es):
    assert es
    assert all(x in A or (x.startswith('*') and 1<=len(x[1:])<=2 and
               len(set(x[1:]))==len(x[1:]) and set(x[1:])<=set(A))
               for e in es for x in e)
    ts=Counter(map(ty,es))
    assert max(ts) <= (1,1)
    assert max(q for p,q in ts if p==0) <= 6 if any(p==0 for p,q in ts) else True
    b=len(patterns)+2+sum((1+p+q)*v for (p,q),v in ts.items())
    return ts,b

def build():
    c4=[]; c5=[]
    for p in allowed_prefixes():
        es=reduce_cover(exprs(p));ts,b=stats(p,es)
        c4.append([p,es])
        if ts[(1,1)]==3:
            for w in words(5):
                if any(sub(u,w) for u in p): continue
                q=p+(w,); fs=reduce_cover(exprs(q))
                stats(q,fs);c5.append([q,fs])
    CERT.write_text(json.dumps({'alphabet':A,'after4':c4,'after5':c5},ensure_ascii=False,separators=(',',':'))+'\n',encoding='utf-8')

# Independent check of entire residual language against supplied union.
# The NFA here uses frozensets of (expression index, token position), not the
# bitmask representation of the cover generator.
def check_union(patterns, es):
    def eps(states):
        result=set(states); todo=list(states)
        while todo:
            i,j=todo.pop();e=es[i]
            if j<len(e) and e[j].startswith('*') and (i,j+1) not in result:
                result.add((i,j+1));todo.append((i,j+1))
        return frozenset(result)
    @lru_cache(None)
    def step(states,c):
        dest=set()
        for i,j in states:
            e=es[i]
            if j==len(e):continue
            token=e[j]
            if token.startswith('*'):
                if c in token[1:]:dest.add((i,j))
            elif token==c:dest.add((i,j+1))
        return eps(dest)
    start=((0,)*len(patterns),eps([(i,0) for i in range(len(es))]))
    todo=[start];seen={start}
    while todo:
        s,r=todo.pop()
        assert any(j==len(es[i]) for i,j in r), (patterns,es,s,r)
        for c in A:
            ns=tuple(i+(c==w[i]) for i,w in zip(s,patterns))
            if any(i==len(w) for i,w in zip(ns,patterns)):continue
            nr=step(r,c);state=(ns,nr)
            if state not in seen:seen.add(state);todo.append(state)
    return len(seen)

def verify():
    data=json.loads(CERT.read_text(encoding='utf-8'))
    assert data['alphabet']==A
    c4={tuple(p):tuple(map(tuple,es)) for p,es in data['after4']}
    c5={tuple(p):tuple(map(tuple,es)) for p,es in data['after5']}
    assert len(c4)==len(data['after4'])==4056
    assert set(c4)==set(allowed_prefixes())
    def audit(cases):
        maxb={};hists=Counter();top=[];states=0
        for p,es in cases.items():
            ts,b=stats(p,es);h=ts[(1,1)];maxb[h]=max(maxb.get(h,0),b)
            hists[max(ts)]+=1
            if h==3:top.append(p)
            states+=check_union(p,es)
        return maxb,hists,top,states
    b4,h4,top,s4=audit(c4)
    assert b4=={0:194,1:27,2:20,3:16}, b4
    assert len(top)==56
    expected={p+(w,) for p in top for w in words(5) if all(not sub(u,w) for u in p)}
    assert len(c5)==len(data['after5'])==8736 and set(c5)==expected
    b5,h5,top5,s5=audit(c5)
    assert b5=={0:202,1:42,2:21}, b5
    assert not top5
    pairs2=set()
    for cases in (c4,c5):
        for p,es in cases.items():
            ts,b=stats(p,es)
            if ts[(1,1)]==2: pairs2.add((ts[(1,0)],b))
    frontier={(l,b) for l,b in pairs2 if not any((l,b)!=(a,c) and l<=a and b<=c for a,c in pairs2)}
    assert frontier=={(3,18),(2,19),(1,21)},frontier
    print('Two B*N copies: Pareto frontier (number of B copies, budget):',sorted(frontier))
    print('After 4: 4056 cases; max budgets by number of B*N copies:',dict(sorted(b4.items())))
    print('After 4: maximum-type histogram:',dict(sorted(h4.items())))
    print('After 4: 56 cases with three B*N copies; all-language cover product states:',s4)
    print('After 5 (only these 56 cases): 8736 cases; max budgets:',dict(sorted(b5.items())))
    print('After 5: maximum-type histogram:',dict(sorted(h5.items())))
    print('After 5: all-language cover product states:',s5)
    print('All residual-language covers checked by independent union automata: PASS')

def finite_lower_checks():
    W=['4','33','322','3112','31211','223121','2113121','11213121','1213121','213121']
    W+=['1'*(17-i)+'23121' for i in range(11,18)]
    W+=['1'*(32-i)+'3121' for i in range(18,33)]
    assert len(W)==32 and all(len(w)<=i for i,w in enumerate(W,1))
    assert all(not sub(a,b) for a,b in combinations(W,2))
    assert all(w.count('3')==1 and any(sub(p,w.split('3')[1]) for p in ('22','112','121')) for w in W[2:])
    assert all(not sub(w,'2'*30+'312') for w in W)
    print('Repaired 32-term prefix and 33rd entry: PASS (496 prefix pairs)')
    def F(d,s):
        if d==1:return 2*s+2
        x=0
        for _ in range(s+1):x=F(d-1,x)
        return x
    def vecs(d,s):
        if d==1:return [(i,) for i in range(s,-1,-1)]
        out=[]
        for a in range(s,-1,-1):
            out.extend((a,)+v for v in vecs(d-1,s+len(out)-a))
        return out
    for d,s in [(1,6),(2,4),(3,0),(3,1),(3,2),(4,0),(4,1)]:
        vs=vecs(d,s)
        assert all(sum(v)<=s+j for j,v in enumerate(vs))
        assert all(x>y for x,y in zip(vs,vs[1:]))
        assert s+len(vs)==F(d,s)-1
    # An analogous multi-count binary suffix block small enough to expand.
    t=6;prefix=['22312'];allwords=prefix[:]
    # At global index 5, word 22312; next index 6; descend k=1,0.
    for k in (1,0):
        s=t-3-k
        vs=vecs(k+1,s)
        xs=['2'.join('1'*a for a in v)+'312' for v in vs]
        assert all(len(w)<=t+j for j,w in enumerate(xs))
        allwords+=xs;t+=len(xs)
        assert t==3+k+F(k+1,s)-1
    assert all(not sub(u,v) for u,v in combinations(allwords,2))
    print('Finite lexicographic and descending-count block tests: PASS')

if __name__=='__main__':
    finite_lower_checks()
    if '--check-only' not in sys.argv:build()
    verify()
    print('PASS. Giant-number inequalities rely on the general proofs in the audit, not expansion.')
