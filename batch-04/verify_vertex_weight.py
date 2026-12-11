#!/usr/bin/env python3
"""Standard-library exhaustive verifier for vertex-set-only DGR weights.

The mathematical graph-to-set reduction is proved in the accompanying
manuscript. A state records every introduced label and the multiplicity of
each term size. Terms themselves and graph edges are unnecessary because
every subset of old vertices plus the fixed new vertex is always realizable
by a compatible simple loopless graph.
"""
from collections import deque
from pathlib import Path
import argparse
import json


def submasks(mask):
    sub = mask
    while True:
        yield sub
        if not sub:
            return
        sub = (sub - 1) & mask


def verify(n, zero_sets):
    if not isinstance(n, int) or n < 1:
        raise ValueError('n must be a positive integer')
    if any(type(s) is not int or s <= 0 or s >= (1 << n) for s in zero_sets):
        raise ValueError('invalid vertex-set mask')
    if len(zero_sets) != len(set(zero_sets)):
        raise ValueError('duplicate zero-weight set')
    zero = frozenset(zero_sets)
    initial = (0, (0,) * n)
    queue = deque([initial])
    reached = {initial: None}
    options_cache = {}
    transitions = 0
    max_multiplicity = 0
    while queue:
        state = queue.popleft()
        old, counts = state
        for new in range(old.bit_length(), n):
            key = old, new
            if key not in options_cache:
                candidates = [sub | (1 << new) for sub in submasks(old)]
                zero_candidates = [s for s in candidates if s in zero]
                minimal = zero_candidates if zero_candidates else candidates
                by_size = {}
                for s in minimal:
                    by_size.setdefault(s.bit_count(), s)
                options_cache[key] = by_size
            for size, chosen in sorted(options_cache[key].items()):
                transitions += 1
                next_counts = list(counts)
                next_counts[size - 1] += 1
                max_multiplicity = max(max_multiplicity, next_counts[size - 1])
                if next_counts[size - 1] >= 3:
                    path = [(new, chosen, size)]
                    current = state
                    while reached[current] is not None:
                        previous, record = reached[current]
                        path.append(record)
                        current = previous
                    path.reverse()
                    return {'status': 'GOOD_SEQUENCE_FOUND', 'n_vertices': n,
                            'new_vertex_and_term_mask_and_size': path,
                            'states_examined': len(reached),
                            'minimal_size_transitions_examined': transitions}
                target = old | (1 << new), tuple(next_counts)
                if target not in reached:
                    reached[target] = state, (new, chosen, size)
                    queue.append(target)
    return {'status': 'PASS', 'n_vertices': n,
            'failing_inclusive_endpoint': n - 1,
            'proved_DGR_lower_bound': n,
            'zero_weight_vertex_sets': len(zero),
            'reachable_states_exhausted': len(reached),
            'minimal_size_transitions_checked': transitions,
            'maximum_equal_size_multiplicity': max_multiplicity,
            'all_simple_graph_sequences_covered': True,
            'scope': 'Complete state enumeration after the proved graph-to-set reduction; no SAT result is trusted.'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('certificate', type=Path)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    cert = json.loads(args.certificate.read_text())
    result = verify(cert['n_vertices'], cert['zero_vertex_sets'])
    if args.output:
        args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps(result, ensure_ascii=False, indent=2))
    if result['status'] != 'PASS':
        raise SystemExit(1)


if __name__ == '__main__':
    main()
