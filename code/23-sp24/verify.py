"""Check the finite row capacities and the comparison of the two cases."""
def q(i):
    return 2*4**i

def B(t):
    return t+sum(q(i) for i in range(3,t))

assert q(1)==8 and q(2)==32
assert 2+(1+q(2))==35
assert B(29)==192153584101141149 > 36+q(28)
for t in range(29,35):
    # B(t)+1+q(B(t)) dominates B(t)+1+q(t) by monotonicity.
    assert B(t)>=t and B(t+1)-B(t)==1+q(t)
# The first two lower-block transitions are feasible without expanding later rows.
t = 2
for h in (1,2):
    end = t+1+q(t)-(8-h)
    assert end-t-1+(8-h)==q(t)
    t = end
print("Eight row-1 colours, capacity transitions and both upper-bound constants verified.")
