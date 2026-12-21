# ESML v3.0 Semantic Kernel Specification

- **Document ID**: `ESML-SPEC-KERNEL-V3`
- **Status**: Normative Open Standard Specification (ESML v3.0.0)
- **Date (UTC)**: `2026-12-21`
- **SSOT Anchor**: [`esml-v3-core.json`](esml-v3-core.json) (`142` canonical elements: `142` implemented, `0` planned; `10` task kinds: `10` implemented, `0` planned; `51` built-in functions; `45` `[ESML-*]` diagnostics; `31` canonical `esml.std@3` quantity types including `PressureDifference`)
- **Companion Documents**:
  - [`DUAL_SURFACE_SPEC.md`](DUAL_SURFACE_SPEC.md)
  - [`CLOCKS_SEMANTICS.md`](CLOCKS_SEMANTICS.md)
  - [`COMPLETENESS_MATRIX.md`](COMPLETENESS_MATRIX.md) & [`completeness_matrix.json`](completeness_matrix.json)
  - [`generated/esml-t-v3.ebnf`](generated/esml-t-v3.ebnf) & [`generated/REFERENCE.md`](generated/REFERENCE.md)

---

## 1. Purpose: Feature Completeness vs. Semantic Completeness

Specifying all `142` elements in `esml-v3-core.json` establishes **feature completeness**, not **semantic completeness**. A declarative energy-and-process modeling language is semantically complete only when:

1. Every valid surface construct lowers deterministically into a **small, orthogonal, minimal semantic kernel**;
2. Every primitive in that kernel is **independent** of the others (no redundant axioms) and **closed** over the language's declared engineering domain;
3. Every derived construct has an exact, auditable lowering rule to the kernel with zero hidden solver special-cases.

---

## 2. Architectural Design: Five Orthogonal Pillars + Three Boundary Contracts

ESML v3.0 is organized around **5 Orthogonal Modeling Pillars (`P1`–`P5`)** plus **3 Explicit Non-Axiomatic Boundary Contracts (`C1`–`C3`)**:

1. **Orthogonality**:
   - `P2` owns typed port-graph syntax, scoping, instantiation, and parametric index domains; `P3` owns the connection-to-equation conservation homomorphism $\llbracket \text{connect} \rrbracket$.
   - Visual canvas and telemetry overlay annotations (`esml.ext.canvas`) are strictly quarantined into Non-Semantic Contract `C3`.
   - Numerical discretization (`discretize`), objective selection (`selectObjective`), and DOF pinning/releasing (`pin` / `release`) are strictly `P5` task-level operators rather than model-level physics mutations.
2. **Minimality**:
   - `piecewiseLinear`, `sos` (SOS1/SOS2), `disjunction`/`disjunct`/`logic` (Grossmann GDP), and `table` bindings are explicitly **`derived_sugar`** lowering deterministically into `P1`–`P5` primitives.
   - `project`/`scenarioChain`, `schedule`, `rollingHorizon`, `multiObjective`, `mipStart`, `checks`, `observables`, and `esml.ext.canvas` are **`task_annotation`** or non-semantic annotations requiring no additional modeling axioms.
3. **Closure Without Axiom Bloat**:
   - Finite index sets unroll parametrically under `P2`; continuous 1D spatial operators (`partial`, `partial2`, `spatialIntegral`) generalize `P4` differentiation and lower via `P5` `discretize` (Method of Lines).
   - External pure functions and thermophysics/reaction oracles (`extern`, `materialPackage`, `reactionSet`, FMU) are quarantined as Non-Axiomatic Boundary Contract `C2`.
   - Discrete-scenario uncertainty, scenario trees, robust ambiguity sets, CVaR/DRO risk, and chance constraints lower to deterministic equivalents under `P5`.
   - Inequalities, complementarity, and integer/binary integrality are formalized directly inside `P3`.

---

## 3. Formal Specification of the Five Modeling Pillars

### Pillar 1 (`P1`): Quantities, Units & Affine References

- **Mathematical Domain**: An 8-dimensional abelian group of physical dimensions
  $$\mathcal{D} = \mathbb{Z}^8 = (M, L, T, \Theta, N, I, J, \mathrm{CUR})$$
  corresponding to `esml.std@3` base units `(kg, m, s, K, mol, A, cd, CUR)` plus dimensionless `1` (`rad` $= 1$).
