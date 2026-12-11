# Batch 4: Problems 31–40

Ten exact results, with the complete proof texts in Chinese and the computational companions used to check the finite arguments. The numbering is the project's working catalogue. The notes do **not** claim that the fixed instances were previously open, or that these values or bounds have historical priority.

| No. | Result and definition used | Proof |
| --- | --- | --- |
| 31 | regHT(5) = 16, with zero allowed | [Proof](R4_31_regHT5_exact_proof_UTF8.md) |
| 32 | FC2(2,3) = 143 for nonnegative function values; general exact formula for n ≥ 3 | [Proof](R4_32_FC2_exact_proof_UTF8.md) |
| 33 | ST3(2) = 5 for pairwise distinct parameters | [Proof](R4_33_ST3_2_exact_proof_UTF8.md) |
| 34 | PP4(2) = 8 with bounded integer fibres | [Proof](R4_34_PP4_2_exact_proof_UTF8.md) |
| 35 | TS(1): maximum bad length 22; minimum forcing length 23 | [Proof](R4_35_TS1_exact_proof_UTF8.md) |
| 36 | Limited PNS(4) = 12,681 for the indexed-term windows in §20.30 of *Large Number Theory* (2026-08-30); not the continuous-interval definition in [FOM 179](https://fomarchive.ugent.be/2003-June/006781.html) | [Proof](R4_36_PNS4_exact_proof_UTF8.md) |
| 37 | BRS₃(6): exact operation count 2f(f(g(g(g(2))))), where f(t) = 2ᵗ(t + 2) − 1 and g(t) is t iterations of f starting at t + 1 | [Proof](R4_37_BRS3_6_exact_proof_UTF8.md) |
| 38 | FAD(2,4) = 5 under strict regressiveness | [Proof](R4_38_FAD2_4_exact_proof_UTF8.md) |
| 39 | DGR₁(1,1,3) = 6 as a closed endpoint (seven labels force the result) | [Proof](R4_39_DGR1_1_1_3_exact_proof_UTF8.md) |
| 40 | CD(1,2) = 6 | [Proof](R4_40_CD1_2_exact_proof_UTF8.md) |

## Reproduction

In this directory, run `python3 run_all.py` with Python 3.10 or later and a C++17 compiler supporting OpenMP. Leave assertions enabled. The checker writes results to `checks/`. For PP4 it regenerates a certificate with the published enumerator and verifies every witness with the separate C++ checker. The regenerated uncompressed certificate has the same SHA-256 as the original manuscript archive and covers all 36,718,750 cases; no large binary download is required. The finite checks support the proofs; they do not replace the general arguments in the notes.

## Problems 41–50

No problems from the next batch have been assigned these numbers as completed results. Candidate bounds are not counted as solutions or assigned numbers here.
