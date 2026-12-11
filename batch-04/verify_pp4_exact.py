#!/usr/bin/env python3
"""Complete certificate verification for the fixed result PP4(2)=8.

Python standard library plus a C++17 compiler with OpenMP is required.
The independently implemented C++ checker verifies every one of the
36,718,750 supplied witnesses by direct integer point counting.
No SAT solver, symbolic algebra package, or original generator is needed.
"""
from argparse import ArgumentParser
from hashlib import sha256
from itertools import combinations
from pathlib import Path
import json
import shutil
import struct
import subprocess
import tempfile
import zlib


def require(condition, message):
    if not condition:
        raise ValueError(message)


def lower_bound():
    """All relevant bounded fibers for P=(1+y+xy,x^2+y), endpoint 7."""
    target_counts = {
        (1, 2): 1, (1, 3): 1, (1, 4): 3, (1, 5): 1, (1, 6): 1,
        (2, 3): 1, (2, 4): 0, (2, 5): 0, (2, 6): 0,
        (3, 4): 0, (3, 5): 0, (3, 6): 0,
        (4, 5): 1, (4, 6): 0,
        (5, 6): 0,
    }
    fibers = []
    actual = {}
    for a, b in combinations(range(1, 7), 2):
        # Crucial: the input box is [-b,b]^2, not [-a,a]^2 or [-7,7]^2.
        preimages = [(x, y)
                     for x in range(-b, b + 1)
                     for y in range(-b, b + 1)
                     if (1 + y + x * y, x * x + y) == (a, b)]
        actual[a, b] = len(preimages)
        require(actual[a, b] == target_counts[a, b], 'lower fiber table mismatch')
        fibers.append({'target': [a, b], 'count': len(preimages),
                       'bounded_integer_preimages': preimages})
    rejected = []
    for q in combinations(range(1, 7), 4):
        counts = [actual[a, b] for a, b in zip(q, q[1:])]
        require(not counts[0] <= counts[1] <= counts[2],
                'the endpoint-seven counterexample failed')
        rejected.append({'quadruple': q, 'fiber_counts': counts})
    require(len(rejected) == 15, 'wrong lower quadruple count')
    return {'map': ['1+y+xy', 'x^2+y'], 'failing_strict_endpoint': 7,
            'fibers': fibers, 'all_rejected_quadruples': rejected,
            'rejected_quadruple_count': len(rejected)}


def main():
    folder = Path(__file__).resolve().parent
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--certificate', type=Path,
                        default=folder / 'PP4_2_endpoint8_certificate.bin.zlib')
    parser.add_argument('--manifest', type=Path,
                        default=folder / 'PP4_2_certificate_manifest.json')
    parser.add_argument('--checker-source', type=Path,
                        default=folder / 'check_pp4_certificate.cpp')
    parser.add_argument('--output', type=Path,
                        default=folder / 'PP4_2_independent_verification.json')
    parser.add_argument('--threads', type=int, default=2)
    args = parser.parse_args()
    require(args.threads >= 1, 'threads must be positive')
    compressed = args.certificate.read_bytes()
    manifest = json.loads(args.manifest.read_text())
    require(sha256(compressed).hexdigest() == manifest['sha256_zlib'],
            'compressed certificate SHA-256 mismatch')
    raw = zlib.decompress(compressed)
    raw_hash = sha256(raw).hexdigest()
    require(raw_hash == manifest['sha256_uncompressed'],
            'uncompressed certificate SHA-256 mismatch')
    require(raw[:8] == b'PP4CERT1', 'bad certificate magic')
    require(struct.unpack_from('<4I', raw, 8) == (7, 15625, 2350, 35),
            'wrong finite target')
    require(len(raw) == 24 + 4 * 2350 + 2350 * 15625 == 36728174,
            'wrong complete certificate length')
    compiler = shutil.which('g++')
    require(compiler is not None, 'g++ with C++17 and OpenMP is required')
    with tempfile.TemporaryDirectory(prefix='pp4_exact_check_') as scratch:
        scratch = Path(scratch)
        binary = scratch / 'check_pp4_certificate'
        certificate = scratch / 'certificate.bin'
        certificate.write_bytes(raw)
        subprocess.run([compiler, '-O2', '-std=c++17', '-fopenmp',
                        str(args.checker_source), '-o', str(binary)], check=True)
        result = subprocess.run([str(binary), str(certificate), str(args.threads)],
                                check=True, text=True, capture_output=True)
        upper = json.loads(result.stdout)
    require(upper['status'] == 'PASS', 'upper check did not pass')
    require(upper['witnesses_checked'] == 36718750 and
            upper['ordered_maps_covered'] == 244140625 and
            upper['invalid_witnesses'] == 0,
            'incomplete verification')
    require(sum(upper['witness_histogram']) == 36718750,
            'witness histogram incomplete')
    lower = lower_bound()
    report = {
        'status': 'PASS',
        'proved_exact_value': 'PP4(2)=8',
        'definition': ('P=(P1,P2):Z^2->Z^2; total degree<=2; each coefficient '
                       'in [-2,2]; B_P(a,b) restricts max(|x|,|y|)<=b '
                       'for 0<a<b; a1<a2<a3<a4<n; three cardinalities nondecreasing'),
        'upper_full_verification': upper,
        'lower_full_verification': lower,
        'certificate_sha256_uncompressed': raw_hash,
        'certificate_sha256_zlib': sha256(compressed).hexdigest(),
        'checker_source_sha256': sha256(args.checker_source.read_bytes()).hexdigest(),
        'python_verifier_source_sha256': sha256(Path(__file__).read_bytes()).hexdigest(),
        'scope': ('Every compressed representative map has an independently checked '
                  'witness; the proof of signed-coordinate-permutation invariance '
                  'extends coverage to every allowed ordered polynomial map. '
                  'The lower counterexample is also checked exhaustively. '
                  'This verifies the mathematical result, not historical priority.')
    }
    args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps({'status': 'PASS', 'exact_value': 8,
                      'upper_witnesses_checked': 36718750,
                      'all_maps_covered': 244140625,
                      'lower_quadruples_rejected': 15,
                      'report': str(args.output.resolve())},
                     ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
