# MBA P5 - Organizational Ambidexterity Design for a Corporate Innovation Lab

## Discipline
Master of Business Administration (MBA)

## Problem Objective
A Fortune 500 conglomerate (case profile provided) wants a corporate innovation lab simultaneously exploiting existing capabilities (incremental innovation: 70%) and exploring disruptive opportunities (radical innovation: 30%). Design the lab's governance structure, resource allocation mechanism, talent management model, and an innovation accounting framework (Eric Ries extended with your own KPIs). Build a Monte Carlo simulation estimating the probability distribution of innovation portfolio ROI over 5 years under 3 management styles. Present a final recommendation and implementation roadmap.

## Full Solution Blueprint
1. Governance Design: Define org structure, decision rights, escalation paths, board composition.
2. Resource Allocation: Innovation fund allocation mechanism (70/30 split with rebalancing rules).
3. Talent Model: Rotation programs, incentive structures, skills for explore vs. exploit teams.
4. Innovation Accounting: Define 5-8 KPIs blending Lean Startup with custom metrics.
5. Monte Carlo Simulation: Model 10-20 innovation projects. Each has P(success), time-to-revenue, expected ROI - all as distributions. Simulate 10,000 iterations per management style.
6. Roadmap: 5-year implementation plan with milestones and decision gates.

## Deliverables Package
- Governance design document
- innovation KPI framework
- Monte Carlo ROI model
- 5-year roadmap
- executive pitch deck (6 slides)

## Rubric Coverage Matrix
| Criterion | Points | Evidence to Produce |
|---|---:|---|
| Governance design quality | 20 | Demonstrate detailed; realistic org structure; include metric table, plots, and reproducible run command. |
| Innovation KPI framework | 20 | Demonstrate beyond standard lean startup; thoughtful kpis; include metric table, plots, and reproducible run command. |
| Monte Carlo ROI model | 25 | Demonstrate proper simulation; distributional output; 3 management styles; include metric table, plots, and reproducible run command. |
| Resource allocation mechanism | 10 | Demonstrate clear 70/30 logic with rebalancing; include metric table, plots, and reproducible run command. |
| 5-year roadmap | 15 | Demonstrate phased; milestones; decision gates; include metric table, plots, and reproducible run command. |
| Executive pitch deck | 10 | Demonstrate 6 slides; compelling; data-driven; include metric table, plots, and reproducible run command. |

## Pitfall-Proof Controls (ps pit) 
1. Risk: Real options justification for the 70/30 split. Adopting a 70/30 exploitation/exploration ratio because it is an industry convention does not constitute a strategy recommendation - the optimal split is a function of the parent company's specific growth option set, competitive position, and cost of capital. The recommendation must be justified through a real options model or explicit sensitivity analysis, not benchmark analogy.
   Control: Use fair budgets, fixed seeds, and identical data splits; publish scripts so every baseline is reproducible.
2. Risk: Legal, IP, and compliance boundary design. Many innovation labs inadvertently create regulatory and IP exposure for the parent company (e.g., using open-source components incompatibly licensed with the parent's commercial products, or conducting activities that constitute regulated financial experimentation). The governance structure must explicitly specify how legal, IP ownership, and compliance boundaries between the lab and the parent are managed.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
3. Risk: Failure mode KPIs alongside success metrics. Tracking only innovation accounting success metrics (validated learning cycles, experiments run) creates survivorship bias in the lab's performance narrative. The KPI framework must include early fatal flaw detection metrics - the rate at which projects are correctly killed before consuming further investment, not just the rate of projects that advance.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
4. Risk: Intra-portfolio correlation structure in Monte Carlo. If multiple projects in the portfolio share a common underlying technology assumption (e.g., five AI-based products all depending on a proprietary data source that could be regulated away), they are correlated - joint failure is more likely than independence would suggest. Treating projects as independent in the Monte Carlo simulation overestimates portfolio diversification benefits.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
5. Risk: Gate decision rights specification. A staged-gate process where the parent conglomerate controls all go/no-go decisions using financial metrics designed for mature businesses will systematically kill exploratory projects before they have generated sufficient evidence. The governance structure must specify which gate decisions are made by the lab, which require parent approval, and which financial metrics are permissible at each gate stage.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.

## Final Acceptance Checklist
- All requested deliverables are present in this folder.
- Every scoring criterion has direct quantitative evidence.
- Every listed pitfall has a mapped control and test.
- Experiments are reproducible from a clean environment.
- Report clearly states assumptions, limits, and future improvements.

