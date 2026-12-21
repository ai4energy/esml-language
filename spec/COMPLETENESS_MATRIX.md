# ESML v3.0 Completeness Matrix (142 Elements + 10 Task Kinds)

- **Standard**: ESML Open Standard `v3.0.0`
- **SSOT Source**: [`esml-v3-core.json`](esml-v3-core.json) (SHA-256 `9f7ee471e780d114...`; `142/142` elements, `10/10` task kinds, `0` planned, `0` omitted)
- **Machine-Readable Companion**: [`completeness_matrix.json`](completeness_matrix.json)
- **Conformance Coverage**: `60` positive/negative semantic kernel conformance models (`conformance/semantic/`) + `225` adversarial negative diagnostic contracts (`conformance/adversarial/`), verifiable against conforming ESML engines (such as `esml-engine`).
- **Kernel Architecture**: 5 Orthogonal Modeling Pillars (`P1`–`P5`, with `P5a` Task Algebra & `P5b` Orchestration Execution) + 3 Explicit Non-Axiomatic Boundary Contracts (`Contract-C1`, `Contract-C2`, `Contract-C3`).

---

## 1. Executive Summary Counts

### 1.1 All 142 SSOT Elements

| Metric | Breakdown |
|---|---|
| **Total SSOT Elements Accounted** | **`142` / 142** (`0` omitted) |
| **By SSOT `support` Field** | `implemented`: **`142`**, `planned`: **`0`** |
| **By Specification Status** | `implemented`: **`142`**, `gap`: **`0`**, `planned`: **`0`** |
| **By Semantic Role** | `primitive`: `36`, `derived_sugar`: `53`, `library_pattern`: `10`, `task_annotation`: `43` |
| **By Pillar / Contract** | `Contract-C1`: `5`, `Contract-C2`: `10`, `Contract-C3`: `16`, `P1`: `5`, `P2`: `32`, `P3`: `17`, `P4`: `10`, `P5`: `47` |

### 1.2 All 10 Task Kinds

| Metric | Breakdown |
|---|---|
| **Total Task Kinds Accounted** | **`10` / 10** (`0` omitted) |
| **By SSOT `support` Field** | `implemented`: **`10`**, `planned`: **`0`** |
| **Covered Task Kinds** | `simulate`, `steady`, `optimize`, `estimate`, `control`, `sensitivity`, `validate`, `surrogate`, `linearize`, `modal` |

---

## 2. Complete Task Kind Matrix (`10/10`)

| # | Task Kind | Edition | Support | Semantic Role | Pillar | Lowering | Status | Conformance Ref | Notes |
|---:|---|---|---|---|---|---|---|---|---|
| 1 | `simulate` | `lite` | `implemented` | `primitive` | `P5` | `L4-Task` | **`implemented`** | `p4_01_dae_ode_simulate, p4_02_hybrid_when_reinit_assign` | Forward hybrid DAE/ODE integration over tspan. |
| 2 | `steady` | `lite` | `implemented` | `primitive` | `P5` | `L4-Task` | **`implemented`** | `p1_01_si_units_steady, p5_01_single_model_multi_task` | Algebraic equilibrium solve with der(x) == 0. |
| 3 | `optimize` | `pro` | `implemented` | `primitive` | `P5` | `L4-Task` | **`implemented`** | `p3_01_milp_integrality_bounds, p5_02_stochastic_risk_cvar, p5_03_bilevel_stackelberg` | LP/MILP/NLP/MINLP/dynamic/stochastic/robust/bilevel optimization over L4FlatIr. |
| 4 | `estimate` | `pro` | `implemented` | `derived_sugar` | `P5` | `L4-Task` | **`implemented`** | `p5_18_task_estimate` | Steady & dynamic DAE nonlinear parameter estimation (OLS/WLS/Huber) with Fisher Information, covariance, 95% CI, fmt --check, 2x 0-ULP, and ESML-T <-> XML bijection. |
| 5 | `control` | `pro` | `implemented` | `task_annotation` | `P5` | `L4-Task` | **`implemented`** | `p5_06_task_control_mpc, p5_22_neg_control_missing_rh_s129` | Receding-horizon discrete/DAE MPC with rollingHorizon with 2x 0-ULP, T<->XML bijection, and [ESML-S129] guard. |
| 6 | `sensitivity` | `pro` | `implemented` | `task_annotation` | `P5` | `L4-Task` | **`implemented`** | `p5_20_task_sensitivity, p5_23_neg_sensitivity_missing_pert_s129` | FSA/ASA DAE & steady IFT sensitivity with perturbation with checks, 2x 0-ULP, T<->XML bijection, and [ESML-S129] guard. |
| 7 | `validate` | `lite` | `implemented` | `derived_sugar` | `P5` | `L4-Task` | **`implemented`** | `p5_12_data_bindings_validate, p5_16_neg_data_bindings_unit_u001, p5_17_neg_check_fail_runtime_e001` | Executable in conforming ESML engines (steady/simulate/schedule/partitions) with dataBindings RMSE/MAE/R^2 metrics, checks, fmt --check, 2x 0-ULP, and T<->XML bijection. |
| 8 | `surrogate` | `pro` | `implemented` | `task_annotation` | `P5` | `L4-Task` | **`implemented`** | `p5_21_task_surrogate` | DOE sampling with DOE sampling and polynomial/RBF/Kriging surrogate fitting with held-out R2/RMSE, custom-unit checks, 2x 0-ULP, and T<->XML bijection. |
| 9 | `linearize` | `lite` | `implemented` | `derived_sugar` | `P5` | `L4-Task` | **`implemented`** | `p5_07_task_linearize` | Operating-point symbolic + Schur-complement Index-1 DAE state-space (A, B, C, D) extraction with finite-difference cross-check, fmt --check, 2x 0-ULP, and ESML-T <-> XML bijection. |
| 10 | `modal` | `lite` | `implemented` | `derived_sugar` | `P5` | `L4-Task` | **`implemented`** | `p5_19_task_modal` | Real-Schur/QR eigenvalue, oscillation frequency, damping ratio, participation factor, and stability analysis with fmt --check, 2x 0-ULP, and ESML-T <-> XML bijection. |

