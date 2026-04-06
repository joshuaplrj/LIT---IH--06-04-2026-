# MBA P2 - Supply Chain Resilience Redesign Using Network Optimization Under Geopolitical Risk

## Discipline
Master of Business Administration (MBA)

## Problem Objective
A global electronics manufacturer (case data: 12 tier-1 suppliers, 8 production sites, 35 distribution centers across 20 countries) suffered $400M in losses during a geopolitical disruption. Using quantitative supply chain network optimization (facility location + inventory routing in Excel Solver or Python PuLP), redesign the network to minimize total landed cost while keeping maximum risk exposure (supplier geographic concentration index) below a defined threshold. Perform sensitivity analysis on 3 geopolitical scenarios and visualize a risk-cost frontier.

## Full Solution Blueprint
1. Model: Mixed-integer LP in PuLP or Excel Solver. Decision variables: flow quantities, facility open/close.
2. Cost Function: Transport + production + inventory + tariff costs.
3. Risk Constraint: GCI < threshold for each geographic region.
4. 3 Scenarios: Vary tariffs, border closures, demand shifts for geopolitical scenarios.
5. Frontier: Solve for multiple GCI thresholds; plot cost vs. risk.
6. Recommendation: 2-page memo with optimal network redesign.

## Deliverables Package
- Optimization model file
- risk-cost frontier chart
- redesigned network map
- scenario sensitivity analysis
- recommendation memo (2 pages)

## Rubric Coverage Matrix
| Criterion | Points | Evidence to Produce |
|---|---:|---|
| Optimization model correctness | 25 | Demonstrate proper formulation; feasible solutions; include metric table, plots, and reproducible run command. |
| 3 geopolitical scenarios | 20 | Demonstrate distinct, realistic scenarios; include metric table, plots, and reproducible run command. |
| Risk-cost frontier | 20 | Demonstrate clear pareto trade-off visualization; include metric table, plots, and reproducible run command. |
| Network redesign map | 15 | Demonstrate visualized geographic changes; include metric table, plots, and reproducible run command. |
| Sensitivity analysis | 10 | Demonstrate parameter sensitivity clearly shown; include metric table, plots, and reproducible run command. |
| Recommendation memo quality | 10 | Demonstrate concise; actionable; data-driven; include metric table, plots, and reproducible run command. |

## Pitfall-Proof Controls (ps pit) 
1. Risk: Second-tier supplier concentration risk. A direct supplier in a low-risk country may source critical sub-components from a high-risk concentrated geography. First-tier supplier diversification without second-tier visibility creates hidden concentration risk that the optimization model must explicitly capture using sub-tier data.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
2. Risk: Correlated geopolitical scenario modeling. A US-China trade escalation and a South Asian manufacturing disruption may be positively correlated during a global economic downturn. Treating them as independent scenarios underestimates joint exposure; the scenario model must include at least one correlated multi-region disruption scenario.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
3. Risk: Dormant supplier relationship holding cost. A resilient supply chain requires maintaining active relationships with backup suppliers who may never be activated - qualification costs, minimum order commitments, and engineering support for dormant sources. These holding costs must be included in the risk-cost frontier; omitting them overstates the attractiveness of diversification.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
4. Risk: Component obsolescence cap on strategic stockpiling. Electronic components have technological obsolescence half-lives measured in 12-36 months. Strategic inventory buffers for fast-obsoleting components have a maximum viable depth; the model must enforce a component-specific maximum stockpile depth constraint.
   Control: Add explicit hard-constraint checks and reject any candidate output that violates feasibility rules.
5. Risk: Lead-time criticality weighting in concentration index. A geographic concentration index weighted by volume share underestimates the resilience impact of sole-sourced long-lead-time components, which can create bottlenecks disproportionate to their volume contribution. The index must weight suppliers by lead-time criticality, not just procurement volume.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.

## Final Acceptance Checklist
- All requested deliverables are present in this folder.
- Every scoring criterion has direct quantitative evidence.
- Every listed pitfall has a mapped control and test.
- Experiments are reproducible from a clean environment.
- Report clearly states assumptions, limits, and future improvements.