- **Affine vs. Linear Scales**: Every unit $u$ is a triple $(d \in \mathcal{D}, \alpha \in \mathbb{R} \setminus \{0\}, \beta \in \mathbb{R})$ with SI conversion
  $$v_{\mathrm{SI}} = \alpha \cdot v_u + \beta.$$
  - **Linear unit** ($\beta = 0$): supports full multiplicative and additive dimension algebra (`K`, `deltaK`, `Pa`, `bar`, `kW`, `MWh`, etc.).
  - **Affine point unit** ($\beta \neq 0$, e.g., `degC` with $\beta = 273.15\,\mathrm{K}$, `Pag`/`kPag`/`MPag`/`barg` with $\beta = 101325\,\mathrm{Pa}$ per ISO 2533): forms a 1D affine torsor over the corresponding linear difference space. Addition of two affine points, scalar multiplication of an affine point, and compound units containing an affine atom are statically ill-typed (`[ESML-U002]`). Difference of two affine points yields a linear difference quantity (`Temperature - Temperature : TemperatureDifference`, `Pressure - Pressure : PressureDifference`).
- **Normative Rules**:
  1. All equations and constraints evaluate strictly in canonical SI base units after unit lowering (`L2`).
  2. Every non-zero literal assigned to a dimensioned type MUST carry an explicit unit (`[ESML-U005]`); `0` is dimension-polymorphic.
  3. Any dimensional mismatch fails at compile time (`[ESML-U001]`).
  4. Physical lower-bound invariants ($T \ge 0\,\mathrm{K}$, absolute $P \ge 0\,\mathrm{Pa}$) MUST be driven purely by declared quantity types (`PressureDifference` and `TemperatureDifference` are signed difference types, retiring any identifier-name heuristics).
- **Primitives**: `unit`, `type`, plus canonical `esml.std@3` base/derived units and quantity types.

### Pillar 2 (`P2`): Declarative Models, Parametric Index Domains & Acausal Composition

- **Mathematical Domain**: Typed hierarchical component graphs $\mathcal{G} = (V, E, \tau)$ parameterized by finite or continuous index domains $\mathcal{I}$.
  - **Index Sets (`set`)**: `discrete`, `ordered`, `cyclic`, `time`, `continuous`, and sparse tuple sets with compile-time cardinality and boundary checks (`[ESML-T001]`, `[ESML-T002]`, `[ESML-T004]`).
  - **Reusable Interfaces (`portType`)**: Closed connector signatures declaring `portVariable` roles in `{potential, flow, stream, signal}` with explicit `P1` types/units. Shadowing an imported `portType` is statically forbidden (`[ESML-S132]`).
  - **Components (`model`) & Systems (`system`)**: Encapsulate `parameter` (structural vs. non-structural), `port` (flow sign convention: positive INTO component), `variable` (`algebraic` | `state` | `discrete`; `continuous` | `integer` | `binary`), sub-component `instance`, and typed `connection` edges.
  - **Pure Expression Functions (`function kind="pure"`)**: Referentially transparent, loop-free mathematical functions inlined cleanly across steady, DAE, and smooth optimization lowering.
- **Strict Boundary**: `P2` defines **syntax, scoping, instantiation, and typed port-graph topology ONLY**. `P2` assigns no numerical solver causality (fully acausal) and contains zero graphical/canvas layout semantics (quarantined in Contract `C3`).
- **Primitives**: `esml`, `import`, `set`, `portType`, `portVariable`, `model`, `parameter`, `port`, `variable`, `instance`, `connection`, `system`, `function` (`kind="pure"`).

### Pillar 3 (`P3`): Mathematical Relations, Conservation & Mixed-Integer/Complementarity Feasibility

