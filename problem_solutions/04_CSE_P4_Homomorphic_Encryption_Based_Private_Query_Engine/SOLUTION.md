# CSE P4 - Homomorphic Encryption-Based Private Query Engine

## Discipline
Computer Science & Engineering (CSE)

## Problem Objective
Implement a prototype query engine allowing a client to issue SQL-like SELECT and aggregate queries over an encrypted database on an untrusted server, using Partially Homomorphic Encryption (PHE). The server must never see plaintext data. Benchmark performance overhead against an unencrypted baseline and provide correctness proofs for at least two aggregate functions.

## Full Solution Blueprint
1. Encryption Layer: Use Paillier (python-paillier library) for additive homomorphism.
2. Database: SQLite or PostgreSQL storing only ciphertexts.
3. Client: Encrypts data before upload; encrypts query parameters; decrypts results.
4. Server Query Engine: Processes encrypted queries - SUM via ciphertext multiplication, COUNT via counting rows, WHERE via deterministic encryption matching.
5. Correctness Proofs: For SUM: show Dec(Enc(a)  Enc(b)) = a + b by Paillier homomorphic property. For COUNT: show it reduces to SUM of 1s.
6. Benchmark: Compare query latency and throughput for encrypted vs. unencrypted baseline.

## Deliverables Package
- Working prototype
- threat model document
- performance overhead report
- correctness proof sketches

## Rubric Coverage Matrix
| Criterion | Points | Evidence to Produce |
|---|---:|---|
| Working prototype with encrypted queries | 25 | Demonstrate at least select and 2 aggregates working; include metric table, plots, and reproducible run command. |
| Server never sees plaintext | 20 | Demonstrate clear separation; threat model documented; include metric table, plots, and reproducible run command. |
| Correctness proofs for aggregates | 20 | Demonstrate mathematical proof sketches, not just "it works"; include metric table, plots, and reproducible run command. |
| Performance benchmark | 15 | Demonstrate quantitative overhead comparison; include metric table, plots, and reproducible run command. |
| Threat model document | 10 | Demonstrate attack scenarios, trust assumptions; include metric table, plots, and reproducible run command. |
| Code quality and documentation | 10 | Demonstrate clean, readable, well-structured; include metric table, plots, and reproducible run command. |

## Pitfall-Proof Controls (ps pit) 
1. Risk: Plaintext space overflow in aggregates. PHE schemes operate over a finite integer ring. A SUM over a large dataset can wrap modularly, producing an incorrect decrypted result that still passes format checks. Solutions must include overflow detection or demonstrate that the plaintext space is sized correctly for the dataset range.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
2. Risk: Threat model adversary strength. Most implementations defend against an honest-but-curious server (passive adversary). A solution that claims security but only models passive adversaries has not addressed the stronger active adversary who can submit malformed queries to learn information through error responses.
   Control: Document trust boundaries, prove what metadata leaks, and run adversarial tests against the stated threat model.
3. Risk: End-to-end overhead, not just crypto overhead. Ciphertexts are orders of magnitude larger than plaintexts. The dominant performance overhead in deployed HE systems is often network transmission of ciphertext blobs, not encryption/decryption time. Reporting only compute overhead is a systematic undercount.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
4. Risk: NULL and edge-case SQL semantics. SQL aggregate functions have specific NULL-handling semantics (COUNT(*) vs COUNT(column), SUM with nulls). Homomorphically encoding NULL is non-trivial and most prototypes silently drop or mishandle these cases - breaking correctness for real query workloads.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
5. Risk: Key management architecture. A functional HE prototype without a described key distribution and rotation mechanism is not a deployable system. The threat model document must address what happens when the client's private key is compromised.
   Control: Document trust boundaries, prove what metadata leaks, and run adversarial tests against the stated threat model.

## Final Acceptance Checklist
- All requested deliverables are present in this folder.
- Every scoring criterion has direct quantitative evidence.
- Every listed pitfall has a mapped control and test.
- Experiments are reproducible from a clean environment.
- Report clearly states assumptions, limits, and future improvements.

