# MBA P3 - Dynamic Pricing Strategy and Market Simulation for a SaaS Platform Launch

## Discipline
Master of Business Administration (MBA)

## Problem Objective
A B2B SaaS startup (provided data: 3 customer segments, willingness-to-pay distributions, 4 competitor price points, churn rates) must set its pricing architecture for launch. Build a system dynamics model simulating 24-month market share, revenue, and CAC:LTV evolution under 4 pricing strategies: freemium, value-based tiered, penetration, and outcome-based. Identify the dominant strategy for 3 market entry scenarios (fast market, slow market, competitive attack). Include a conjoint analysis design to validate willingness-to-pay assumptions.

## Full Solution Blueprint
1. System Dynamics Model: Build stock-flow model with customer segments, pricing levers, competitive dynamics.
2. 4 Pricing Strategies: Parameterize model for each strategy.
3. 3 Market Scenarios: Fast growth, slow growth, competitive attack. Adjust parameters.
4. Simulation: 24-month simulation for each strategy - scenario = 12 runs.
5. Conjoint Design: Design CBC survey with price, features, support levels as attributes.
6. Analysis: Identify dominant strategy per scenario; contingency triggers for switching.

## Deliverables Package
- System dynamics model
- simulation output charts
- conjoint analysis design
- strategy recommendation with contingency triggers

## Rubric Coverage Matrix
| Criterion | Points | Evidence to Produce |
|---|---:|---|
| System dynamics model quality | 25 | Demonstrate realistic feedback loops; proper stock-flow; include metric table, plots, and reproducible run command. |
| 4 strategies - 3 scenarios simulated | 20 | Demonstrate all 12 combinations run; include metric table, plots, and reproducible run command. |
| Simulation output analysis | 20 | Demonstrate revenue, market share, cac:ltv insights; include metric table, plots, and reproducible run command. |
| Conjoint analysis design | 15 | Demonstrate proper attribute selection; orthogonal design; include metric table, plots, and reproducible run command. |
| Strategy recommendation | 10 | Demonstrate data-driven; contingency triggers specified; include metric table, plots, and reproducible run command. |
| Documentation | 10 | Demonstrate clear model assumptions and limitations; include metric table, plots, and reproducible run command. |

## Pitfall-Proof Controls (ps pit) 
1. Risk: Asymmetric price elasticity in churn feedback loops. Churn triggered by price increases is far faster and larger in magnitude than customer recovery from price decreases. Most system dynamics models use a symmetric price elasticity assumption, which systematically overestimates the reversibility of pricing mistakes and produces over-confident strategy comparisons.
   Control: Use fair budgets, fixed seeds, and identical data splits; publish scripts so every baseline is reproducible.
2. Risk: Context effects in conjoint study design. Presenting all four pricing strategies to the same respondent in sequence allows anchoring on the cheapest option and contrast effects between strategies. The conjoint study must randomize strategy presentation order and use a between-subjects design for any direct strategy comparison.
   Control: Use fair budgets, fixed seeds, and identical data splits; publish scripts so every baseline is reproducible.
3. Risk: Cohort-based retention curves, not steady-state churn rates. Early cohorts of SaaS customers have systematically higher churn than mature cohorts. Using a steady-state average churn rate for LTV projections during the launch phase overestimates customer lifetime value for all cohorts acquired in the first 12 months.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
4. Risk: Competitive entry dynamics in the 24-month simulation. A competitor entering at month 12 with a lower price point completely dominates the strategy ranking - strategies optimal in a monopoly market may be catastrophically suboptimal under competitive entry. The simulation must include at least one competitive entry scenario with a defined timing and pricing assumption.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
5. Risk: Freemium conversion rate benchmarking. Freemium models are routinely modeled with optimistic free-to-paid conversion rates (5-15%) when empirical SaaS benchmarks typically show 1-5% for B2B products. The model must use conversion rate assumptions grounded in comparables; optimistic assumptions inflate freemium revenue projections to unrecognizable levels.
   Control: Use fair budgets, fixed seeds, and identical data splits; publish scripts so every baseline is reproducible.

## Final Acceptance Checklist
- All requested deliverables are present in this folder.
- Every scoring criterion has direct quantitative evidence.
- Every listed pitfall has a mapped control and test.
- Experiments are reproducible from a clean environment.
- Report clearly states assumptions, limits, and future improvements.

