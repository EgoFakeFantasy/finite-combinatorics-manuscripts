"""Compute the two stated comb lengths using their respective norm budgets."""
def length(d,s):
    if d==1:
        return s+1
    if d==2:
        return 2**(s+2)-s-3
    used = 0
    for h in range(s+1):
        used += length(d-1,used+h)
    return used

i=2
blocks=[]
for k in (2,1,0):
    count=length(k+1,i+2-k)
    blocks.append(count)
    i+=count
assert blocks==[65531,2**65536-65537,2**65536-1]
assert i==2**65537-5

def half_speed(d,s,e):
    if d==1:
        return s+1
    used=0
    for h in range(s+1):
        used+=half_speed(d-1,h+(e+used)//2,(e+used)%2)
    return used
i=2
blocks=[]
for k in (2,1,0):
    count=half_speed(k+1,(6+i)//2-k,i%2)
    blocks.append((i,count))
    i+=count
assert blocks==[(2,37),(39,47376),(47415,23711)] and i==71126
print("Internal-node count gives 2^65537-5 terms; all-node count gives 71126.")