- **Mathematical Domain**: A declarative constraint system over SI-normalized continuous and discrete variables $(x_c, x_d) \in \mathbb{R}^{n_c} \times \mathbb{Z}^{n_d}$:
  1. **Acausal Equalities (`equation`)**: $F(x, \dot{x}, p, t) = 0$, form-invariant unless oriented by `dual=`.
  2. **Algebraic Inequalities (`constraint`)**: $g(x, p) \le 0$ (and `>=`, `=`); enforced in optimization and checked as feasibility invariants in simulation.
  3. **Connection Conservation Homomorphism ($\llbracket \text{connect} \rrbracket$)**: Maps every connected component $C$ of a `P2` port-graph into exact `P3` equations during expansion (`L3`):
     - `potential`: $\forall (a,b) \in C,\; v_a = v_b$;
     - `flow`: $\sum_{e \in C} f_e = 0$ (Kirchhoff conservation, positive into component);
     - `stream`: zero-flow-safe enthalpy/composition mixing balance;
     - `signal`: single-writer directed equality $y_{\text{in}} = y_{\text{out}}$.
  4. **Complementarity (`complementarity`)**: $0 \le a(x) \perp b(x) \ge 0$ (counting as 1 structural equation per scalar pair in DAE/MPEC).
  5. **Piecewise Branching (`ifelse`)** and **Scalar Objective Expressions (`objective`)**.
  6. **Integrality (`integrality="binary"|"integer"`)**: Combinatorial feasibility domain $x_d \in \mathbb{Z}^{n_d}$.
- **Derived Sugar (Explicitly NOT Primitives)**: `disjunction`/`disjunct`/`logic` (Grossmann GDP), `piecewiseLinear`, `sos` (SOS1/SOS2), and `table` bindings all lower deterministically into `P3` equalities, inequalities, and binary variables during `L1`–`L4`.
- **Inviolable Pillar 3 Ban (Zero Hidden Special-Cases)**:
  > Neither a compiler nor any solver backend may branch on component names, model names, instance names, or variable-name substrings to inject constitutive laws, physical constants, equilibrium correlations, or domain bounds. Every physical law MUST appear explicitly as a `P3` relation or a declared Contract `C2` oracle call.

### Pillar 4 (`P4`): Time, Generalized Differentiation & Discrete Hybrid Dynamics

- **Mathematical Domain**: Hybrid superdense time $\mathcal{T} = \mathbb{R}_{\ge t_0} \times \mathbb{N}$ paired with optional 1D continuous spatial domains $z \in [z_0, z_1]$:
  1. **Continuous-Time Differentiation (`der`, `timeIntegral`)**: Index-$k$ DAE $F(t, x, \dot{x}, y, p) = 0$ with consistent initial conditions (`initial`, `initialEquations`) active strictly at $(t_0, 0)$.
  2. **Continuous Spatial Differentiation (`partial`, `partial2`, `spatialIntegral`)**: Distributed 1D PDE/PDAE operators over `P2` `set kind="continuous"`, lowered via `P5` `discretize` (Method of Lines) into finite DAE systems.
  3. **Hybrid State/Time Events (`when`, `elseWhen`, `reinit`, `assign`, `pre`, `edge`, `noEvent`)**:
     - Rising-edge zero-crossing triggers advance the superdense index $(t, k) \mapsto (t, k+1)$.
     - All actions inside an active `when` branch evaluate RHS strictly against left-limits `pre(...)`; `reinit` applies ONLY to `role="state"`, `assign` applies ONLY to `role="discrete"` (`[ESML-S141]`).
     - Bounded superdense iteration guard prevents Zeno livelock (`[ESML-S140]`).
  4. **Synchronous Clocks (`clocks`/`clock`, `clockTick`, `firstTick`, `previous`, `hold`, `subSample`, `superSample`)**: Multi-rate synchronous discrete-time partitions with static clock-domain typing (`[ESML-S146]`, `[ESML-S147]`), exact rational integer-grid tick scheduling, and deterministic lowering to an `L4ClockTable` (see [`CLOCKS_SEMANTICS.md`](CLOCKS_SEMANTICS.md)).

### Pillar 5 (`P5`): Tasks, Decisions & Study-Level Lifting

- **Mathematical Domain**: A pure operator $\mathcal{K}(\mathcal{S}, \theta)$ that binds a single declarative `P2`+`P3`+`P4` `system` $\mathcal{S}$ to a study configuration $\theta$ without mutating model physics.
- **Two-Layer Structure**:
  - **`P5a` — Task Algebra (10 Canonical Task Kinds)**: Optimization, estimation, control, sensitivity, linearization, modal analysis, and surrogate generation are **NOT separate languages**. One physical `system` derives all `10` task kinds:
    `steady`, `simulate`, `optimize`, `estimate`, `control`, `sensitivity`, `validate`, `surrogate`, `linearize`, `modal`.
  - **`P5b` — Orchestration Execution**: Multi-stage study execution plans over `P5a` tasks (`rollingHorizon`, `schedule`/`continueFor`/`continueUntil`/`reset`/`stop`, `scenarioChain`/`chainStep`, `partitions`/`partition`, `dataBindings`/`bind`, `perturbation`, `checks`/`check`, `project`/`systemRefs`/`systemRef`).
