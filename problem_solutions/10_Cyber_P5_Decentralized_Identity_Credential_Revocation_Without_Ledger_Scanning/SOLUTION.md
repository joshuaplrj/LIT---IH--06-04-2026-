# Cyber P5 - Decentralized Identity Credential Revocation Without Ledger Scanning

## Discipline
CSE - Cybersecurity

## Problem Objective
Design and prototype a cryptographic scheme for decentralized identity (DID/VC) credential revocation allowing a verifier to check revocation status in O(1) time without scanning an entire blockchain. The scheme must preserve holder privacy, support batch revocation, and remain secure under a defined threat model. Implement the scheme, provide a formal security argument, and benchmark revocation check latency at scale (1M credentials).

## Full Solution Blueprint
1. Scheme Design: Use RSA accumulator or bilinear accumulator.
2. Revocation: Remove credential's prime factor from accumulator. Batch: remove multiple primes at once.
3. Verification: Verifier checks non-revocation witness against current accumulator value. O(1).
4. Privacy: Holder generates own non-revocation proof without revealing which credential they hold (zero-knowledge proof).
5. Implementation: Python with PyCryptodome for big number arithmetic.
6. Benchmark: 1M credentials; measure accumulator update time, witness generation time, verification time.

## Deliverables Package
- Protocol implementation
- formal security argument
- privacy analysis
- benchmark results

## Rubric Coverage Matrix
| Criterion | Points | Evidence to Produce |
|---|---:|---|
| O(1) revocation check achieved | 25 | Demonstrate constant-time verification demonstrated; include metric table, plots, and reproducible run command. |
| Privacy preservation | 20 | Demonstrate holder privacy maintained; formal argument; include metric table, plots, and reproducible run command. |
| Batch revocation support | 15 | Demonstrate multiple credentials revoked efficiently; include metric table, plots, and reproducible run command. |
| Security argument | 20 | Demonstrate formal threat model; security reduction or proof sketch; include metric table, plots, and reproducible run command. |
| 1M credential benchmark | 10 | Demonstrate scalability demonstrated with numbers; include metric table, plots, and reproducible run command. |
| Implementation quality | 10 | Demonstrate working code; correct cryptographic operations; include metric table, plots, and reproducible run command. |

## Pitfall-Proof Controls (ps pit) 
1. Risk: Epoch-rollover O(1) complexity. Many accumulator schemes achieve O(1) revocation checks within an epoch but require O(n) work to update all outstanding witnesses when an epoch rolls over. Solutions must demonstrate constant-time performance across epoch boundaries, not just within a single epoch.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
2. Risk: Batch revocation and witness freshness. A naive batch revocation update invalidates all outstanding witness proofs, forcing all credential holders to fetch new witnesses simultaneously - a thundering-herd denial-of-service vector. The protocol must support non-invalidating batch updates.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
3. Risk: Colluding issuer-verifier privacy. Many ZKP-based revocation schemes assume the issuer and verifier are non-colluding. In enterprise deployments (e.g., a university issuing diplomas and an employer verifying them) collusion is plausible. The privacy analysis must explicitly address this threat model.
   Control: Document trust boundaries, prove what metadata leaks, and run adversarial tests against the stated threat model.
4. Risk: Update propagation scalability. Measuring only check latency at 1 million credentials is insufficient. Revocation update propagation (how long until all verifiers have the new accumulator value) must also be benchmarked - an O(1) check with O(n) propagation delay is not practically usable.
   Control: Instrument end-to-end timestamps and add automated SLA tests that fail when latency budgets are exceeded.
5. Risk: Trusted setup security degradation. Many accumulator constructions require a trusted setup ceremony; if the setup is compromised, all security guarantees collapse. The formal security argument must state the setup assumption explicitly and address the consequence of setup compromise.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.

## Final Acceptance Checklist
- All requested deliverables are present in this folder.
- Every scoring criterion has direct quantitative evidence.
- Every listed pitfall has a mapped control and test.
- Experiments are reproducible from a clean environment.
- Report clearly states assumptions, limits, and future improvements.

