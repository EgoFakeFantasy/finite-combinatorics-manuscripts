"""Independent exhaustive finite checks for the explicit n=4 lower witness.

The universal n=5 upper bound is the hand proof in FAD2_4_exact5.md;
this program does not claim to enumerate arbitrary assignments on [5]^2.
Only Python's standard library is needed.
"""
from itertools import product
import json

points = list(product(range(4), repeat=2))
index = {p: i for i, p in enumerate(points)}
arrows = {(1, 1): (0, 0), (2, 2): (0, 1), (2, 3): (1, 0),
          (3, 2): (1, 1), (3, 3): (2, 2)}
image = [index[arrows.get(p, p)] for p in points]
norms = [max(p) for p in points]

def assigned(mask, i):
    assert mask & (1 << i)
    return image[i] if mask & (1 << image[i]) else i

steps = changed_steps = 0
for mask in range(1 << 16):
    old = [i for i in range(16) if mask & (1 << i)]
    for x in range(16):
        if mask & (1 << x):
            continue  # unchanged domain, immediate extension
        enlarged = mask | (1 << x)
        changes = [y for y in old if assigned(mask, y) != assigned(enlarged, y)]
        steps += 1
        if changes:
            changed_steps += 1
            assert any(norms[y] > norms[x] and
                       norms[assigned(mask, y)] > norms[assigned(enlarged, y)]
                       for y in old)

full = (1 << 16) - 1
regressive = {points[assigned(full, i)] for i, p in enumerate(points)
              if norms[assigned(full, i)] < min(p)}
assert regressive == {(0, 0), (0, 1), (1, 0), (1, 1), (2, 2)}

# Independently enumerate the input layers used in both upper-bound counts.
layer_counts = {}
for E in [(0, 1, 2, 3), (0, 1, 3, 4)]:
    groups = {a: [p for p in product(E, repeat=2) if min(p) == a] for a in E}
    layer_counts[str(E)] = {str(a): len(g) for a, g in groups.items()}
    assert [len(groups[a]) for a in E] == [7, 5, 3, 1]

z = (3, 3)
B0 = set(product(range(2), repeat=2)) | {z}
B1 = set(product(range(3), repeat=2)) | {z}
C = set(product((0, 1, 3), repeat=2))
A0 = set(product(range(4), repeat=2))
A = set(product((0, 1, 3, 4), repeat=2))
assert len(B1 - B0) == 5 and {max(p) for p in B1 - B0} == {2}
assert {p for p in B1 if max(p) > 2} == {z}
assert {max(p) for p in C - B0} == {3}
assert {max(p) for p in A0 - B1} == {3}
assert {max(p) for p in A - C} == {4}
print(json.dumps({"status": "PASS", "subsets": 1 << 16,
                  "single_insertions": steps, "nonextension_insertions": changed_steps,
                  "regressive_values": sorted(regressive), "layer_counts": layer_counts,
                  "universal_upper_bound": "hand proof, not enumerated"}, ensure_ascii=False, indent=2))