- **DOF Control**: `overrides` (non-structural parameters only), `fixed`/`pin` (variables only), `free`/`release` (decision/estimation DOFs), `selectObjective` / `multiObjective`.
- **Task-Level Structural Lifts** (all lowering deterministically to `L4FlatIr`):
  - *Uncertainty/Risk/Chance*: `uncertainty`, `random`, `tree` (non-anticipativity guard `[ESML-S133]`), `scenario` (`[ESML-S130]`, `[ESML-S143]`), `robustSet`, `risk` (`[ESML-S144]`), `chance`;
  - *Hierarchical Optimization*: `bilevel`, `leader`, `follower`, `coupling`, `map` (`[ESML-S145]`);
  - *Numerical Discretization & Co-Simulation*: `discretize`, `partitions`.

---

## 4. Non-Axiomatic Boundary Contracts (`C1`, `C2`, `C3`)

These three contracts are **mandatory engineering invariants**, NOT modeling axioms:

### Contract `C1`: Compilation Pipeline, Dual-Surface Bijection & Determinism

1. **Five-Stage Lowering (`L0 -> L4`)**:
   - `L0`: Surface parse (`.esml` ESML-T or `.esml.xml` canonical XML) into identical `L0Document` AST with 1-based `Span(line, col)`.
   - `L1`: Desugaring (`a ? b : c` -> `ifelse`, pure function inlining, table loading, 1D PDE MOL expansion).
   - `L2`: Dimensional analysis, affine unit guard (`[ESML-U001]`/`[ESML-U002]`/`[ESML-U005]`), clock-domain typing (`[ESML-S146]`/`[ESML-S147]`), and canonical SI conversion.
   - `L3`: Parametric set unrolling, hierarchical instance flattening, Kirchhoff port-connection expansion, and uncertainty/bilevel expansion.
   - `L4`: Expression DAG canonicalization, alias/constant folding, and emission of `L4FlatIr` (deterministic sorted symbol tables, zero hash-seed iteration nondeterminism).
2. **Dual-Surface Equivalence**: `.esml` (ESML-T primary source) and `.esml.xml` (derived canonical XML) satisfy `fmt(fmt(x)) == fmt(x)` and compile to bit-identical `L4FlatIr`.
3. **Bit-Exact `0-ULP` Determinism**: Repeated executions of a conforming ESML engine on identical inputs on the same architecture produce bit-for-bit identical IEEE 754 `f64` observables (`0 ULP` drift).
4. **Diagnostic & Solver-Isolation Contract**: All compiler/runtime failures emit structured `[ESML-*]` codes; solver hyperparameters live exclusively inside `<solverParams>` / `solver_params` (`[ESML-S129]`).

### Contract `C2`: External Pure-Oracle & Thermophysics Boundary

- Covers `extern` C-ABI functions (`derivatives`/`partial`), `materialPackage`/`binaryParams`/`bip`, `reactionSet`/`reaction`, and FMU instances (`modelRef="fmu:..."`).
- **Soundness Requirements**:
  1. Pure mathematical determinism: identical inputs -> bit-identical outputs (`0-ULP`, zero hidden mutable state).
  2. Explicit `P1` dimensional signature on all inputs/outputs and declared analytic partials (`derivatives`/`partial`) when used in gradient-based NLP/DAE Newton solvers.
  3. Cryptographic provenance (`sha256` + trust manifest in strict mode; compile-time element/mass/charge conservation `[ESML-M001]` and Gibbs-Duhem consistency gate `[ESML-M002]`).
  4. Explicit `PropertyMethod` binding with loud structured diagnostics (`[ESML-M004]` / `[ESML-X001]`) whenever invoked outside validated media or thermodynamic bounds (zero silent fallback).

### Contract `C3`: Non-Semantic Annotation & Visual Canvas Boundary

