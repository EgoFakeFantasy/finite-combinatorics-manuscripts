#!/usr/bin/env python3
"""Complete verification for PNS(4)=12681.

Requires Python 3's standard library and a C++17 compiler.  Do not use
Python -O or define NDEBUG: assertions are certificate checks.
"""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
import json
import shutil
import subprocess
import sys
import tempfile


def main():
    root=Path(__file__).resolve().parent
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,default=root/'PNS4_exact_verification.json')
    args=parser.parse_args()
    if sys.flags.optimize:
        raise RuntimeError('Assertions must remain enabled; do not use Python -O.')
    compiler=shutil.which('g++')
    if compiler is None:
        raise RuntimeError('A C++17 g++ compiler is required.')
    lower_run=subprocess.run([sys.executable,str(root/'verify_pns4_lower.py')],
                             text=True,capture_output=True,check=True)
    lower=json.loads(lower_run.stdout)
    symmetry_run=subprocess.run([sys.executable,str(root/'verify_symmetry.py')],
                                text=True,capture_output=True,check=True)
    symmetry=json.loads(symmetry_run.stdout)
    with tempfile.TemporaryDirectory(prefix='pns4_exact_') as temp:
        temp=Path(temp)
        binary=temp/'pns4_upper'
        output=temp/'upper.json'
        subprocess.run([compiler,'-std=c++17','-O2',str(root/'verify_candidate.cpp'),
                        '-o',str(binary)],check=True)
        run=subprocess.run([str(binary),'11414','12674','12681',str(output)],
                           text=True,capture_output=True,check=True)
        upper=json.loads(output.read_text())
    assert lower['status']==symmetry['status']==upper['status']=='PASS'
    assert lower['proved_lower_bound']==12681
    assert upper['good_tuple']==[1,11414,12674,12681]
    assert upper['canonical_matrices']==135751
    assert upper['affine_representatives']==10995831
    assert upper['true_antecedents']==1216176
    assert symmetry['covered_raw_affine_maps']==3**20
    names=['verify_pns4_exact.py','verify_pns4_lower.py',
           'pns4_lower12681_certificate.json','verify_candidate.cpp',
           'classify_affine.cpp','verify_symmetry.py']
    report={
        'status':'PASS','proved_exact_value':'PNS(4)=12681',
        'version':'Limited Polynomial Shift Sequence; integer closed input cube',
        'lower':lower,'upper':upper,'symmetry':symmetry,
        'sha256':{name:sha256((root/name).read_bytes()).hexdigest() for name in names},
        'scope':'Complete bounded-domain upper verification and complete lower exclusion; historical priority and prior public open status are not certified.'
    }
    args.output.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({'status':'PASS','exact_value':12681,
                      'good_tuple':[1,11414,12674,12681],
                      'lower_remaining_t_u_pairs':57420,
                      'upper_affine_representatives':10995831,
                      'raw_affine_maps_covered':3**20,
                      'report':str(args.output.resolve())},ensure_ascii=False,indent=2))


if __name__=='__main__':
    main()
