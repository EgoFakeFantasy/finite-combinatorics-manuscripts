"""Exhaust every positive-vertex triple of the 263-vertex construction."""
from itertools import combinations
from math import comb

def mask(i,j):
    if j <= 3:
        return {(1,2):1, (1,3):0, (2,3):3}[i,j]
    if i <= 3 and j <= 7:
        return (0,2,5)[i-1]
    if i <= 7 and j >= 8:
        return 0 if i==1 else 2 if i==2 else 6
    base = 4 if j <= 7 else 8
    difference = (j-base) & ~(i-base)
    position = (difference & -difference).bit_length()-1
    label = (1,3)[position] if base==4 else position+1
    return 1 | (1<<label)

N = 263
masks = [[0]*(N+1) for _ in range(N+1)]
for i,j in combinations(range(1,N+1),2):
    value = masks[i][j] = mask(i,j)
    assert value.bit_count() <= 2 and value < (1<<(i+1))
count = 0
for i in range(1,N-1):
    visible = (1<<(i+1))-1
    for j in range(i+1,N):
        available = visible & ~masks[i][j]
        for k in range(j+1,N+1):
            assert masks[j][k] & available, (i,j,k)
            count += 1
assert count == comb(N,3) == 2997411
print(f"All {count:,} triples are bad.")
