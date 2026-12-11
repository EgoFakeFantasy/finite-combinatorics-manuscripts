#!/usr/bin/env python3
"""Independent finite checks for the [0,m] version of regHT(5)=16.

Only the Python standard library is needed. The mathematical proof is in
R4_31_regHT5_exact_proof_UTF8.md; no SAT/SMT solver is used here.
"""
from itertools import combinations
from math import comb
import json

ONES = {4, 8, 12, 20, 24, 28, 32, 36}

def valuation(n):
    return (n & -n).bit_length() - 1 if n else 0

def cstar(n):
    return int(n in ONES)

def subset_sums(values):
    result = [0]
    for value in values:
        result += [s + value for s in result]
    return result

def homogeneous(H, color):
    return all(
        color(x + s) == color(x)
        for i, x in enumerate(H)
        for s in subset_sums(H[i + 1:])
    )

def symbolic_requirements(H):
    """Return all nontrivial equalities on color variables.

    Color at 0 or at a nonmultiple of 4 is forced to zero. A pair (0,a)
    means c(a)=0. A pair (a,b), with a,b>0, means c(a)=c(b).
    """
    result = set()
    symbol = lambda n: n if n and n % 4 == 0 else 0
    for i, x in enumerate(H):
        for s in subset_sums(H[i + 1:]):
            a, b = sorted((symbol(x), symbol(x + s)))
            if a != b:
                result.add((a, b))
    return sorted(result)

def main():
    assert all(1 < valuation(n) for n in ONES)
    Z = [n for n in range(1, 16) if n % 4]
    lemma_checked = 0
    for X in combinations(Z, 4):
        assert ONES.intersection(subset_sums(X)), X
        lemma_checked += 1
    counts = {
        r: sum(homogeneous(H, cstar) for H in combinations(range(16), r))
        for r in range(1, 6)
    }
    assert counts == {1: 16, 2: 82, 3: 142, 4: 61, 5: 0}
    witnesses = [(0, 1, 5, 9, 12), (0, 1, 5, 9, 13), (1, 5, 9, 12, 16)]
    reqs = [symbolic_requirements(H) for H in witnesses]
    assert reqs == [[(0, 12)], [(0, 28)], [(12, 28)]]
    assert valuation(12) == valuation(28) == 2
    for a in (0, 1):
        for b in (0, 1):
            assert a == 0 or b == 0 or a == b
    print(json.dumps({
        "status": "PASS", "result": "regHT(5)=16", "domain": "H subset of [0,m]",
        "zero_allowed": True, "apartness": False, "sum_bound_imposed": False,
        "lower_color_one_set": sorted(ONES), "mod4_lemma_four_sets": lemma_checked,
        "lower_five_sets": comb(16, 5), "homogeneous_counts_by_cardinality": counts,
        "upper_witnesses": witnesses, "upper_symbolic_requirements": reqs,
    }, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
