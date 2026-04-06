# IT P2 - Federated Learning Platform for Cross-Organizational Analytics

## Discipline
Information Technology (IT)

## Problem Objective
Build a federated learning orchestration platform enabling 5 simulated organizational data silos to collaboratively train a predictive maintenance model on provided sensor data without sharing raw data. Implement differential privacy (configurable epsilon), secure aggregation, and a Byzantine-fault-tolerant aggregation protocol handling 1 malicious participant without corrupting the global model. Compare global model performance to a centralized baseline.

## Full Solution Blueprint
1. Setup: 5 simulated clients with non-IID partitions of sensor data.
2. Local Training: Each client trains a predictive maintenance model (LSTM or CNN on time-series).
3. DP Noise: Apply Gaussian noise to gradients with configurable epsilon.
4. Secure Aggregation: Implement Shamir secret sharing or simplified secure sum.
5. Byzantine Defense: Implement Krum or trimmed mean. Inject 1 malicious client sending adversarial updates.
6. Comparison: Global FL model accuracy vs. centralized baseline trained on all data.

## Deliverables Package
- Platform code
- privacy budget analysis
- Byzantine tolerance demonstration
- performance comparison report

## Rubric Coverage Matrix
| Criterion | Points | Evidence to Produce |
|---|---:|---|
| Working FL with 5 clients | 20 | Demonstrate correct fedavg/fedprox implementation; include metric table, plots, and reproducible run command. |
| Differential privacy integration | 20 | Demonstrate configurable epsilon; privacy budget tracked; include metric table, plots, and reproducible run command. |
| Secure aggregation | 15 | Demonstrate server doesn't see individual updates; include metric table, plots, and reproducible run command. |
| Byzantine tolerance demonstrated | 25 | Demonstrate 1 malicious client; model not corrupted; include metric table, plots, and reproducible run command. |
| Centralized comparison | 10 | Demonstrate fair accuracy comparison; include metric table, plots, and reproducible run command. |
| Documentation | 10 | Demonstrate clear architecture, privacy analysis; include metric table, plots, and reproducible run command. |

## Pitfall-Proof Controls (ps pit) 
1. Risk: Privacy budget composition across rounds. Differential privacy guarantees compose across training rounds. A per-round epsilon of 0.1 applied over 100 training rounds yields an accumulated epsilon of up to 10 - which is not meaningfully private. The solution must use a rigorous composition theorem (e.g., Rnyi DP) and report the total privacy budget across the full training run.
   Control: Document trust boundaries, prove what metadata leaks, and run adversarial tests against the stated threat model.
2. Risk: Gradient inversion resistance. The Byzantine fault tolerance evaluation addresses gradient poisoning, but gradient inversion attacks - which reconstruct training data from shared gradient updates even without adversarial intent - are a separate threat. The solution must either demonstrate resistance to gradient inversion or justify that the threat is out of scope with a specific argument.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
3. Risk: Cross-silo fairness. A federated model trained with FedAvg will perform well in aggregate but may perform poorly for data silos with non-IID minority class distributions. Per-silo performance metrics must be reported alongside global accuracy.
   Control: Report per-group performance, identify worst-case disparity, and apply mitigation before final scoring.
4. Risk: Communication overhead quantification. Naive federated learning transmits full model gradients each round. For models with millions of parameters, this is communication-prohibitive. The solution must implement gradient compression or quantization and measure the accuracy-communication trade-off.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
5. Risk: Sybil attack in the Byzantine fault test. Testing resilience against one malicious participant out of five is a weaker scenario than one entity controlling multiple pseudonymous participants. The Byzantine evaluation must include at least one Sybil scenario where a single adversary controls multiple federation nodes.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.

## Final Acceptance Checklist
- All requested deliverables are present in this folder.
- Every scoring criterion has direct quantitative evidence.
- Every listed pitfall has a mapped control and test.
- Experiments are reproducible from a clean environment.
- Report clearly states assumptions, limits, and future improvements.