- Covers `metadata` (`title`, `description`, `author`, `license`, `source`, `provenance`), `extensions`/`extension` declarations for annotation namespaces, and `esml.ext.canvas` (`symbol`, `portAnchor`, `canvas`, `node`, `edge`, `overlay`, `group`).
- **Erasure Theorem**: Erasing every Contract `C3` node from a valid ESML document MUST leave `L4FlatIr` and all solver outputs bit-identical (`0-ULP`). Referential integrity checks (`[ESML-C001]`–`[ESML-C005]`) validate bindings at `L0` without injecting any variables or equations.

---

## 5. Independence, Orthogonality, Minimality & Closure Proofs

### 5.1 Euclid-Style Independence Proofs (Counter-Models)

To prove no pillar $P_i$ is derivable from $\{P_1,\dots,P_5\} \setminus \{P_i\}$, we exhibit a semantic witness that fails soundness or expressibility when $P_i$ is removed:

- **Independence of `P1` from `{P2, P3, P4, P5}`**:
  Consider `T1 = 20 degC`, `T2 = 30 degC`, and the illegal expression `T1 + T2` vs. the legal expression `T2 - T1 = 10 deltaK`, or `P = 1 barg` vs. `P = 1 bar`. Without `P1`'s dimension group $\mathcal{D} = \mathbb{Z}^8$ and affine torsor typing, all variables collapse to untyped $\mathbb{R}$; the ill-typed sum `20 degC + 30 degC` cannot be distinguished from a valid real sum, and unit scaling (`kW` vs `W`) cannot be verified statically.
- **Independence of `P2` from `{P1, P3, P4, P5}`**:
  Two identical instances `R1, R2 : Resistor` connected in parallel across a `VoltageSource` via `ElectricPort`. Without `P2`'s parametric instantiation, namespace encapsulation, and typed port-graph `connect`, one must manually flatten and duplicate every component's internal equations and manually synthesize Kirchhoff node equations for every topology edit.
- **Independence of `P3` from `{P1, P2, P4, P5}`**:
  Economic dispatch with unit commitment ($u \in \{0,1\}$, $P_{\min} u \le P \le P_{\max} u$) or a relief valve with complementarity ($0 \le (P_{\text{set}} - P) \perp \dot{m}_{\text{relief}} \ge 0$). Neither `P1` (units), `P2` (topology), `P4` (time derivatives), nor `P5` (task selection) defines algebraic equality/inequality feasibility, Kirchhoff conservation, complementarity, or integer domains.
- **Independence of `P4` from `{P1, P2, P3, P5}`**:
  A bouncing ball (`der(h) = v`, `der(v) = -g`, `when (h <= 0) { reinit v = -e * v }`) or a thermal holdup tank (`C * der(T) = Q_in - Q_out`). Pure algebraic `P3` relations have no notion of continuous differentiation $\mathrm{d}/\mathrm{d}t$, left-limit operator `pre`, synchronous clocks, or superdense state resets $(t, k) \mapsto (t, k+1)$.
- **Independence of `P5` from `{P1, P2, P3, P4}`**:
  Given one identical `ThermalTank` system $\mathcal{S}$ with heat input `qIn` and temperature `T`, (i) solving steady equilibrium $\dot{T}=0$, (ii) integrating $T(t)$ over $[0, 3600\,\mathrm{s}]$, (iii) optimizing `qIn(t)` to minimize energy cost, and (iv) estimating `UA` from measured $T_{\text{meas}}(t)$ are mathematically distinct study operators over the **same** $\mathcal{S}$.

### 5.2 Orthogonality, Minimality & Closure Summary

- **Orthogonality**: Every pair $(P_i, P_j)$ ($i \neq j$) has disjoint semantic ownership.
- **Minimality**: Every remaining construct in `esml-v3-core.json` (`142` elements + `10` task kinds) is provably a primitive of `P1`–`P5`, a `derived_sugar` lowering to `P1`–`P5`, a `library_pattern`, a `task_annotation`, or governed by Contracts `C1`–`C3` (see [`COMPLETENESS_MATRIX.md`](COMPLETENESS_MATRIX.md)).
- **Closure**: Every valid ESML v3.0 document within the declared scope lowers completely to `L4FlatIr` with zero unlowered high-level constructs remaining at solve time.

---

## 6. Six Semantic Completeness Criteria & Explicit Scope Boundary

