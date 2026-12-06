# Alpöge–Buckmaster certificate release and independent-verifier audit

**Date:** 2026-12-06  
**Status:** critical reproducibility and verifier-coverage gaps identified by public-source inspection. No certificate was available, no external verifier was executed, and no claim about the underlying blow-up theorem is made.

## 1. Certificate hash is not yet a reproducible commitment

The authors' repository README says the certificate is not included and that it will be released; the paper gives the 64-hex-character string
`3f7a335b84b6c7631742cacc5343dfcd11cf72f5221ff79b2b9268790b4b22c5`.
The authors' README does not specify the hash algorithm, exact serialized bytes, or covered file list. The public submission registry reproduces the same string but does not add those serialization details.

GitHub issue #8 (opened 30 Nov) explicitly asks for:
- the hash algorithm;
- exact serialization and byte encoding;
- the file list covered by the hash, ideally with per-file hashes;
- the verifier for the fifteen `CellSystemCondition` conditions.

A 64-character hexadecimal string is consistent with SHA-256 but does not, by itself, specify SHA-256 or the serialization being hashed. A third-party verifier's choice to use SHA-256 over a file is not an author-published commitment. Therefore do not describe the published fingerprint as independently reproducible until the authors specify the algorithm, serialization, and file set.

Sources:
- Authors' repository README: https://github.com/tristanbuckmaster/navier-stokes
- Public submission record (curator-recorded from GitHub; not submitted by authors): https://clopen.solutions/submissions/navier-stokes-finite-time-blow-up-navier-stokes/v1/
- Authors' issue #8: https://github.com/tristanbuckmaster/navier-stokes/issues/8

## 2. A public independent verifier exists, but is not yet a complete certificate verifier

The third-party repository `JCMax1A1/ns-cert-verifier` supplies a Python/FLINT prototype and dummy certificate. The associated issue #7 documents an initial interval-constructor defect and later fixes it in commit `6a7d031`, with non-point interval tests. The same discussion records remaining limitations.

Important distinctions in its own output:
- `field present` is a structural-presence check, not a mathematical inequality;
- `asserted by input` means the verifier trusts a certificate boolean;
- only checks explicitly labelled as interval-verified are backed by the stated Arb/FLINT enclosure operation.

In particular:
- B3 tree condition checks only that every node has an `N_matrix` key; it does not verify the matrix contents or the required matrix property.
- B4 signs/weights trusts the input flag `V_invertible`; interval checks on the S values do not independently prove that V is invertible.
- The issue's documented coverage map lists important uncovered items: residual norm/threshold, decay and gradient-decay fields, layer decomposition, multiplier density, contraction ratio, multiplier minimum, fixed-point ball, weak-topology closure, top-level symmetries, the S dictionary, adjoint fields, N-matrix contents, and individual d_j values. Treat this as the verifier author's coverage statement, not as an independent exhaustive audit of every current code path.

Sources:
- Issue #7, including the constructor fix, test status and coverage map: https://github.com/tristanbuckmaster/navier-stokes/issues/7
- Verifier source: https://github.com/JCMax1A1/ns-cert-verifier/blob/main/verify_certificate.py
- Verifier tests: https://github.com/JCMax1A1/ns-cert-verifier/blob/main/test_verify_certificate.py

## 3. Source-level precision hazard in the current verifier

The current `verify_certificate.py` implements `Iv.__eq__` by converting both Arb endpoints to Python binary64 floats and comparing those floats:
`float(self.lo) == float(o.lo)` and likewise for the upper endpoint.

That is not a rigorous interval-equality test. Distinct high-precision values can round to the same binary64 float. In particular, the current B4 signs/weights check uses `w == w_star`; a float-rounding collision can therefore make distinct serialized values appear equal. The same equality method is also used by `d_j != 0`, where underflow/rounding can change the result.

The interval constructor defect was fixed in the cited commit, but that fix does not repair this separate float-based equality operation. A future verifier revision should either:
- compare canonical exact input values using exact rational/decimal parsing when the condition is literal equality; or
- formulate the condition as a rigorous Arb enclosure test with an explicitly justified zero/equality criterion.

The accompanying local regression script demonstrates the binary64 collision using Python's Decimal-to-float conversion. It does not execute python-flint or claim a full reproduction of the verifier.

## 4. Verification disposition

| Component | Status |
|---|---|
| Authors' paper/Lean source snapshot | Inspected |
| Certificate bytes | Not public in the inspected authors' repository |
| Published hash algorithm/serialization/file list | Not specified in inspected primary sources |
| Independent third-party verifier | Public prototype exists |
| Interval constructor defect | Reported fixed; direct non-point tests added |
| Float-based `Iv.__eq__` | Present in current source inspected |
| B3 tree matrix property | Only key presence checked |
| V invertibility | Input assertion trusted |
| All Appendix B conditions | Not independently covered by current documented coverage map |
| Real-certificate hash/interval replay | Impossible until the certificate and serialization contract are released |

## 5. Research consequence

Do not treat a green dummy-certificate test suite as a verification of the authors' missing certificate. Once the real data are released, require:
1. author-specified hash algorithm, canonical serialization, and complete file manifest;
2. hash verification before parsing;
3. exact parsing and explicit interval semantics;
4. no trusted certificate booleans for proof-critical facts such as invertibility;
5. checks for every one of the fifteen conditions, with each field mapped to the Lean predicate and Appendix B inequality;
6. adversarial non-point, endpoint, underflow, malformed-schema, and mutation tests;
7. independent replay of the real certificate with a separately reviewed implementation.

This is a reproducibility/verifier audit, not evidence that the Alpöge–Buckmaster theorem is false. The primary mathematical task remains the full certificate-to-profile-to-blow-up proof chain.
