#!/usr/bin/env python3
"""Exhaustive, standard-library verification of CD(1,2)=6.

All arbitrary-valued pair colourings are represented modulo bijective
renaming of their used colours, via restricted-growth strings (RGS).
Both strict canonical equivalence and the weaker coordinate-dependence
wording are checked, without using the three-point lemma in the proof.
"""

import hashlib
import itertools
import json
from collections import Counter
from pathlib import Path


def restricted_growth_strings(length):
    """Each partition of a length-element labelled set, exactly once."""
    if length == 0:
        yield ()
        return
    buf = [0] * length

    def visit(pos, largest):
        if pos == length:
            yield tuple(buf)
            return
        for colour in range(largest + 2):
            buf[pos] = colour
            yield from visit(pos + 1, max(largest, colour))

    yield from visit(1, 0)


def normalize(seq):
    seen = {}
    answer = []
    for value in seq:
        if value not in seen:
            seen[value] = len(seen)
        answer.append(seen[value])
    return tuple(answer)


def candidates(ground):
    edges = tuple(itertools.combinations(ground, 2))
    indices = {edge: i for i, edge in enumerate(edges)}
    answer = []
    for size in range(1, len(ground) + 1):
        for subset in itertools.combinations(ground, size):
            if size <= subset[0]:
                continue
            subedges = tuple(itertools.combinations(subset, 2))
            patterns = {
                normalize([0] * len(subedges)): "constant",
                normalize(range(len(subedges))): "injective",
                normalize(edge[0] for edge in subedges): "min",
                normalize(edge[1] for edge in subedges): "max",
            }
            answer.append((subset, subedges,
                           tuple(indices[e] for e in subedges), patterns))
    return edges, answer


def first_witness(colouring, eligible, strict):
    for subset, subedges, indices, patterns in eligible:
        values = tuple(colouring[i] for i in indices)
        pattern = normalize(values)
        if pattern in patterns:
            return subset, patterns[pattern]
        if strict:
            continue
        # Weak coordinate dependence permits distinct rows/columns to share
        # colours. The strict cases above include all constant/injective maps.
        for coordinate, name in [(0, "weak_min"), (1, "weak_max")]:
            assigned = {}
            for edge, colour in zip(subedges, values):
                key = edge[coordinate]
                if key in assigned and assigned[key] != colour:
                    break
                assigned[key] = colour
            else:
                return subset, name
    return None


def bell_number(n):
    # Bell triangle; independent of the RGS enumeration above.
    row = [1]
    for _ in range(n):
        new = [row[-1]]
        for value in row:
            new.append(new[-1] + value)
        row = new
    return row[0]


def verify_interval(endpoint):
    ground = tuple(range(2, endpoint + 1))
    edges, eligible = candidates(ground)
    total = 0
    strict_bad = []
    weak_bad = []
    strict_sizes = Counter()
    weak_sizes = Counter()
    digest = hashlib.sha256()
    for colouring in restricted_growth_strings(len(edges)):
        total += 1
        strict = first_witness(colouring, eligible, True)
        weak = first_witness(colouring, eligible, False)
        assert strict is None or weak is not None
        if strict is None:
            strict_bad.append(colouring)
        else:
            strict_sizes[len(strict[0])] += 1
        if weak is None:
            weak_bad.append(colouring)
        else:
            weak_sizes[len(weak[0])] += 1
        digest.update(json.dumps([colouring, strict, weak],
                                 separators=(",", ":")).encode("ascii"))
        digest.update(b"\n")
    assert total == bell_number(len(edges))
    return {
        "endpoint": endpoint,
        "ground": ground,
        "edges": edges,
        "edge_count": len(edges),
        "colour_equivalence_classes": total,
        "strict_bad_count": len(strict_bad),
        "weak_bad_count": len(weak_bad),
        "strict_bad_examples": strict_bad[:5],
        "weak_bad_examples": weak_bad[:5],
        "strict_first_witness_sizes": dict(sorted(strict_sizes.items())),
        "weak_first_witness_sizes": dict(sorted(weak_sizes.items())),
        "classifications_sha256": digest.hexdigest(),
    }


def main():
    results = [verify_interval(b) for b in range(2, 7)]
    assert all(x["strict_bad_count"] > 0 for x in results[:-1])
    assert all(x["weak_bad_count"] > 0 for x in results[:-1])
    assert results[-1]["strict_bad_count"] == 0
    assert results[-1]["weak_bad_count"] == 0
    assert results[-1]["colour_equivalence_classes"] == 115975

    # Parent's explicit lower certificate, in lexicographic edge order.
    lower = (0, 1, 2, 0, 0, 1)
    edges, eligible = candidates((2, 3, 4, 5))
    assert first_witness(lower, eligible, True) is None
    assert first_witness(lower, eligible, False) is None
    assert results[-2]["strict_bad_examples"] == [lower]
    assert results[-2]["weak_bad_examples"] == [lower]

    output = {
        "result": "CD(1,2)=6",
        "status": "PASS",
        "domain": "unordered two-element subsets, no loops",
        "zero_density": "cardinality > minimum label",
        "strict_canonical": "colour equality iff equality of selected coordinates",
        "weak_canonical": "constant, injective, or dependence on one coordinate",
        "intervals": results,
        "lower_certificate": {"ground": [2, 3, 4, 5],
                              "edges": edges, "colours": lower},
        "historical_novelty": "not certified by this mathematical verification",
    }
    path = Path(__file__).with_name("CD12_verification.json")
    path.write_text(json.dumps(output, ensure_ascii=False, indent=2) + "\n",
                    encoding="utf-8")
    for record in results:
        print(f"[2,{record['endpoint']}]: "
              f"classes={record['colour_equivalence_classes']}, "
              f"strict_bad={record['strict_bad_count']}, "
              f"weak_bad={record['weak_bad_count']}")
    print("PASS: CD(1,2)=6, both conventions;", path)


if __name__ == "__main__":
    main()
