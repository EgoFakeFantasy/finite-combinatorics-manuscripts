#!/usr/bin/env python3
"""Recompute the ten numbered Batch 4 results.

Python 3.10+ standard library and g++ with C++17/OpenMP are required.
PP4 and PNS use complete finite computations, not sampling.
"""
from pathlib import Path
import hashlib
import json
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parent
JOBS = [
    ("verify_reght5.py", [], [], None),
    ("verify_fc2.py", [], [], None),
    ("verify_st3.py", [], [], None),
    ("regenerate_pp4.py", ["--output", "checks/PP4_2_full_current.json"],
     ["enumerate_pp4.cpp", "verify_pp4_exact.py", "check_pp4_certificate.cpp",
      "PP4_2_certificate_manifest.json"], "checks/PP4_2_full_current.json"),
    ("verify_ts1.py", [], [], None),
    ("verify_pns4_exact.py", ["--output", "checks/PNS4_full_current.json"],
     ["verify_pns4_lower.py", "pns4_lower12681_certificate.json",
      "verify_symmetry.py", "verify_candidate.cpp", "classify_affine.cpp"],
     "checks/PNS4_full_current.json"),
    ("verify_brs3_6.py", [], [], None),
    ("verify_fad2_4.py", [], [], None),
    ("verify_dgr113.py", [], ["verify_vertex_weight.py", "verify_dgr7_templates.py",
                            "DGR_six_label_certificate.json"],
     "DGR113_verification.json"),
    ("verify_cd12.py", [], [], "CD12_verification.json"),
]


def main():
    if sys.flags.optimize:
        raise RuntimeError("Certificate assertions must remain enabled; do not use Python -O.")
    checks = ROOT / "checks"
    checks.mkdir(exist_ok=True)
    records = []
    for name, arguments, inputs, detailed_report in JOBS:
        started = time.monotonic()
        try:
            result = subprocess.run([sys.executable, str(ROOT / name), *arguments],
                                    cwd=ROOT, capture_output=True, text=True, timeout=7200)
            returncode = result.returncode
            output = result.stdout + result.stderr
        except subprocess.TimeoutExpired as exc:
            returncode = 124
            output = "TIMEOUT: no mathematical conclusion from an unfinished check.\n"
            for part in [exc.stdout, exc.stderr]:
                if part:
                    output += part.decode() if isinstance(part, bytes) else part
        log = checks / (Path(name).stem + ".txt")
        log.write_text(output, encoding="utf-8")
        record = {"script": name, "returncode": returncode,
                  "status": "PASS" if returncode == 0 else "FAIL",
                  "elapsed_seconds": round(time.monotonic() - started, 3),
                  "log": str(log.relative_to(ROOT)),
                  "inputs_sha256": {item: hashlib.sha256((ROOT / item).read_bytes()).hexdigest()
                                    for item in [name, *inputs]}}
        if detailed_report is not None:
            record["detailed_report"] = detailed_report
        records.append(record)
        print(record["status"], name, flush=True)
        if returncode:
            print(output, file=sys.stderr)
            break
    report = {"status": "PASS" if len(records) == len(JOBS) and
              all(r["returncode"] == 0 for r in records) else "FAIL",
              "python": sys.version.split()[0], "python_third_party_dependencies": [],
              "native_dependencies": ["g++ supporting C++17 and OpenMP"],
              "verification_mode": "all delivered checks rerun by run_all.py",
              "numbered_mathematical_results": 10,
              "exact_results": 10, "interval_results": 0,
              "certificates": records,
              "scope": "Ten numbered mathematical results. Universal arguments not exhausted by finite checks are supplied by the manuscripts. Historical priority and prior public open status are not certified."}
    (checks / "summary.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    if report["status"] != "PASS":
        raise SystemExit(1)


if __name__ == "__main__":
    main()
