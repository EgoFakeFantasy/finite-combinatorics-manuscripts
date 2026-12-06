"""Check the ten-point prefix certificate and the nine uniformity transitions."""
from itertools import combinations

bits = ("0101100101011011001101010000110110010010"
        "1111100010101001001101011110110100000101"
        "1001010010100010001101010011111111000100")
points=range(16,26)
triples=list(combinations(points,3))
assert len(bits)==len(triples)==120
colour=dict(zip(triples,bits))
four_sets=list(combinations(points,4))
assert len(four_sets)==210
assert all(len({colour[t] for t in combinations(y,3)})==2 for y in four_sets)

# Successive output orders for the cited two-colour stepping-up theorems.
orders=[(7,9)]
a,b=orders[-1]
orders.append((a+2,b+2))                    # A
a,b=sorted(orders[-1],reverse=True)          # B(ii), k=5
orders.append(tuple(sorted((max(a+1,2**(5-2)+1),b+2))))
a,b=sorted(orders[-1],reverse=True)          # C, k=6
orders.append(tuple(sorted((a+1,b+2))))
for k in range(7,13):
    a,b=orders[-1]
    if k in (8,10):                         # B(i)
        nxt=(max(a+1,2*k+1),max(b+2,2*k+1))
    else:                                   # CFS 4(2) or 4(1)
        extra=3 if k==12 else 2
        nxt=(a+extra,b+extra)
    orders.append(nxt)
assert orders==[(7,9),(9,11),(11,12),(13,13),(15,15),(17,17),
                (19,19),(21,21),(23,23),(26,26)]
print("All 210 prefix four-sets contain both colours; nine transfer outputs checked.")
