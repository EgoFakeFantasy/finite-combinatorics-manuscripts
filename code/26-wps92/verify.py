"""Check the finite prefix of the run-length lower-bound construction."""
def lengths(d,s):
    if d==1:
        return s+1
    if d==2:
        return 2**(s+2)-s-3
    total=0
    for h in range(s+1):
        total+=lengths(d-1,total+h)
    return total

def vectors(d,s):
    if d==1:
        return [(i,) for i in range(s,-1,-1)]
    out=[]
    for first in range(s,-1,-1):
        out.extend([(first,)+v for v in vectors(d-1,s+len(out)-first)])
    return out

for d,s in ((2,2),(3,1)):
    seq=vectors(d,s)
    assert len(seq)==lengths(d,s)
    for i,v in enumerate(seq):
        assert sum(v)<=s+i
        for later in seq[i+1:]:
            assert any(x>y for x,y in zip(v,later))
assert lengths(3,0)==1 and lengths(3,2)==65531 and lengths(4,1)==65532
assert 7+65532-2*2==65535
print("Vector controls, first 65532 terms by block arithmetic, and next entry budget verified.")

def subsequence(a,b):
    target=iter(b)
    return all(any(x<=y for y in target) for x in a)

prefix=[(6,),(5,1),(1,5),(5,)]
for a,top in ((3,0),(2,1),(1,3),(0,6)):
    prefix.extend((1,)*a+(4,)+(1,)*b for b in range(top,-1,-1))
assert len(prefix)==18
assert all(1+sum(x+1 for x in w)<9+i for i,w in enumerate(prefix))
assert all(not subsequence(v,w) for i,v in enumerate(prefix) for w in prefix[i+1:])
# The delimiter transfer, also tested on a small two-run block.
words=[(1,)*a+(2,)+(1,)*b for a,b in vectors(2,2)]
paired=[u for word in words for u in (word+(3,1),word+(3,))]
example=prefix+paired
assert all(1+sum(x+1 for x in w)<9+i for i,w in enumerate(example))
assert all(not subsequence(v,w) for i,v in enumerate(example) for w in example[i+1:])
print("The 18-word prefix and delimiter transfer pass the labelled-node weight checks.")
