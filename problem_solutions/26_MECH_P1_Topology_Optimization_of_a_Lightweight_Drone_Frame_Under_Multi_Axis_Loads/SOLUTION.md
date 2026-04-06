# MECH P1 - Topology Optimization of a Lightweight Drone Frame Under Multi-Axis Loads

## Discipline
Mechanical Engineering (MECH)

## Problem Objective
Perform topology optimization of a quadcopter frame using the SIMP method in Python (TopOpt or custom FEA) or MATLAB. The frame must support a 2 kg payload, withstand 4g acceleration loads in all three axes simultaneously, achieve minimum compliance, and reduce mass by at least 40% vs. a solid baseline within the design domain. Validate structural integrity with a von Mises stress FEA check and discuss manufacturability via FDM 3D printing.

## Full Solution Blueprint
1. Design Domain: Define bounding box (e.g., 300mm - 300mm - 50mm). Fixed nodes at motor mounts and payload.
2. SIMP Optimization: Use TopOpt library or custom 2D/3D FEA in Python/MATLAB. Volume fraction target: 60% (40% mass reduction).
3. Multi-Axis Loading: Apply 4g loads in X, Y, Z simultaneously as a combined load case.
4. FEA Validation: Extract optimized geometry; run full FEA with material properties; check von Mises stress.
5. Manufacturability: Discuss orientation for FDM printing; identify overhang issues; suggest design modifications.

## Deliverables Package
- Optimization code
- optimized geometry
- FEA stress validation
- mass reduction report
- manufacturability discussion

## Rubric Coverage Matrix
| Criterion | Points | Evidence to Produce |
|---|---:|---|
| SIMP implementation correct | 25 | Demonstrate convergence; proper penalization; include metric table, plots, and reproducible run command. |
| Multi-axis 4g loading handled | 15 | Demonstrate combined load case, not separate; include metric table, plots, and reproducible run command. |
| 40%+ mass reduction achieved | 20 | Demonstrate clear before/after mass comparison; include metric table, plots, and reproducible run command. |
| FEA stress validation | 20 | Demonstrate von mises stress below yield; fos stated; include metric table, plots, and reproducible run command. |
| Manufacturability discussion | 10 | Demonstrate practical fdm considerations; include metric table, plots, and reproducible run command. |
| Documentation | 10 | Demonstrate clear design rationale; optimization history; include metric table, plots, and reproducible run command. |

## Pitfall-Proof Controls (ps pit) 
1. Risk: Minimum feature size enforcement. Topology optimization without minimum member thickness constraints produces structures with infinitely thin struts that are geometrically valid in the model but unprintable. Enforcing a minimum printable feature size changes the optimized topology substantially and must be incorporated as a hard constraint, not an afterthought filter.
   Control: Add explicit hard-constraint checks and reject any candidate output that violates feasibility rules.
2. Risk: FDM overhang constraint integration. Overhanging features beyond ~45 require support structures that add weight and may be geometrically irremovable from lattice interiors. The optimization must incorporate a printability constraint for the chosen build orientation, not assume post-hoc support removal is always feasible.
   Control: Add explicit hard-constraint checks and reject any candidate output that violates feasibility rules.
3. Risk: Motor excitation frequency avoidance constraint. A topology-optimized frame maximizes stiffness but may have natural frequencies that coincide with motor rotational frequencies (and their harmonics). This structural resonance causes fatigue failure independent of static strength. A frequency avoidance constraint must be imposed on the optimization.
   Control: Add explicit hard-constraint checks and reject any candidate output that violates feasibility rules.
4. Risk: FDM layer anisotropy in material model. FDM printed parts are significantly weaker in the build direction (perpendicular to layer deposition). A topology optimization that uses isotropic material properties will produce designs that are over-stressed in the vertical direction under real loading. The material model must reflect FDM anisotropy.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.
5. Risk: Measured material properties, not nominal values. FDM printed material properties vary significantly with layer height, extrusion temperature, infill density, and print speed - and can deviate 20-40% from manufacturer nominal values. The von Mises stress validation must use material properties measured from test coupons printed under the same settings used for the frame.
   Control: Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report.

## Final Acceptance Checklist
- All requested deliverables are present in this folder.
- Every scoring criterion has direct quantitative evidence.
- Every listed pitfall has a mapped control and test.
- Experiments are reproducible from a clean environment.
- Report clearly states assumptions, limits, and future improvements.

