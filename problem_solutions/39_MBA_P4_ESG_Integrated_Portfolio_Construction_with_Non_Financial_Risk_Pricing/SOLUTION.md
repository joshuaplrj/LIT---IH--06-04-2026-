# MBA P4 - ESG-Integrated Portfolio Construction with Non-Financial Risk Pricing

## Discipline
Master of Business Administration (MBA)

## Problem Objective
Using a provided dataset of 80 listed companies (financial ratios, ESG scores, carbon trajectories, governance incident logs), construct 3 equity portfolios: (a) pure Markowitz mean-variance efficient, (b) ESG-screened with a custom materiality weighting methodology, (c) a novel ESG-momentum strategy. Back-test all 3 over a simulated 5-year period. Quantify the ESG alpha or cost, analyze resilience during 2 crisis periods in the data, and critically evaluate greenwashing risk in ESG scoring methodologies.

## Full Solution Blueprint
1. Data Preparation: 80 stocks with financial ratios, ESG scores, carbon data. 5-year simulation.
2. Portfolio A (Markowitz): Mean-variance optimization. Monthly rebalancing.
3. Portfolio B (ESG-Screened): Exclude bottom 20% ESG. Optimize remaining.
4. Portfolio C (ESG-Momentum): Overweight stocks with largest ESG score improvement.
5. Backtest: Sharpe ratio, max drawdown, annualized return for each portfolio.
6. Crisis Analysis: Performance during 2 crisis periods in data.
7. Greenwashing Critique: Analyze ESG score methodology limitations.

## Deliverables Package
- Portfolio model
- back-test results
- ESG alpha analysis
- greenwashing critique
- investor presentation (5 slides)

## Rubric Coverage Matrix
| Criterion | Points | Evidence to Produce |
|---|---:|---|
| 3 portfolios correctly constructed | 20 | Demonstrate proper optimization; realistic constraints; include metric table, plots, and reproducible run command. |
| 5-year backtest rigor | 20 | Demonstrate no look-ahead bias; transaction costs considered; include metric table, plots, and reproducible run command. |
| ESG alpha/cost quantified | 20 | Demonstrate clear performance attribution; include metric table, plots, and reproducible run command. |
| Crisis resilience analysis | 15 | Demonstrate performance during stress periods; include metric table, plots, and reproducible run command. |
| Greenwashing critique depth | 15 | Demonstrate substantive; cites real methodology issues; include metric table, plots, and reproducible run command. |
| Investor presentation quality | 10 | Demonstrate compelling; professional; data-driven; include metric table, plots, and reproducible run command. |

## Pitfall-Proof Controls (ps pit) 
1. Risk: Formal materiality framework derivation. An ESG materiality weighting derived from judgment alone is indistinguishable from arbitrary ESG cherry-picking. The materiality weights must be derived from a formal, published framework (SASB Materiality Map, GRI Sector Standards, or equivalent) and the derivation must be documented and reproducible.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
2. Risk: Multi-factor attribution of ESG momentum alpha. ESG momentum may be a disguised expression of the standard quality factor (improving ESG scores correlate with improving earnings quality) or the momentum factor. The return attribution of the ESG momentum portfolio must include a multi-factor regression (market, size, value, momentum, quality) to isolate the ESG-specific alpha component.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
3. Risk: Quantitative greenwashing test. A qualitative discussion of greenwashing limitations is insufficient. The analysis must apply a quantitative test: comparing ESG score changes against independently verifiable outcome data (actual Scope 1 emissions, employee turnover rates, board independence ratios) for a sample of high-score-improvement companies.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
4. Risk: Maximum drawdown analysis during market stress periods. ESG proponents specifically claim downside protection during market stress. This claim requires evaluation of portfolio performance during the 3-5 worst market periods in the backtest window (e.g., COVID crash of Q1 2020, rate shock of Q1 2022), not just on Sharpe ratio over the full backtest period.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
5. Risk: Point-in-time ESG score data (no look-ahead bias). Current ESG databases frequently contain retroactively revised scores. A backtest using current-day score history is corrupted by look-ahead bias - the model effectively "knew" ESG scores that were only available after the investment period. The backtest must use a point-in-time ESG data construct.
   Control: Use strict time-ordered splits and point-in-time features to avoid leakage.

## Final Acceptance Checklist
- All requested deliverables are present in this folder.
- Every scoring criterion has direct quantitative evidence.
- Every listed pitfall has a mapped control and test.
- Experiments are reproducible from a clean environment.
- Report clearly states assumptions, limits, and future improvements.

