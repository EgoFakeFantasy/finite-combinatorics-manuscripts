"""Verify level capacities and compressed transitions of the binary-tree proof."""
def advance(t,counts):
    after=list(counts)
    j=max(i for i,x in enumerate(after) if x)
    after[j]-=1
    if j<3:
        after[j+1]=2**(t+1)-sum(after[:j+1])
    result=tuple(after)
    assert result<counts and sum(result)<=2**(t+1)
    return result

milestones={1:(0,2,0,0),2:(0,1,3,0),3:(0,1,2,5),8:(0,1,2,0),
            9:(0,1,1,510),519:(0,1,1,0),520:(0,1,0,2**520-1)}
x=(1,0,0,0)
for t in range(520):
    x=advance(t,x)
    if t+1 in milestones:
        assert x==milestones[t+1]
U=520+2**520
assert 520+x[-1]==U-1
for t in range(1,8):
    for p in range(1,2**t+1):
        at=t
        x=(0,0,p,0)
        while True:
            x=advance(at,x)
            at+=1
            if not x[-1]:
                break
        assert x==(0,0,p-1,0) and at==t+2+2**(t+1)-p and at>=2**t
print("All named levels to 520, the jump to U-1, and finite block transitions verified.")
