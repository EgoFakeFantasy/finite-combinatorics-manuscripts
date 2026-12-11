#!/usr/bin/env python3
"""Verify the finite certificates accompanying DGR_1(1,1,3) = 6.

Both bounds have complete hand proofs. This standard-library check verifies
all six-label minimal sequences after the proved graph-to-set reduction.
The upper templates are checked independently; universal reductions remain
complete hand proofs, not a solver's UNSAT conclusion.
"""
from pathlib import Path
from hashlib import sha256
import json
import sys
from verify_vertex_weight import verify
from verify_dgr7_templates import verify as verify_upper_templates


def require(condition, message):
    if not condition:
        raise ValueError(message)


def main():
    require(not sys.flags.optimize, 'Assertions must remain enabled; do not use Python -O.')
    root = Path(__file__).resolve().parent
    certificate = root / 'DGR_six_label_certificate.json'
    data = json.loads(certificate.read_text(encoding='utf-8'))
    expected = [mask for mask in range(1, 1 << 6)
                if mask.bit_count() == 1 + (mask.bit_length() - 1) // 2]
    require(data['n_vertices'] == 6, 'wrong ground set')
    require(data['zero_vertex_sets'] == expected, 'certificate does not match the hand formula')
    lower = verify(6, data['zero_vertex_sets'])
    require(lower['status'] == 'PASS', 'lower certificate failed')
    require(lower['reachable_states_exhausted'] == 77 and
            lower['minimal_size_transitions_checked'] == 76 and
            lower['zero_weight_vertex_sets'] == 23, 'unexpected enumeration count')
    upper = verify_upper_templates()
    require(upper['status'] == 'PASS', 'upper template certificate failed')
    require(upper['explicit_template_instances'] == 5310 and
            upper['history_pair_comparisons'] == 63386 and
            upper['shared_edge_equality_comparisons'] == 7952,
            'unexpected upper-template count')
    upper_name = 'DGR7_template_verification.json'
    (root / upper_name).write_text(json.dumps(upper, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    names = ['verify_dgr113.py', 'verify_vertex_weight.py',
             'verify_dgr7_templates.py', certificate.name]
    report = {
        'status': 'PASS', 'target': 'DGR_1(1,1,3)',
        'exact_value': 6,
        'proved_interval': [6, 6],
        'lower': lower,
        'upper_proof': 'Complete seven-label case analysis in R4_39_DGR1_1_1_3_exact_proof_UTF8.md: heads r=1, r=2 and r>=3, with the last class reduced to two-edge matchings.',
        'upper_template_verification': {
            'status': upper['status'],
            'report': upper_name,
            'report_sha256': sha256((root / upper_name).read_bytes()).hexdigest(),
            'support_Q_counts': upper['support_Q_counts'],
            'explicit_template_instances': upper['explicit_template_instances'],
            'history_pair_comparisons': upper['history_pair_comparisons'],
            'shared_edge_equality_comparisons': upper['shared_edge_equality_comparisons'],
            'no_T012_extension_schemas': upper['family_counts']['r1_single2_one_no_T_extension_schema'],
        },
        'upper_bound_is_exhaustively_enumerated': False,
        'vertex_set_only_subclass_exact_endpoint': 6,
        'forest_variant_exact_endpoint': 6,
        'sha256': {name: sha256((root / name).read_bytes()).hexdigest() for name in names},
        'scope': 'Complete lower-state enumeration and finite upper-template checks. Universal upper-bound reductions are proved by hand, not by enumeration of all weight functions. No historical novelty is certified.'
    }
    path = root / 'DGR113_verification.json'
    path.write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
