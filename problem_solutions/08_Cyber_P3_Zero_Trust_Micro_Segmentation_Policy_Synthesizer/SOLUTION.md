# Cyber P3 - Zero-Trust Micro-Segmentation Policy Synthesizer

## Discipline
CSE - Cybersecurity

## Problem Objective
Build a system that observes network flow logs from a simulated enterprise (100 hosts, 10 services) and automatically synthesizes minimal Zero-Trust micro-segmentation firewall policies using formal methods (SMT solver or constraint programming). Synthesized policies must provably block all identified lateral movement paths from 10 attacker pivot scenarios while minimizing the number of deny rules. Validate policies against a network emulator.

## Full Solution Blueprint
1. Flow Log Analysis: Parse network flow logs to identify legitimate communication patterns (source, destination, port, protocol, frequency).
2. Baseline Policy Generation: Allow observed flows; deny everything else (default-deny).
3. Attack Graph Construction: For each of 10 pivot scenarios, compute reachability from attacker start to target.
4. SMT-Based Minimization: Encode as: minimize |rules| subject to (a) all legitimate flows allowed, (b) all 10 lateral movement paths blocked.
5. Validation: Deploy synthesized policies in network emulator; verify legitimate traffic passes and attack paths are blocked.

## Deliverables Package
- Synthesis engine
- formal policy specification
- validation results
- policy minimality proof sketch

## Rubric Coverage Matrix
| Criterion | Points | Evidence to Produce |
|---|---:|---|
| Flow log analysis and baseline policy | 15 | Demonstrate correct identification of legitimate flows; include metric table, plots, and reproducible run command. |
| Formal method integration (SMT/CP) | 25 | Demonstrate not just hand-written rules; solver-generated; include metric table, plots, and reproducible run command. |
| Policy minimality argument | 20 | Demonstrate proof or evidence of minimal rule set; include metric table, plots, and reproducible run command. |
| 10 lateral movement scenarios blocked | 25 | Demonstrate all paths verified as blocked; include metric table, plots, and reproducible run command. |
| Validation results | 15 | Demonstrate tested in emulator or simulation; include metric table, plots, and reproducible run command. |

## Pitfall-Proof Controls (ps pit) 
1. Risk: Policy stale-on-deployment. The synthesized policy reflects the communication patterns observed during the learning window. A solution must address how the policy updates when a new application feature introduces new legitimate communication paths - without requiring a full re-synthesis cycle that causes temporary policy gaps.
   Control: Define formal policy constraints, runtime budgets, and a safe fallback if synthesis does not converge in time.
2. Risk: SMT solver scalability with bounded runtime. For 100 hosts, the constraint space can produce SMT problems that take hours to solve. The solution must define a maximum runtime budget and a fallback behavior (fail-closed or use the previous valid policy) for cases where the solver does not converge in time.
   Control: Add explicit hard-constraint checks and reject any candidate output that violates feasibility rules.
3. Risk: Minimality proof complexity. Proving that a deny-rule set is minimal (no rule can be removed without opening an attacker path) is co-NP-hard in the general case. The solution must implement an efficient approximation algorithm and demonstrate that its minimality claim is computationally tractable, not just asserted.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
4. Risk: Ephemeral service policy coverage. Containerized and serverless services have lifetimes measured in seconds to minutes. The policy synthesis loop must handle these ephemeral endpoints correctly; solutions designed for long-lived hosts silently leave ephemeral services unregulated.
   Control: Define formal policy constraints, runtime budgets, and a safe fallback if synthesis does not converge in time.
5. Risk: Non-trivial attacker paths. The 10 pivot paths used to validate the policy must each require at least 3 lateral hops. Paths that are direct single-hop connections represent trivial segmentation failures that any basic firewall rule would address; they do not test the policy synthesizer's ability to reason about multi-step attack chains.
   Control: Define formal policy constraints, runtime budgets, and a safe fallback if synthesis does not converge in time.

## Final Acceptance Checklist
- All requested deliverables are present in this folder.
- Every scoring criterion has direct quantitative evidence.
- Every listed pitfall has a mapped control and test.
- Experiments are reproducible from a clean environment.
- Report clearly states assumptions, limits, and future improvements.

