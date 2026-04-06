# IT P1 - Self-Optimizing Cloud Cost Governance Platform

## Discipline
Information Technology (IT)

## Problem Objective
Design and prototype a cloud cost governance platform monitoring resource utilization across a simulated multi-cloud environment (AWS + GCP mock APIs or LocalStack), detecting waste patterns, and autonomously applying right-sizing and scheduling policies. The platform must incorporate a policy-as-code engine with a DSL of your own design. Demonstrate 30%+ simulated cost reduction on a provided usage dataset while maintaining SLA compliance. Include a real-time dashboard.

## Full Solution Blueprint
1. Mock Cloud APIs: Use LocalStack or mock AWS/GCP REST endpoints returning resource utilization data.
2. DSL Design: Design a simple declarative language for cost policies. Example syntax: WHEN cpu_avg < 0.15 FOR 72h THEN resize TO t3.small.
3. Detection Engine: Scan resources against policies. Flag wasteful resources.
4. Remediation Engine: Execute right-sizing, shutdown, or reservation recommendations.
5. Dashboard: Real-time web UI showing cost breakdown, savings, utilization heatmaps.
6. Evaluation: Run on provided usage dataset; show before/after cost comparison.

## Deliverables Package
- Platform prototype
- DSL specification
- cost reduction report
- SLA compliance verification
- dashboard demo

## Rubric Coverage Matrix
| Criterion | Points | Evidence to Produce |
|---|---:|---|
| DSL design quality | 20 | Demonstrate expressive, well-documented grammar, parseable; include metric table, plots, and reproducible run command. |
| Waste detection accuracy | 20 | Demonstrate identifies real waste patterns, low false positives; include metric table, plots, and reproducible run command. |
| Autonomous remediation | 20 | Demonstrate actions taken automatically, not just recommendations; include metric table, plots, and reproducible run command. |
| 30%+ cost reduction demonstrated | 20 | Demonstrate quantitative proof on provided dataset; include metric table, plots, and reproducible run command. |
| SLA compliance maintained | 10 | Demonstrate no sla violations from cost actions; include metric table, plots, and reproducible run command. |
| Dashboard | 10 | Demonstrate real-time, clear visualizations; include metric table, plots, and reproducible run command. |

## Pitfall-Proof Controls (ps pit) 
1. Risk: DSL conflict resolution semantics. Two valid policies can apply to the same resource and recommend contradictory actions (one policy says downsize, another says keep at current size due to a scheduled event). Without formally specified conflict resolution semantics (priority ordering, specificity rules), the DSL produces undefined behavior on real enterprise workloads.
   Control: Define formal policy constraints, runtime budgets, and a safe fallback if synthesis does not converge in time.
2. Risk: Non-linear cloud pricing model integration. Optimizing against on-demand pricing rates ignores reserved instance discounts, committed use contracts, and savings plans. A governance engine that does not model these pricing non-linearities will systematically recommend actions that appear cost-saving but destroy prepaid reservation value.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
3. Risk: Predictive demand-aware remediation. A solution that downsizes a resource based on current utilization without forecasting an imminent load spike will trigger SLA violations. Remediation decisions must incorporate short-horizon demand forecasting, not just historical utilization averages.
   Control: Add explicit hard-constraint checks and reject any candidate output that violates feasibility rules.
4. Risk: Policy completeness guarantees. There must be no resource state not covered by any policy - ungoverned states cause silent unmanaged spending. The DSL must include a completeness checker that verifies every resource state maps to exactly one policy action.
   Control: Define formal policy constraints, runtime budgets, and a safe fallback if synthesis does not converge in time.
5. Risk: Multi-team cost attribution in shared infrastructure. Shared infrastructure (load balancers, networking, managed Kubernetes) cannot be trivially attributed to a single cost owner. The platform must implement a defined cost attribution model for shared resources; without this, governance reports are contested and unused.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.

## Final Acceptance Checklist
- All requested deliverables are present in this folder.
- Every scoring criterion has direct quantitative evidence.
- Every listed pitfall has a mapped control and test.
- Experiments are reproducible from a clean environment.
- Report clearly states assumptions, limits, and future improvements.

