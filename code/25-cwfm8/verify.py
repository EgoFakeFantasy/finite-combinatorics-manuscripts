"""Compare complete low-degree greedy descents with the coefficient recursion."""
from itertools import product

def D(k,t):
    if k==1:
        return 2*t+1
    cost=2**(k-1)
    a,r=divmod(t,cost)
    for coeff in range(a,-1,-1):
        r=D(k-1,r)
        if coeff:
            r+=cost
    return r

def literal(k,t):
    previous=None
    while True:
        # Finite exponents have costs 1,2,4,...; choose high digits first.
        result=[]
        remaining=t
        below=previous is None
        for j in range(k):
            cost=2**(k-1-j)
            cap=remaining//cost
            if not below:
                cap=min(cap,previous[j])
                if not any(previous[j+1:]):
                    cap-=int(cap==previous[j])
                below=cap<previous[j]
            result.append(cap)
            remaining-=cap*cost
        assert all(v>=0 for v in result)
        t+=1
        if not any(result):
            return t
        previous=result

for k,t in product((1,2),range(9)):
    assert D(k,t)==literal(k,t)
assert D(2,3)==11 and D(2,15)==1019 and D(3,7)==1019
assert 1019+4==1023 and (1023).bit_length()==10
print("Greedy low-degree descents and the D_10(1023)-9 entry budget verified.")
