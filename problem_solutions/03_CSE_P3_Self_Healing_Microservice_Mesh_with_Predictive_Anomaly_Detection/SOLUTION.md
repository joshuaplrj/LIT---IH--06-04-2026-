# CSE P3 - Self-Healing Microservice Mesh with Predictive Anomaly Detection

## Discipline
Computer Science & Engineering (CSE)

## Problem Objective
Build a microservice orchestration layer (simulated with Docker Compose or mock services) embedding an LSTM-based anomaly detector on service latency and error rate streams. When an anomaly is predicted with >85% confidence, the system must autonomously reroute traffic, scale replicas, or restart pods before user-visible failure. Demonstrate 3 distinct fault injection scenarios and measure Mean Time to Recovery (MTTR) with and without the predictive layer.

## Full Solution Blueprint
1. Service Setup: Docker Compose with 4-6 mock services (API gateway, auth, order, inventory, payment, notification). Each service exposes health endpoints and emits latency/error metrics.
2. Metrics Collection: Prometheus scraping service metrics every 5s. Stream into LSTM model.
3. LSTM Model: Train on baseline healthy behavior (5-10 min of normal operation). Sliding window of last N time steps  predict next step. Anomaly = |predicted - actual| > threshold.
4. Healing Controller: On anomaly detection with >85% confidence: (a) reroute traffic via load balancer, (b) scale up replicas, (c) restart unhealthy pod.
5. Fault Injection: (a) Latency injection (add 5s delay), (b) Error injection (return 500 errors), (c) Resource exhaustion (memory/CPU stress).
6. MTTR Measurement: Run each fault with and without predictive layer. Record detection time, healing time, total recovery time.

## Deliverables Package
- Code
- fault injection test report
- MTTR comparison chart
- architecture diagram

## Rubric Coverage Matrix
| Criterion | Points | Evidence to Produce |
|---|---:|---|
| Working microservice setup | 15 | Demonstrate at least 3 distinct services with inter-service calls; include metric table, plots, and reproducible run command. |
| LSTM anomaly detection | 25 | Demonstrate trained model; demonstrated prediction accuracy; >85% confidence; include metric table, plots, and reproducible run command. |
| Autonomous healing actions | 20 | Demonstrate at least 2 distinct healing actions triggered automatically; include metric table, plots, and reproducible run command. |
| 3 fault injection scenarios | 20 | Demonstrate distinct fault types; clearly documented; include metric table, plots, and reproducible run command. |
| MTTR comparison | 10 | Demonstrate quantitative before/after chart; include metric table, plots, and reproducible run command. |
| Architecture diagram | 10 | Demonstrate clear system architecture; include metric table, plots, and reproducible run command. |

## Pitfall-Proof Controls (ps pit) 
1. Risk: False positive rate at realistic base rates. An 85% confidence threshold sounds strong, but in a healthy system where failures occur in perhaps 1% of windows, that threshold still produces a high absolute false positive rate. Solutions must report precision and recall at the actual failure base rate, not on a balanced test set.
   Control: Calibrate thresholds on imbalanced validation data and report precision, recall, and FPR with confidence intervals.
2. Risk: Non-stationary traffic distribution. An LSTM trained on steady-state traffic will pathologically flag legitimate traffic spikes (flash sales, batch jobs) as precursors to failure. The model must be trained and evaluated under traffic distribution shifts.
   Control: Evaluate under temporal shift and include adaptive retraining or drift detection with trigger thresholds.
3. Risk: Cascading failure injection. All three fault scenarios must include at least one cascading fault where the initial degradation of Service A causes load redistribution that degrades Service B. Single-service fault injection does not test the rerouting logic under realistic failure conditions.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
4. Risk: Rerouting feedback loops. Redirecting traffic away from a degraded service toward healthy replicas can overload those replicas, creating a secondary fault. The remediation logic must model downstream load impact before executing rerouting decisions.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
5. Risk: Idempotent healing actions. If the anomaly detector fires repeatedly on the same fault window, it may trigger multiple pod restarts or redundant replica spin-ups. Healing actions must be idempotent; unguarded repeated execution is a failure amplifier.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.

## Final Acceptance Checklist
- All requested deliverables are present in this folder.
- Every scoring criterion has direct quantitative evidence.
- Every listed pitfall has a mapped control and test.
- Experiments are reproducible from a clean environment.
- Report clearly states assumptions, limits, and future improvements.