---

## 3. Complete 142-Element Completeness Matrix (`142/142`)

| # | Element | Layer | Ed. | Support | Semantic Role | Pillar / Contract | Lowering | Status | Conformance Ref | Semantic / Lowering Note |
|---:|---|---|---|---|---|---|---|---|---|---|
| 1 | `esml` | `core` | `lite` | `implemented` | `primitive` | `P2` | `L0` | **`implemented`** | `p1_01_si_units_steady` | Document root scoping all sections. |
| 2 | `metadata` | `annotation` | `lite` | `implemented` | `task_annotation` | `Contract-C3` | `C3-Erased` | **`implemented`** | `p1_01_si_units_steady` | Non-semantic document metadata container. |
| 3 | `title` | `annotation` | `lite` | `implemented` | `task_annotation` | `Contract-C3` | `C3-Erased` | **`implemented`** | `p1_01_si_units_steady` | Non-semantic document title. |
| 4 | `description` | `annotation` | `lite` | `implemented` | `task_annotation` | `Contract-C3` | `C3-Erased` | **`implemented`** | `p1_01_si_units_steady` | Non-semantic prose documentation. |
| 5 | `author` | `annotation` | `lite` | `implemented` | `task_annotation` | `Contract-C3` | `C3-Erased` | **`implemented`** | `p1_01_si_units_steady` | Non-semantic author attribution. |
| 6 | `license` | `annotation` | `lite` | `implemented` | `task_annotation` | `Contract-C3` | `C3-Erased` | **`implemented`** | `p1_01_si_units_steady` | Non-semantic SPDX license tag. |
| 7 | `source` | `annotation` | `lite` | `implemented` | `task_annotation` | `Contract-C3` | `C3-Erased` | **`implemented`** | `p1_01_si_units_steady` | Non-semantic bibliographic source/DOI. |
| 8 | `provenance` | `annotation` | `lite` | `implemented` | `task_annotation` | `Contract-C3` | `C3-Erased` | **`implemented`** | `p1_01_si_units_steady` | Non-semantic origin/derivation note. |
| 9 | `imports` | `core` | `lite` | `implemented` | `derived_sugar` | `P2` | `L0` | **`implemented`** | `p1_01_si_units_steady` | Container wrapper for package imports. |
| 10 | `import` | `core` | `lite` | `implemented` | `primitive` | `P2` | `L0->L1` | **`implemented`** | `p1_01_si_units_steady` | Explicit version-pinned library import (esml.std@3). |
| 11 | `extensions` | `extension` | `lite` | `implemented` | `task_annotation` | `Contract-C3` | `L0` | **`implemented`** | `cx_02_canvas_erasure_invariant` | Opt-in extension namespace registry container. |
| 12 | `extension` | `extension` | `lite` | `implemented` | `task_annotation` | `Contract-C3` | `L0` | **`implemented`** | `cx_02_canvas_erasure_invariant` | Declares extension namespace URI & stability tier. |
| 13 | `units` | `core` | `lite` | `implemented` | `derived_sugar` | `P1` | `L2` | **`implemented`** | `p1_06_custom_units_types, p1_07_neg_custom_affine_u002, p1_08_neg_custom_unit_cycle_u005` | Container for user SI-anchored linear/affine units lowered in L2. |
| 14 | `unit` | `core` | `lite` | `implemented` | `primitive` | `P1` | `L2` | **`implemented`** | `p1_06_custom_units_types, p1_07_neg_custom_affine_u002, p1_08_neg_custom_unit_cycle_u005` | User SI-anchored unit v_SI = scale*v + offset with cycle/affine guards ([ESML-U002/U005]). |
| 15 | `types` | `core` | `lite` | `implemented` | `derived_sugar` | `P1` | `L2` | **`implemented`** | `p1_06_custom_units_types, p1_07_neg_custom_affine_u002` | Container for user quantity and closed enum types lowered in L2. |
| 16 | `type` | `core` | `lite` | `implemented` | `primitive` | `P1` | `L2` | **`implemented`** | `p1_06_custom_units_types, p1_07_neg_custom_affine_u002` | User quantity/enum type with bound inheritance; esml.std@3 also includes signed PressureDifference . |
| 17 | `tables` | `data` | `lite` | `implemented` | `derived_sugar` | `P2` | `L1->L2` | **`implemented`** | `p2_02_indexed_sets_tables_fn` | Container for compile-time typed tables. |
| 18 | `table` | `data` | `lite` | `implemented` | `derived_sugar` | `P2` | `L1->L2` | **`implemented`** | `p2_02_indexed_sets_tables_fn` | Compile-time table with SHA-256 provenance; lowers to SI parameter/set constants. |
| 19 | `column` | `data` | `lite` | `implemented` | `derived_sugar` | `P1` | `L2` | **`implemented`** | `p2_02_indexed_sets_tables_fn` | Typed table column triggering L2 SI conversion. |
| 20 | `row` | `data` | `lite` | `implemented` | `derived_sugar` | `P2` | `L1` | **`implemented`** | `p2_02_indexed_sets_tables_fn` | Inline CSV data row materialized at L1. |
| 21 | `sets` | `core` | `lite` | `implemented` | `derived_sugar` | `P2` | `L3` | **`implemented`** | `p2_02_indexed_sets_tables_fn` | Container for index set declarations. |
| 22 | `set` | `core` | `lite` | `implemented` | `primitive` | `P2` | `L3` | **`implemented`** | `p2_02_indexed_sets_tables_fn` | First-class discrete/ordered/cyclic/time/continuous/sparse index domain. |
| 23 | `materialPackages` | `extension` | `pro` | `implemented` | `library_pattern` | `Contract-C2` | `L2->L4` | **`implemented`** | `c2_01_material_bip_reaction_gibbs` | Container for thermophysics property package bindings. |
| 24 | `materialPackage` | `extension` | `pro` | `implemented` | `library_pattern` | `Contract-C2` | `L2->L4` | **`implemented`** | `c2_01_material_bip_reaction_gibbs, c2_02_neg_material_method_m004` | Dispatches declared PropertyMethod (IdealGas/PR/SRK) with 2x 0-ULP + T<->XML bijection and loud [ESML-M004] on unsupported methods/unknown species. |
| 25 | `binaryParams` | `extension` | `pro` | `implemented` | `library_pattern` | `Contract-C2` | `L2->L4` | **`implemented`** | `c2_01_material_bip_reaction_gibbs` | Container for Tier-1 binary interaction parameter overrides. |
| 26 | `bip` | `extension` | `pro` | `implemented` | `library_pattern` | `Contract-C2` | `L2->L4` | **`implemented`** | `c2_01_material_bip_reaction_gibbs` | Tier-1 BIP k_ij consumed by PR/SRK cubic EOS departure (kij=0.0->0.12 shifts WGS equilibrium tOut 61.9166->61.8934 degC, 2x 0-ULP). |
| 27 | `reactionSets` | `extension` | `pro` | `implemented` | `library_pattern` | `Contract-C2` | `L2->L4` | **`implemented`** | `c2_01_material_bip_reaction_gibbs` | Container for chemical reaction networks. |
| 28 | `reactionSet` | `extension` | `pro` | `implemented` | `library_pattern` | `Contract-C2` | `L2->L4` | **`implemented`** | `c2_01_material_bip_reaction_gibbs` | Named reaction network generating stoichiometric parameter nu[rxn, sp]. |
| 29 | `reaction` | `extension` | `pro` | `implemented` | `library_pattern` | `Contract-C2` | `L2->L4` | **`implemented`** | `c2_01_material_bip_reaction_gibbs, c2_02_neg_material_method_m004` | Materials.gibbsMin computes exact van 't Hoff ln K_eq(T) + pressure-activity from declared formation thermo; fails loudly with [ESML-M004] if missing. |
| 30 | `portTypes` | `core` | `lite` | `implemented` | `derived_sugar` | `P2` | `L3` | **`implemented`** | `p2_01_ports_hierarchy_kirchhoff` | Container for reusable connector interfaces. |
| 31 | `portType` | `core` | `lite` | `implemented` | `primitive` | `P2` | `L3` | **`implemented`** | `p2_01_ports_hierarchy_kirchhoff, p2_03_neg_port_shadowing` | Closed acausal connector signature (potential/flow/stream/signal). |
| 32 | `portVariables` | `core` | `lite` | `implemented` | `derived_sugar` | `P2` | `L3` | **`implemented`** | `p2_01_ports_hierarchy_kirchhoff` | Container wrapper for connector variables. |
| 33 | `portVariable` | `core` | `lite` | `implemented` | `primitive` | `P2` | `L3` | **`implemented`** | `p2_01_ports_hierarchy_kirchhoff` | Single typed connector variable with P3 conservation role. |
| 34 | `functions` | `core` | `lite` | `implemented` | `derived_sugar` | `P2` | `L1` | **`implemented`** | `p2_02_indexed_sets_tables_fn` | Container for pure or external functions. |
| 35 | `function` | `core` | `lite` | `implemented` | `primitive` | `P2` | `L1` | **`implemented`** | `p2_06_pure_fn_inline` | Pure function bodies inline cleanly across steady, DAE simulate, and smooth NLP optimize with unit/dimension checks, fmt --check, 2x 0-ULP, and ESML-T <-> XML bijection. |
| 36 | `inputs` | `core` | `lite` | `implemented` | `derived_sugar` | `P2` | `L1` | **`implemented`** | `p2_02_indexed_sets_tables_fn` | Function input parameter list wrapper. |
| 37 | `outputs` | `core` | `lite` | `implemented` | `derived_sugar` | `P2` | `L1` | **`implemented`** | `p2_02_indexed_sets_tables_fn` | Function output parameter list wrapper. |
| 38 | `arg` | `core` | `lite` | `implemented` | `primitive` | `P2` | `L1->L2` | **`implemented`** | `p2_02_indexed_sets_tables_fn` | Typed function argument carrying P1 dimensional signature. |
| 39 | `body` | `core` | `lite` | `implemented` | `derived_sugar` | `P2` | `L1` | **`implemented`** | `p2_06_pure_fn_inline` | Pure function body expressions inline in L1->L4 steady, DAE, and smooth NLP lowering with exact derivatives, 2x 0-ULP, and ESML-T <-> XML bijection. |
| 40 | `extern` | `extension` | `pro` | `implemented` | `library_pattern` | `Contract-C2` | `L4` | **`implemented`** | `c2_01_material_bip_reaction_gibbs` | Signed C-ABI pure oracle binding (Contract C2, Ed25519 + SHA-256). |
| 41 | `derivatives` | `core` | `lite` | `implemented` | `library_pattern` | `Contract-C2` | `L4` | **`implemented`** | `c2_01_material_bip_reaction_gibbs` | Analytic Jacobian contract wrapper for external functions. |
| 42 | `partial` | `core` | `lite` | `implemented` | `library_pattern` | `Contract-C2` | `L4` | **`implemented`** | `c2_01_material_bip_reaction_gibbs` | Analytic partial derivative d(output)/d(wrt) for external oracle. |
| 43 | `models` | `core` | `lite` | `implemented` | `derived_sugar` | `P2` | `L3` | **`implemented`** | `p2_01_ports_hierarchy_kirchhoff` | Container for reusable model definitions. |
| 44 | `model` | `core` | `lite` | `implemented` | `primitive` | `P2` | `L3` | **`implemented`** | `p2_01_ports_hierarchy_kirchhoff` | Reusable declarative component encapsulating parameters, ports, variables, relations, events. |
| 45 | `parameters` | `core` | `lite` | `implemented` | `derived_sugar` | `P2` | `L2->L3` | **`implemented`** | `p1_01_si_units_steady` | Container for typed model/system parameters. |
| 46 | `parameter` | `core` | `lite` | `implemented` | `primitive` | `P2` | `L2->L3` | **`implemented`** | `p1_01_si_units_steady` | Typed constant or structural sizing parameter. |
| 47 | `ports` | `core` | `lite` | `implemented` | `derived_sugar` | `P2` | `L3` | **`implemented`** | `p2_01_ports_hierarchy_kirchhoff` | Container for connector instances. |
| 48 | `port` | `core` | `lite` | `implemented` | `primitive` | `P2` | `L3` | **`implemented`** | `p2_01_ports_hierarchy_kirchhoff` | Typed connector instance (positive flow INTO component). |
| 49 | `variables` | `core` | `lite` | `implemented` | `derived_sugar` | `P2` | `L2->L4` | **`implemented`** | `p1_01_si_units_steady` | Container for model/system variables. |
| 50 | `variable` | `core` | `lite` | `implemented` | `primitive` | `P2` | `L2->L4` | **`implemented`** | `p1_01_si_units_steady, p3_01_milp_integrality_bounds` | Unified variable (role: algebraic/state/discrete; integrality: continuous/integer/binary). |
| 51 | `clocks` | `core` | `lite` | `implemented` | `derived_sugar` | `P4` | `L2->L4` | **`implemented`** | `p4_05_clocks_periodic_pi, p4_06_clocks_multirate_event, p4_07_neg_clock_typing_s146, p4_08_neg_clock_boundary_s147` | Container for synchronous clocks (periodic/subSampled/superSampled/event) lowered to L4ClockTable with exact rational ticks, 2x 0-ULP, and [ESML-S146/S147] guards. |
| 52 | `clock` | `core` | `lite` | `implemented` | `primitive` | `P4` | `L2->L4` | **`implemented`** | `p4_05_clocks_periodic_pi, p4_06_clocks_multirate_event, p4_07_neg_clock_typing_s146, p4_08_neg_clock_boundary_s147` | Synchronous clock (periodic/subSampled/superSampled/event) with clockTick/firstTick/previous/hold/subSample/superSample, 2x 0-ULP + T<->XML bijection. |
| 53 | `instances` | `core` | `lite` | `implemented` | `derived_sugar` | `P2` | `L3` | **`implemented`** | `p2_01_ports_hierarchy_kirchhoff` | Container for component/FMU instances. |
| 54 | `instance` | `core` | `lite` | `implemented` | `primitive` | `P2` | `L3` | **`implemented`** | `p2_01_ports_hierarchy_kirchhoff` | Instantiates a declared model or Contract C2 FMU. |
| 55 | `overrides` | `core` | `lite` | `implemented` | `derived_sugar` | `P5` | `L3` | **`implemented`** | `p5_01_single_model_multi_task` | Container for non-structural parameter overrides. |
| 56 | `override` | `core` | `lite` | `implemented` | `primitive` | `P5` | `L3` | **`implemented`** | `p5_01_single_model_multi_task` | Overrides a declared parameter value (never variables). |
| 57 | `initials` | `core` | `lite` | `implemented` | `derived_sugar` | `P4` | `L3->L4` | **`implemented`** | `p4_01_dae_ode_simulate` | Container for initial condition assignments. |
| 58 | `initial` | `core` | `lite` | `implemented` | `primitive` | `P4` | `L3->L4` | **`implemented`** | `p4_01_dae_ode_simulate` | Hard IC at t=t0 (state) or Newton start guess (algebraic). |
| 59 | `initialEquations` | `core` | `lite` | `implemented` | `primitive` | `P4` | `L4` | **`implemented`** | `p4_01_dae_ode_simulate` | Implicit initialization equations active strictly at (t0, 0). |
| 60 | `connections` | `core` | `lite` | `implemented` | `derived_sugar` | `P2` | `L3` | **`implemented`** | `p2_01_ports_hierarchy_kirchhoff` | Container for typed port connections. |
| 61 | `connection` | `core` | `lite` | `implemented` | `primitive` | `P2` | `L3` | **`implemented`** | `p2_01_ports_hierarchy_kirchhoff` | P2 port-graph edge lowered via P3 Kirchhoff homomorphism [[connect]] -> L4 equations. |
| 62 | `equations` | `core` | `lite` | `implemented` | `derived_sugar` | `P3` | `L4` | **`implemented`** | `p1_01_si_units_steady` | Container for acausal mathematical equalities. |
| 63 | `equation` | `core` | `lite` | `implemented` | `primitive` | `P3` | `L4` | **`implemented`** | `p1_01_si_units_steady, p3_05_alpha_equiv_no_name_bias` | Core acausal equality lhs = rhs in canonical SI. |
| 64 | `constraints` | `core` | `lite` | `implemented` | `derived_sugar` | `P3` | `L4` | **`implemented`** | `p3_01_milp_integrality_bounds` | Container for algebraic inequality/equality constraints. |
| 65 | `constraint` | `core` | `lite` | `implemented` | `primitive` | `P3` | `L4` | **`implemented`** | `p3_01_milp_integrality_bounds` | Core algebraic relation (=, <=, >=) enforced in opt / checked in sim. |
| 66 | `disjunctions` | `core` | `pro` | `implemented` | `derived_sugar` | `P3` | `L3->L4` | **`implemented`** | `p3_03_gdp_disjunction_logic` | Container for Grossmann GDP disjunctions. |
| 67 | `disjunction` | `core` | `pro` | `implemented` | `derived_sugar` | `P3` | `L3->L4` | **`implemented`** | `p3_03_gdp_disjunction_logic` | Derived sugar: lowers via Big-M or convex hull to P3 binary vars + inequalities. |
| 68 | `disjunct` | `core` | `pro` | `implemented` | `derived_sugar` | `P3` | `L3->L4` | **`implemented`** | `p3_03_gdp_disjunction_logic` | Single guarded branch inside a GDP disjunction. |
| 69 | `logics` | `core` | `pro` | `implemented` | `derived_sugar` | `P3` | `L3->L4` | **`implemented`** | `p3_03_gdp_disjunction_logic` | Container for propositional logic clauses. |
| 70 | `logic` | `core` | `pro` | `implemented` | `derived_sugar` | `P3` | `L3->L4` | **`implemented`** | `p3_03_gdp_disjunction_logic, p3_06_neg_logic_nonbool` | Derived sugar: lowers via Tseytin/CNF to linear inequalities over binary indicators. |
| 71 | `complementarities` | `core` | `pro` | `implemented` | `derived_sugar` | `P3` | `L4` | **`implemented`** | `p3_02_complementarity_ifelse` | Container for complementarity relations. |
| 72 | `complementarity` | `core` | `pro` | `implemented` | `primitive` | `P3` | `L4` | **`implemented`** | `p3_02_complementarity_ifelse` | Core complementarity 0 <= a perp b >= 0 (1 structural eq per scalar pair). |
| 73 | `objectives` | `core` | `pro` | `implemented` | `derived_sugar` | `P3` | `L4` | **`implemented`** | `p3_01_milp_integrality_bounds` | Container for named scalar objectives. |
| 74 | `objective` | `core` | `pro` | `implemented` | `primitive` | `P3` | `L4` | **`implemented`** | `p3_01_milp_integrality_bounds` | Named scalar objective expression with sense (min/max); bound by P5 task. |
| 75 | `events` | `core` | `lite` | `implemented` | `derived_sugar` | `P4` | `L4` | **`implemented`** | `p4_02_hybrid_when_reinit_assign` | Container for hybrid state/time event clauses. |
| 76 | `when` | `core` | `lite` | `implemented` | `primitive` | `P4` | `L4` | **`implemented`** | `p4_02_hybrid_when_reinit_assign` | Core rising-edge superdense hybrid event trigger with Zeno guard [ESML-S140]. |
| 77 | `elseWhen` | `core` | `lite` | `implemented` | `derived_sugar` | `P4` | `L4` | **`implemented`** | `p4_02_hybrid_when_reinit_assign` | Ordered fallback branch inside when (desugars to guarded conjunction). |
| 78 | `reinit` | `core` | `lite` | `implemented` | `primitive` | `P4` | `L4` | **`implemented`** | `p4_02_hybrid_when_reinit_assign, p4_04_neg_illegal_reinit_assign` | Discontinuous reset of role='state' variable at event instant. |
| 79 | `assign` | `core` | `lite` | `implemented` | `primitive` | `P4` | `L4` | **`implemented`** | `p4_02_hybrid_when_reinit_assign, p4_04_neg_illegal_reinit_assign` | Discrete state transition on role='discrete' variable inside event. |
| 80 | `systems` | `core` | `lite` | `implemented` | `derived_sugar` | `P2` | `L3` | **`implemented`** | `p2_01_ports_hierarchy_kirchhoff` | Container for assembled systems. |
| 81 | `system` | `core` | `lite` | `implemented` | `primitive` | `P2` | `L3` | **`implemented`** | `p2_01_ports_hierarchy_kirchhoff` | Top-level assembled component graph (zero solver knobs). |
| 82 | `uncertainty` | `task` | `pro` | `implemented` | `primitive` | `P5` | `L3->L4` | **`implemented`** | `p5_02_stochastic_risk_cvar, p5_05_neg_undeclared_random_s130` | Task-level uncertainty lift lowering into deterministic-equivalent L4FlatIr. |
| 83 | `random` | `task` | `pro` | `implemented` | `primitive` | `P5` | `L3->L4` | **`implemented`** | `p5_02_stochastic_risk_cvar` | Declares uncertain parameter path and reveal stage for NAC checks. |
| 84 | `tree` | `task` | `pro` | `implemented` | `derived_sugar` | `P5` | `L3->L4` | **`implemented`** | `p5_02_stochastic_risk_cvar` | Multi-stage scenario tree lowering to scenario copies + NAC equalities. |
| 85 | `scenarios` | `task` | `pro` | `implemented` | `derived_sugar` | `P5` | `L3->L4` | **`implemented`** | `p5_02_stochastic_risk_cvar` | Container for discrete probability space realizations. |
| 86 | `scenario` | `task` | `pro` | `implemented` | `primitive` | `P5` | `L3->L4` | **`implemented`** | `p5_02_stochastic_risk_cvar` | Single discrete realization with probability weight > 0. |
| 87 | `robustSet` | `task` | `pro` | `implemented` | `derived_sugar` | `P5` | `L3->L4` | **`implemented`** | `p5_02_stochastic_risk_cvar` | Box/Bertsimas-Sim/ellipsoidal ambiguity set lowering to dual robust counterpart cuts. |
| 88 | `tasks` | `task` | `lite` | `implemented` | `derived_sugar` | `P5` | `L4-Task` | **`implemented`** | `p5_01_single_model_multi_task` | Container for study tasks. |
| 89 | `task` | `task` | `lite` | `implemented` | `primitive` | `P5` | `L4-Task` | **`implemented`** | `p5_01_single_model_multi_task` | Core single-model multi-task operator binding a system to a mathematical study. |
| 90 | `tspan` | `task` | `lite` | `implemented` | `primitive` | `P5` | `L4-Task` | **`implemented`** | `p4_01_dae_ode_simulate` | Time horizon [t0, t1] for dynamic simulation/estimation/control. |
| 91 | `fixed` | `task` | `lite` | `implemented` | `derived_sugar` | `P5` | `L3->L4` | **`implemented`** | `p5_01_single_model_multi_task` | Container for task-level variable pinning. |
| 92 | `pin` | `task` | `lite` | `implemented` | `primitive` | `P5` | `L3->L4` | **`implemented`** | `p5_01_single_model_multi_task` | Pins a variable/decision path to a fixed value/column (note: multi-task pin scoping across tasks in one doc requires task-local isolation). |
| 93 | `free` | `task` | `pro` | `implemented` | `derived_sugar` | `P5` | `L3->L4` | **`implemented`** | `p5_01_single_model_multi_task` | Container for task-level DOF releases. |
| 94 | `release` | `task` | `pro` | `implemented` | `primitive` | `P5` | `L3->L4` | **`implemented`** | `p5_01_single_model_multi_task` | Releases a variable or non-structural parameter as a free optimization/estimation DOF. |
| 95 | `selectObjective` | `task` | `pro` | `implemented` | `primitive` | `P5` | `L4-Task` | **`implemented`** | `p3_01_milp_integrality_bounds` | Selects active declared P3 objective for an optimization task. |
| 96 | `risk` | `task` | `pro` | `implemented` | `derived_sugar` | `P5` | `L3->L4` | **`implemented`** | `p5_02_stochastic_risk_cvar` | CVaR/DRO risk functional lowering via epigraph variables + linear cuts in L4. |
| 97 | `chance` | `task` | `pro` | `implemented` | `derived_sugar` | `P5` | `L3->L4` | **`implemented`** | `p5_02_stochastic_risk_cvar` | Probabilistic chance constraint lowering via analytic SOCP or discrete Big-M. |
| 98 | `bilevel` | `task` | `pro` | `implemented` | `derived_sugar` | `P5` | `L3->L4` | **`implemented`** | `p5_03_bilevel_stackelberg, p5_26_bilevel_high_scale_derived_m, p5_27_neg_bilevel_unbounded_s145` | Automatic gradient/pivot-scaled bigMDual: automatic gradient/pivot-scaled bigMDual solves >1e6 duals to Optimal with 2x 0-ULP + T<->XML bijection and loud [ESML-S145] bounds/saturation guards. |
| 99 | `leader` | `task` | `pro` | `implemented` | `derived_sugar` | `P5` | `L3->L4` | **`implemented`** | `p5_03_bilevel_stackelberg` | Upper-level system/objective binding inside bilevel. |
| 100 | `follower` | `task` | `pro` | `implemented` | `derived_sugar` | `P5` | `L3->L4` | **`implemented`** | `p5_03_bilevel_stackelberg` | Lower-level convex system/objective binding inside bilevel. |
| 101 | `coupling` | `task` | `pro` | `implemented` | `derived_sugar` | `P5` | `L3->L4` | **`implemented`** | `p5_03_bilevel_stackelberg` | Container for leader<->follower primal/dual mappings. |
| 102 | `map` | `task` | `pro` | `implemented` | `derived_sugar` | `P5` | `L3->L4` | **`implemented`** | `p5_03_bilevel_stackelberg` | Explicit primal/dual variable binding between leader and follower. |
| 103 | `rollingHorizon` | `task` | `pro` | `implemented` | `task_annotation` | `P5` | `L4-Task` | **`implemented`** | `p5_10_rolling_horizon, p5_14_neg_rolling_horizon_stride_s129` | Receding-horizon optimization loop (window, stride, carry) with 2x 0-ULP and [ESML-S129] guards. |
| 104 | `discretizations` | `task` | `lite` | `implemented` | `derived_sugar` | `P5` | `L1->L3` | **`implemented`** | `p4_03_1d_mol_pde_discretize` | Container for numerical discretization schemes. |
| 105 | `discretize` | `task` | `lite` | `implemented` | `primitive` | `P5` | `L1->L3` | **`implemented`** | `p4_03_1d_mol_pde_discretize` | Task-level MOL/collocation lowering from continuous sets/P4 operators into finite L4FlatIr. |
| 106 | `partitions` | `task` | `lite` | `implemented` | `task_annotation` | `P5` | `L4-Task` | **`implemented`** | `p5_11_partitions_cosim, p5_15_neg_partitions_overlap_s129` | Co-simulation partition container (Gauss-Seidel/Jacobi macro-step) with disjointness/coverage guards. |
| 107 | `partition` | `task` | `lite` | `implemented` | `task_annotation` | `P5` | `L4-Task` | **`implemented`** | `p5_11_partitions_cosim, p5_15_neg_partitions_overlap_s129` | Assigns instances to a 1-based co-simulation partition with optional per-partition commStep. |
| 108 | `schedule` | `task` | `lite` | `implemented` | `task_annotation` | `P5` | `L4-Task` | **`implemented`** | `p5_09_schedule_multistage, p5_13_neg_schedule_tspan_conflict_s129` | Multi-stage sequential DAE simulation driver (mutually exclusive with tspan [ESML-S129]). |
| 109 | `continueFor` | `task` | `lite` | `implemented` | `task_annotation` | `P5` | `L4-Task` | **`implemented`** | `p5_09_schedule_multistage` | Advances scheduled DAE run by explicit positive duration with state continuation. |
| 110 | `continueUntil` | `task` | `lite` | `implemented` | `task_annotation` | `P5` | `L4-Task` | **`implemented`** | `p5_09_schedule_multistage` | Advances scheduled DAE until exact BDF root-crossing condition or fails loudly on maxDuration timeout. |
| 111 | `reset` | `task` | `lite` | `implemented` | `task_annotation` | `P5` | `L4-Task` | **`implemented`** | `p5_09_schedule_multistage` | Evaluates live expression against (t, u, params) to reset parameter or state between schedule stages. |
| 112 | `stop` | `task` | `lite` | `implemented` | `task_annotation` | `P5` | `L4-Task` | **`implemented`** | `p5_09_schedule_multistage` | Cleanly terminates remaining schedule steps. |
| 113 | `dataBindings` | `task` | `lite` | `implemented` | `task_annotation` | `P5` | `L4-Task` | **`implemented`** | `p5_12_data_bindings_validate, p5_16_neg_data_bindings_unit_u001` | Container binding table columns to model paths for input injection and validate metrics. |
| 114 | `bind` | `task` | `lite` | `implemented` | `task_annotation` | `P5` | `L4-Task` | **`implemented`** | `p5_12_data_bindings_validate, p5_16_neg_data_bindings_unit_u001` | Binds table column to parameter (scalar/indexed/time-series) or variable (RMSE/MAE/R^2 validation) with [ESML-U001] unit check. |
| 115 | `perturbation` | `task` | `pro` | `implemented` | `task_annotation` | `P5` | `L4-Task` | **`implemented`** | `p5_08_checks_perturbation` | Finite non-zero additive SI perturbation on parameters or state ICs with L4 dynamic_params protection. |
| 116 | `solver` | `task` | `lite` | `implemented` | `task_annotation` | `Contract-C1` | `L4-Task` | **`implemented`** | `p5_04_neg_solver_leak_s129` | Canonical solver backend selector (isolated from physics). |
| 117 | `solverParams` | `task` | `lite` | `implemented` | `task_annotation` | `Contract-C1` | `L4-Task` | **`implemented`** | `p5_04_neg_solver_leak_s129` | Strict solver-only hyperparameter container ([ESML-S129] guard). |
| 118 | `param` | `task` | `lite` | `implemented` | `task_annotation` | `Contract-C1` | `L4-Task` | **`implemented`** | `p5_04_neg_solver_leak_s129` | Single solver hyperparameter key-value pair. |
| 119 | `observables` | `task` | `lite` | `implemented` | `task_annotation` | `P5` | `L4-Task` | **`implemented`** | `p1_01_si_units_steady` | Task output projection container. |
| 120 | `observable` | `task` | `lite` | `implemented` | `task_annotation` | `P5` | `L4-Task` | **`implemented`** | `p1_01_si_units_steady` | Single recorded output path (optional boundary sampling at='z.end'). |
| 121 | `checks` | `task` | `lite` | `implemented` | `task_annotation` | `P5` | `L4-Task` | **`implemented`** | `p5_08_checks_perturbation, p5_17_neg_check_fail_runtime_e001` | Post-solve quantitative assertion container across all executable task kinds. |
| 122 | `check` | `task` | `lite` | `implemented` | `task_annotation` | `P5` | `L4-Task` | **`implemented`** | `p5_08_checks_perturbation, p5_17_neg_check_fail_runtime_e001` | Post-solve tolerance assertion (SI/affine/custom units, optional atTime) failing loudly with exit 2 ([ESML-E001]). |
| 123 | `project` | `project` | `lite` | `implemented` | `task_annotation` | `P5` | `L4-Task` | **`implemented`** | `p5_24_project_chain/project, p5_25_neg_project_sha256_d002` | Multi-system orchestration root sharing units/types/tables/sets with 2x 0-ULP + T<->XML bijection and [ESML-D002/D004/S129] guards. |
| 124 | `systemRefs` | `project` | `lite` | `implemented` | `task_annotation` | `P5` | `L4-Task` | **`implemented`** | `p5_24_project_chain/project, p5_25_neg_project_sha256_d002` | Container for SHA-256-pinned relative system references. |
| 125 | `systemRef` | `project` | `lite` | `implemented` | `task_annotation` | `P5` | `L4-Task` | **`implemented`** | `p5_24_project_chain/project, p5_25_neg_project_sha256_d002` | SHA-256-pinned relative reference with select disambiguation and loud [ESML-D002/D004/T001] guards. |
| 126 | `scenarioChain` | `project` | `lite` | `implemented` | `task_annotation` | `P5` | `L4-Task` | **`implemented`** | `p5_24_project_chain/project` | Sequential multi-step scenario chain orchestrating L4FlatIr task runs with optional carry=true state/parameter handoff. |
| 127 | `chainStep` | `project` | `lite` | `implemented` | `task_annotation` | `P5` | `L4-Task` | **`implemented`** | `p5_24_project_chain/project` | Single sequential step with task list, carry=true state handoff, and non-structural parameter overrides (2x 0-ULP). |
| 128 | `symbol` | `extension` | `lite` | `implemented` | `task_annotation` | `Contract-C3` | `C3-Erased` | **`implemented`** | `cx_02_canvas_erasure_invariant` | Non-semantic model icon/symbol layout (esml.ext.canvas); zero L4 impact. |
| 129 | `portAnchor` | `extension` | `lite` | `implemented` | `task_annotation` | `Contract-C3` | `C3-Erased` | **`implemented`** | `cx_02_canvas_erasure_invariant` | Non-semantic normalized anchor binding a real port ([ESML-C001]). |
| 130 | `canvas` | `extension` | `lite` | `implemented` | `task_annotation` | `Contract-C3` | `C3-Erased` | **`implemented`** | `cx_02_canvas_erasure_invariant` | Non-semantic P&ID diagram canvas in system (esml.ext.canvas); zero L4 impact. |
| 131 | `node` | `extension` | `lite` | `implemented` | `task_annotation` | `Contract-C3` | `C3-Erased` | **`implemented`** | `cx_02_canvas_erasure_invariant, cx_03_neg_canvas_dangling` | Non-semantic placement of a declared instance ([ESML-C002]). |
| 132 | `edge` | `extension` | `lite` | `implemented` | `task_annotation` | `Contract-C3` | `C3-Erased` | **`implemented`** | `cx_02_canvas_erasure_invariant` | Non-semantic routing of a declared connection ([ESML-C003]). |
| 133 | `overlay` | `extension` | `lite` | `implemented` | `task_annotation` | `Contract-C3` | `C3-Erased` | **`implemented`** | `cx_02_canvas_erasure_invariant` | Non-semantic live DTIL/telemetry visual binding ([ESML-C004]); quarantined from P2. |
| 134 | `group` | `extension` | `lite` | `implemented` | `task_annotation` | `Contract-C3` | `C3-Erased` | **`implemented`** | `cx_02_canvas_erasure_invariant` | Non-semantic process zone box on canvas. |
| 135 | `piecewiseLinears` | `core` | `pro` | `implemented` | `derived_sugar` | `P3` | `L3->L4` | **`implemented`** | `p3_04_pwl_sos_sugar` | Container for piecewise-linear curves. |
| 136 | `piecewiseLinear` | `core` | `pro` | `implemented` | `derived_sugar` | `P3` | `L3->L4` | **`implemented`** | `p3_04_pwl_sos_sugar` | Derived sugar: lowers to convex-combination weights + SOS2/binary linear constraints. |
| 137 | `sosSets` | `core` | `pro` | `implemented` | `derived_sugar` | `P3` | `L4` | **`implemented`** | `p3_04_pwl_sos_sugar` | Container for Special Ordered Sets (SOS1/SOS2). |
| 138 | `sos` | `core` | `pro` | `implemented` | `derived_sugar` | `P3` | `L4` | **`implemented`** | `p3_04_pwl_sos_sugar` | Derived sugar: Special Ordered Set (SOS1/SOS2) lowered to binary adjacency constraints/hints. |
| 139 | `multiObjective` | `task` | `pro` | `implemented` | `task_annotation` | `P5` | `L4-Task` | **`implemented`** | `p5_03_bilevel_stackelberg` | Scalarization/lexicographic/epsilon-constraint driver over P3 objectives. |
| 140 | `objTerm` | `task` | `pro` | `implemented` | `task_annotation` | `P5` | `L4-Task` | **`implemented`** | `p5_03_bilevel_stackelberg` | Weighted/priority term inside multiObjective. |
| 141 | `mipStart` | `task` | `pro` | `implemented` | `task_annotation` | `Contract-C1` | `L4-Task` | **`implemented`** | `p3_01_milp_integrality_bounds` | Primal MILP warm-start incumbent hints (zero semantic effect on feasible set). |
| 142 | `startValue` | `task` | `pro` | `implemented` | `task_annotation` | `Contract-C1` | `L4-Task` | **`implemented`** | `p3_01_milp_integrality_bounds` | Single variable incumbent hint inside mipStart. |
