"""Direct hereditary-base changes and the finite initial/monomial checks."""
def change(n,k,b):
    value=0
    digit_index=0
    while n:
        n,digit=divmod(n,k)
        if digit:
            value+=digit*b**change(digit_index,k,b)
        digit_index+=1
    return value

def finish(n,base):
    while n:
        n=change(n,base,base+1)-1
        base+=1
    return base

def F(d,k):
    if d==0:
        return k+1
    result=k+1
    for e in range(d):
        for _ in range(k):
            result=F(e,result)
    return result

for base in range(2,9):
    assert finish(1,base)==F(0,base)
    assert finish(base,base)==F(1,base)
assert finish(3**2,3)==F(2,3)
assert change(26,3,4)==42
step=change(3**27-1,3,4)-1
assert step>=2*4**42-1
assert all(change(42,4,k)==2*k*k+2*k+2 for k in range(4,20))
K=4**42+3
assert 2*K*K+2*K+2>=K-1
print("Hereditary transition at 3, reserved exponent, and direct finite descents verified.")
