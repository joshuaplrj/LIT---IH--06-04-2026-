# IT P4 - Resilient Multi-Region Data Replication Engine with Consistency Guarantees

## Discipline
Information Technology (IT)

## Problem Objective
Implement a data replication engine maintaining a distributed key-value store across 3 simulated geographic regions with configurable consistency levels (eventual, bounded-staleness, strong). Handle network partitions, detect and resolve conflicts using vector clocks, and log all consistency violations. Benchmark throughput and latency for each consistency level under varying partition durations. Formally classify your system on both the CAP and PACELC theorems.

## Full Solution Blueprint
1. KV Store: Each region runs a key-value store instance (in-memory dict or SQLite).
2. Replication Protocol: Implement async replication for eventual, bounded buffer for bounded-staleness, and Raft consensus for strong consistency.
3. Vector Clocks: Attach vector clock to each write. On conflict detection, log and resolve.
4. Partition Simulation: Introduce artificial network delays/drops between regions.
5. Benchmarks: Throughput (ops/sec) and latency (p50, p99) for each consistency level under varying partition durations.
6. Classification: Formal write-up classifying the system on CAP and PACELC.

## Deliverables Package
- Replication engine
- consistency level benchmarks
- conflict resolution log
- CAP/PACELC classification write-up

## Rubric Coverage Matrix
| Criterion | Points | Evidence to Produce |
|---|---:|---|
| 3 consistency levels implemented | 25 | Demonstrate all three working correctly; include metric table, plots, and reproducible run command. |
| Partition handling | 20 | Demonstrate system behaves correctly during simulated partitions; include metric table, plots, and reproducible run command. |
| Vector clock conflict detection/resolution | 20 | Demonstrate correct implementation; conflicts logged; include metric table, plots, and reproducible run command. |
| Benchmarks | 15 | Demonstrate quantitative throughput/latency per consistency level; include metric table, plots, and reproducible run command. |
| CAP/PACELC classification | 10 | Demonstrate correct, well-reasoned analysis; include metric table, plots, and reproducible run command. |
| Documentation | 10 | Demonstrate architecture diagram, design rationale; include metric table, plots, and reproducible run command. |

## Pitfall-Proof Controls (ps pit) 
1. Risk: Clock skew invalidation of bounded staleness. Bounded staleness guarantees that assume synchronized clocks fail in real cloud deployments where NTP drift between regions can reach tens of milliseconds. The staleness bound must be implemented using logical clocks or physical clocks with explicit drift margins, not assumed-synchronized wall time.
   Control: Evaluate under temporal shift and include adaptive retraining or drift detection with trigger thresholds.
2. Risk: Semantic commutativity in conflict resolution. Vector clocks identify concurrent writes but cannot automatically determine the correct resolution. Last-writer-wins is semantically correct only for commutative updates. For non-commutative operations (e.g., incrementing a counter), automatic LWW produces incorrect merged state. The solution must classify conflict types and apply type-appropriate resolution.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
3. Risk: Split-brain strong consistency. A clean network partition (region A cannot reach region B) is the easy case. The hard case is a split-brain where both regions believe they are the primary and continue accepting writes. Strong consistency mode must be validated under this specific failure scenario, not just clean partition.
   Control: Include explicit fault-injection scenarios for partition and split-brain, then verify expected safety behavior.
4. Risk: Experimental CAP/PACELC verification. Classifying the system on the CAP and PACELC theorems through argument alone is insufficient. The classification must be verified by deliberately injecting network partitions and measuring whether availability or consistency actually degrades in the way claimed.
   Control: Include explicit fault-injection scenarios for partition and split-brain, then verify expected safety behavior.
5. Risk: Atomic multi-field conflict resolution. Resolving field-level conflicts on individual attributes of a multi-field object independently can produce an internally inconsistent merged object (e.g., a valid start_date and a valid end_date that are chronologically inverted after independent merges). Conflict resolution must be atomic at the object level.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.

## Final Acceptance Checklist
- All requested deliverables are present in this folder.
- Every scoring criterion has direct quantitative evidence.
- Every listed pitfall has a mapped control and test.
- Experiments are reproducible from a clean environment.
- Report clearly states assumptions, limits, and future improvements.