| # | Criterion | Formal Definition | Verification Gate |
|---|---|---|---|
| **1** | **Expressibility** | Every lumped & 1D distributed energy/process/grid steady, DAE, hybrid, LP/MILP/NLP/MINLP, stochastic, robust, and bilevel problem in scope can be stated cleanly using `P1`–`P5` without solver hacks. | All `142` SSOT elements + `10` task kinds mapped in [`COMPLETENESS_MATRIX.md`](COMPLETENESS_MATRIX.md). |
| **2** | **Composability** | Connecting independently authored models via typed `portType` connectors preserves `P1` dimensional soundness, `P3` Kirchhoff conservation, and `P4` hybrid/DAE consistency without global edits. | Cross-pillar conformance tests (`conformance/semantic/cx_*.esml`). |
| **3** | **Unique Semantics** | Every valid document has a single canonical mathematical meaning independent of surface format (`.esml` vs `.esml.xml`), equation ordering, or platform hash seeding. | Dual-surface bijection (`fmt --to-xml` / `--to-text`) + `2x 0-ULP` determinism gate in `conformance/semantic/run_conformance.py`. |
| **4** | **Decidability & Diagnosability** | Static well-formedness, unit/affine safety, index bounds, causality/shadowing, clock-domain typing, and model-solver separation are statically decidable and emit deterministic `[ESML-*]` diagnostics with source spans. | Negative semantic & adversarial contract suites (`conformance/semantic/` + `conformance/adversarial/`). |
| **5** | **Verifiability** | Every normative guarantee is backed by executable open conformance contracts verifiable by conforming ESML engines (such as `esml-engine`) via `ESML_ENGINE_BIN`. | `conformance/semantic/run_conformance.py` (`60` cases) + `conformance/adversarial/run_adversarial_contracts.py` (`225` cases). |
| **6** | **Explicit Scope Boundary** | The specification explicitly states what is **OUT OF SCOPE** for ESML v3.0 so the kernel remains minimal and sound. | Normative exclusions below (§6.1). |

### 6.1 Explicit Scope Exclusions (Out of Scope for ESML v3.0)

ESML v3.0 **explicitly excludes**:

1. **3D Computational Fluid Dynamics (3D CFD) & 3D Structural FEA**: Arbitrary unstructured 2D/3D mesh PDEs (Navier-Stokes turbulence, 3D elasticity); ESML v3.0 covers lumped (0D) and 1D distributed (Method of Lines) systems only.
2. **Sub-Microsecond Electromagnetic Transients (EMT) Switching**: Nanosecond/microsecond power-electronics switching networks requiring dedicated Dommel/Bergeron nodal solvers.
3. **Hard Real-Time Hardware-in-the-Loop (HIL)**: Deterministic sub-millisecond bare-metal/RTOS I/O loops, FPGA bitstream synthesis, and hardware bus timing guarantees.
4. **Continuous-Time Stochastic Differential Equations (SDE / Itô Calculus)**: ESML v3.0 covers discrete scenario trees, finite ambiguity sets (DRO), and algebraic robust/chance constraints, not Wiener-process SDE integration.
5. **General-Purpose Imperative Programming**: Loops with mutable side effects, heap pointers, dynamic memory allocation, and arbitrary I/O inside models are forbidden by design.

---

## 7. Conformance & Promotion Discipline

Any conforming ESML v3.0 engine (such as `esml-engine`) validates full standard compliance across four mandatory gates:

1. **SSOT & Schema Parity**: Zero drift against [`esml-v3-core.json`](esml-v3-core.json), [`generated/esml-t-v3.ebnf`](generated/esml-t-v3.ebnf), and [`../xsd/v3/esml-v3-canonical.xsd`](../xsd/v3/esml-v3-canonical.xsd).
2. **Dual-Surface Bijection & Formatter Idempotence**: Lossless `ESML-T <-> XML` round-trip and `fmt(fmt(x)) == fmt(x)`.
3. **Deterministic Execution (`2x 0-ULP`)**: Exact `0-ULP` repeatability across repeated runs and across `.esml` vs `.esml.xml` surfaces on all `60` semantic conformance cases.
4. **Adversarial Diagnostic Soundness**: Zero panics, zero crashes, zero silent wrong answers, and deterministic `[ESML-*]` rejection codes across all `225` adversarial negative diagnostic contracts.
