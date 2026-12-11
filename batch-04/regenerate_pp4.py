"""Recreate and check a PP4(2) certificate from the published enumerator."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import zlib

root = Path(__file__).resolve().parent
threads = os.environ.get("OMP_NUM_THREADS", "2")
with tempfile.TemporaryDirectory(prefix="pp4-replay-") as td:
    tmp = Path(td)
    subprocess.run(["g++", "-std=c++17", "-O3", "-fopenmp",
                    str(root / "enumerate_pp4.cpp"), "-o", str(tmp / "enum")], check=True)
    subprocess.run([str(tmp / "enum"), "7", str(tmp / "n7"), threads], check=True)
    raw = (tmp / "n7_certificate.bin").read_bytes()
    manifest = json.loads((root / "PP4_2_certificate_manifest.json").read_text())
    digest = hashlib.sha256(raw).hexdigest()
    if digest != "54f61f9b48435d28ef38130238002c895b26f6e058e36cbfe5e31924eb136b0f":
        raise SystemExit(f"Unexpected regenerated raw certificate: {digest}")
    compressed = zlib.compress(raw, 9)
    manifest.update(uncompressed_bytes=len(raw), compressed_bytes=len(compressed),
                    sha256_uncompressed=digest, sha256_zlib=hashlib.sha256(compressed).hexdigest())
    cert = tmp / "cert.zlib"
    cert.write_bytes(compressed)
    mp = tmp / "manifest.json"
    mp.write_text(json.dumps(manifest))
    subprocess.run([sys.executable, str(root / "verify_pp4_exact.py"),
                    "--certificate", str(cert), "--manifest", str(mp), *sys.argv[1:]], check=True)
