"""Standard-library independent count of the signed-column quotient."""
from collections import Counter
from itertools import product, combinations_with_replacement
from math import factorial, prod, comb
import json

columns = list(product((-1, 0, 1), repeat=4))
canonical = [v for v in columns if next((x for x in v if x), 0) >= 0]
assert len(columns) == 81 and len(canonical) == 41
mass = count = 0
for cols in combinations_with_replacement(canonical, 4):
    multiplicities = Counter(cols)
    permutations = factorial(4) // prod(factorial(m) for m in multiplicities.values())
    nonzero = sum(any(v) for v in cols)
    mass += permutations * 2**nonzero
    count += 1
assert count == comb(44, 4) == 135751
assert mass == 3**16 == 43046721
print(json.dumps({
    'status': 'PASS', 'canonical_columns': 41, 'canonical_matrices': count,
    'signed_permutation_orbit_mass': mass,
    'affine_representatives': count * 3**4,
    'covered_raw_affine_maps': mass * 3**4,
}, indent=2))
