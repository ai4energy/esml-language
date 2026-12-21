# ESML v3.0 Synchronous Clocks Operational Semantics

- **Document ID**: `ESML-SPEC-CLOCKS-V3`
- **Status**: Normative Open Standard Specification (ESML v3.0.0)
- **Date (UTC)**: `2026-12-21`
- **Scope**: `clocks`, `clock` elements + `6` Pillar 4 clock built-ins (`clockTick`, `firstTick`, `previous`, `hold`, `subSample`, `superSample`)
- **Kernel Placement**: **Pillar 4 (`P4`: Time, Generalized Differentiation & Discrete Hybrid Dynamics)** — `0` new modeling axioms
- **Standards Alignment**: FMI 3.0 Synchronous Clocks (`EventMode` / `ContinuousTimeMode`, `constant` / `fixed` / `triggered` clocks) and synchronous clocked partitions (zero-order hold, rational sub-/super-sampling)

---

## 1. Design Mandate

ESML v3.0 implements hybrid superdense time $\mathcal{T} = \mathbb{R}_{\ge t_0} \times \mathbb{N}$ via `<events>/<when>/<elseWhen>/<reinit>/<assign>` (`P4`) with left-limit evaluation (`pre`), strict state/discrete role separation (`[ESML-S141]`), and bounded superdense Zeno protection (`[ESML-S140]`). Synchronous clocks extend `P4` while upholding five invariants:

1. Preserve 5-pillar kernel minimality (**zero 6th axiom**);
2. Enforce **static clock-domain typing** at `L2`/`L3` so multi-rate discrete partitions cannot silently mix incompatible rates (`[ESML-S146]`, `[ESML-S147]`);
3. Guarantee **bit-exact `0-ULP` determinism** across simultaneous ticks, repeated runs, and `ESML-T <-> XML` dual surfaces;
4. Lower into a minimal, inspectable `L4FlatIr` extension (`L4ClockTable`) consumed directly by conforming DAE event loops without duplicating integrators;
5. Map cleanly onto **FMI 3.0 Clocks** for `.fmu` export and co-simulation.

---

## 2. Syntax & Clock Taxonomy

`<clocks>` (`min: 0, max: 1`) appears inside `<model>` or `<system>` and contains one or more `<clock>` declarations. Four canonical clock kinds are supported, with `kind="periodic"` as the default:

| Clock Kind | Canonical XML Form | Canonical ESML-T Form | Required Attrs | Optional Attrs | FMI 3.0 Alignment |
|---|---|---|---|---|---|
| **Periodic** (default) | `<clock name="fast" period="10ms" offset="0s"/>` | `clock fast (period="10ms")` | `name`, `period` | `kind="periodic"`, `offset` (default `"0s"`) | Time-based `constant` periodic clock (`intervalVariability="constant"`, `intervalDecimal`, `shiftDecimal`) |
| **Sub-sampled** | `<clock name="slow" kind="subSampled" base="fast" factor="4"/>` | `clock slow (kind=subSampled, base=fast, factor=4)` | `name`, `kind`, `base`, `factor` | `shift` (non-negative integer tick offset, default `0`) | Derived periodic clock with exact integer period multiple $T_{\text{slow}} = n \cdot T_{\text{fast}}$ |
| **Super-sampled** | `<clock name="ultra" kind="superSampled" base="fast" factor="2"/>` | `clock ultra (kind=superSampled, base=fast, factor=2)` | `name`, `kind`, `base`, `factor` | — | Derived periodic clock with exact rational divisor $T_{\text{ultra}} = T_{\text{fast}} / n$ (requires periodic ancestor) |
| **Event-triggered** | `<clock name="trip" kind="event" condition="v.T &gt;= 380.0"/>` | `clock trip (kind=event, condition="v.T >= 380.0")` | `name`, `kind`, `condition` | `minInterval` (Duration, default `"0s"`) | `triggered` clock (`intervalVariability="triggered"`, rising-edge boolean crossing) |

**Exact Rational Representation Constraint**: All periodic periods $T_c$ and offsets $\phi_c$ MUST be parsed from SI `Duration` literals into exact rational seconds $(p_c / q_c) \in \mathbb{Q}_{>0}$ via a common base tick resolution $\Delta_{\text{base}} = \gcd_c(T_c, \phi_c)$ before lowering. Floating-point accumulation $t \leftarrow t + T_c$ is **strictly forbidden** because IEEE 754 rounding drift causes missed coincidences between harmonic clocks (e.g., `0.1s` vs `0.3s`).

---

## 3. Static Clock-Domain Typing Rules (`L2` / `L3`)

Every expression $e$ and variable $v$ in a model or system is assigned a **clock domain** $\gamma \in \{\bot\} \cup \mathcal{C}$, where $\bot$ denotes the continuous-time domain and $\mathcal{C}$ is the finite set of declared flattened clocks.

### 3.1 Partition Typing Judgments ($\Gamma \vdash e : \gamma$)

1. **Continuous Domain ($\bot$)**:
   - All `role="state"` variables, `der(x)`, continuous-time parameters, literals, and unclocked `role="algebraic"` variables carry domain $\bot$.
   - Variables appearing in unguarded `<equation>` clauses MUST have domain $\bot$ unless projected through `hold(...)`.
2. **Clocked Partition Inference**:
   - A `when (clockTick(c))` clause defines a clocked action block in domain $c \in \mathcal{C}$.
   - Any `role="discrete"` variable assigned by `assign x = e` inside `when (clockTick(c))` is bound to clock domain $c$ ($\text{clk}(x) = c$).
   - A discrete variable may be bound to **at most one** clock domain $c$ across the flattened system unless writer clocks are statically proven mutually exclusive; assigning the same variable from two distinct clocks fails statically with `[ESML-S141]`.
3. **Intra-Clock Homogeneity**:
   - For any $n$-ary operator $f(e_1, \dots, e_n)$ inside domain $c \in \mathcal{C}$, every clocked operand $e_i$ MUST satisfy $\gamma(e_i) \in \{c, \bot_{\text{param}}\}$ (parameters and literals are clock-polymorphic). Mixing $e_1 : c_1$ and $e_2 : c_2$ with $c_1 \neq c_2$ without an explicit rate-transition operator fails statically with `[ESML-S146]`.
   - Reading a continuous variable $x : \bot$ inside `when (clockTick(c))` performs an **implicit synchronous sample** at the left limit $x(t^-, k)$.
4. **Explicit Clock-Crossing & Memory Operators**:
   - `firstTick(c) : c` (type `Bool`): valid ONLY inside domain $c$; returns `true` on tick index $m_c = 0$ and `false` for all $m_c \ge 1$.
   - `previous(x) : c`: requires $\text{clk}(x) = c$ and use inside domain $c$; returns $x$'s declared `initial` value when `firstTick(c)` holds, and $x$'s value from tick $m_c - 1$ otherwise. Using `previous(x)` on a continuous variable ($\bot$) or outside $c$ fails with `[ESML-S146]`.
   - `hold(x) : \bot`: requires $\text{clk}(x) = c \in \mathcal{C}$; projects a clocked discrete signal into the continuous domain $\bot$ as a piecewise-constant zero-order hold (equal to `initial` prior to $c$'s first tick, and holding the latest post-tick value between ticks).
   - `subSample(x, n) : c_{\text{sub}}`: requires $\text{clk}(x) = c$, constant integer $n \ge 1$; samples $x$ every $n$-th tick of $c$ ($m_c \equiv 0 \pmod n$). Applying `subSample` to unclocked $x : \bot$ or non-integer / $n < 1$ fails with `[ESML-S146]` / `[ESML-P003]`.
   - `superSample(x, n) : c_{\text{sup}}`: requires $\text{clk}(x) = c$ with a periodic rational base, constant integer $n \ge 1$; yields a clock $n\times$ faster holding $x$ across the $n$ sub-ticks of each $c$-period. Applying `superSample` to an event-triggered clock without a periodic base fails statically with `[ESML-S146]`.
5. **Continuous/Clocked Boundary Prohibition (`[ESML-S147]`)**:
   - `der(x)` where $\text{clk}(x) \neq \bot$ is statically illegal (`[ESML-S147]`).
   - Using `clockTick(c)` or `firstTick(c)` inside a continuous `<equation>` or `<constraint>` (outside `when (...)`) is statically illegal (`[ESML-S147]`).
   - Cyclic clock derivation graphs fail statically with `[ESML-S146]`.

---

## 4. Formal Small-Step Operational Semantics

### 4.1 Semantic State Configuration

Execution proceeds over **superdense time** $(t, k) \in [t_0, t_1] \times \mathbb{N}$ via configurations:

$$\Sigma = \langle t,\; k,\; x,\; y,\; d,\; \mu,\; \nu,\; \eta \rangle$$

where:
- $t \in [t_0, t_1]$ is continuous simulation time (SI seconds) and $k \in \mathbb{N}$ is the discrete superdense micro-step counter at time $t$;
- $x \in \mathbb{R}^{n_x}$ is the differential state vector (`role="state"`);
- $y \in \mathbb{R}^{n_y}$ is the algebraic variable vector (`role="algebraic"`);
- $d \in \mathbb{R}^{n_d}$ is the discrete variable vector (`role="discrete"`, including clocked variables);
- $\mu : \mathcal{C} \to \mathbb{N} \cup \{\bot\}$ records the tick count of each clock ($\bot$ before first tick; $0, 1, 2, \dots$ thereafter);
- $\nu : \text{Var}_{\text{clk}} \to \mathbb{R}$ stores the `previous(v)` latch (initialized to `initial(v)`);
- $\eta : \mathcal{C}_{\text{event}} \to \{\text{false}, \text{true}\} \times (\mathbb{R} \cup \{-\infty\})$ stores each event clock's previous condition boolean and last firing time $t_{\text{last}}$.

### 4.2 Exact Rational Periodic Tick Schedule

For all periodic and derived (sub-/super-sampled) clocks $\mathcal{C}_{\text{per}}$, define the exact integer-normalized base resolution $\Delta \in \mathbb{Q}_{>0}$ such that every period $T_c$ and offset $\phi_c$ is an exact integer multiple:

$$T_c = P_c \cdot \Delta \;\;(P_c \in \mathbb{Z}_{>0}), \qquad \phi_c = O_c \cdot \Delta \;\;(O_c \in \mathbb{Z}_{\ge 0}).$$

For a sub-sampled clock $c_{\text{sub}} = \text{subSample}(b, n, \text{shift}=s)$: $P_{c_{\text{sub}}} = n \cdot P_b$, $O_{c_{\text{sub}}} = O_b + s \cdot P_b$.
For a super-sampled clock $c_{\text{sup}} = \text{superSample}(b, n)$: refine $\Delta \leftarrow \Delta / n$ globally so $P_{c_{\text{sup}}} = P_b / n \in \mathbb{Z}_{>0}$ remains exact.

At any integer tick grid index $g \in \mathbb{Z}_{\ge 0}$ with exact time $t_g = t_0 + g \cdot \Delta$, a periodic clock $c \in \mathcal{C}_{\text{per}}$ is **active** if and only if:

$$\text{active}_{\text{per}}(c, g) \iff g \ge O_c \;\land\; (g - O_c) \equiv 0 \pmod{P_c}.$$

Because active-set membership is decided purely by exact integer modular arithmetic on $(g, O_c, P_c)$, simultaneous coincidence of harmonic clocks is **mathematically exact and `0-ULP` deterministic**.

### 4.3 Small-Step Transition Rules

#### Rule `[INIT]` — Initialization at $(t_0, 0)$
1. Solve consistent DAE initial conditions $F(t_0, x_0, \dot{x}_0, y_0, d_0, p) = 0$ together with `<initialEquations>` using initial discrete values $d_0$ (`hold(v) = initial(v)`).
2. Set $\mu(c) = \bot$ for all $c \in \mathcal{C}$, $\nu(v) = d_0(v)$ for all clocked variables, and evaluate initial event-clock predicates $\eta(c) = (\llbracket \text{cond}_c \rrbracket(\Sigma_0), -\infty)$.
3. If any periodic clock has offset $O_c = 0$, immediately trigger the superdense tick transition at $(t_0, 0) \to (t_0, 1)$ before continuous integration advances past $t_0$.

#### Rule `[FLOW]` — Continuous DAE Evolution $\Sigma \xrightarrow{\Delta t} \Sigma'$
While no periodic clock tick $t_g \in (t, t + \Delta t]$ and no rising edge of any state event or event clock occurs in $(t, t + \Delta t)$:
- Integrate the continuous DAE $F(\tau, x(\tau), \dot{x}(\tau), y(\tau), \text{hold}(d), p) = 0$ over $\tau \in [t, t + \Delta t]$ with `hold(d)` held strictly constant.
- Clamp the integrator step ceiling $\Delta t \le t_{\text{next\_tick}} - t$ directly from the integer grid $g_{\text{next}}$.
- Transition to $\langle t + \Delta t, 0, x(t+\Delta t), y(t+\Delta t), d, \mu, \nu, \eta \rangle$.

#### Rule `[TICK-PERIODIC]` — Simultaneous Periodic/Derived Clock Micro-Step $\Sigma \xrightarrow{\tau_{\text{per}}} \Sigma'$
When $t = t_g$ matches one or more periodic/derived clocks $A_{\text{per}}(g) = \{ c \in \mathcal{C}_{\text{per}} \mid \text{active}_{\text{per}}(c, g) \} \neq \emptyset$:
1. **Snapshot Left-Limits**: Freeze the pre-tick environment $\Sigma^- = (x^-, y^-, d^-, \mu^-, \nu^-)$.
2. **Deterministic Clock Ordering**: Order $A_{\text{per}}(g)$ strictly by:
   - Primary key: **clock derivation depth** (base clocks before `subSample`/`superSample` derived clocks — topological order of the acyclic clock DAG);
   - Secondary key: **canonical flattened clock path** in lexicographical UTF-8 byte order (independent of source declaration order or hash seeding).
3. **Synchronous Partition Evaluation**: For each $c \in A_{\text{per}}(g)$ in canonical order:
   - Advance tick counter: $\mu'(c) = 0$ if $\mu^-(c) = \bot$ else $\mu^-(c) + 1$; set `firstTick(c)` $= (\mu'(c) == 0)$.
   - For every variable $v$ with $\text{clk}(v) = c$: latch $\nu'(v) = d^-(v)$ if $\mu'(c) > 0$ else $\text{initial}(v)$ (so `previous(v)` reads $\nu'(v)$).
   - Evaluate all `assign` RHS expressions in `when (clockTick(c))` against $(x^-, y^-, d^-, \nu')$ (plus already-updated ancestor base-clock outputs within the same synchronous instant for derived pipelines) and write $d'(v)$.
   - Evaluate all `reinit` RHS expressions in `when (clockTick(c))` against $(x^-, y^-, d^-, \nu')$ and record pending continuous state resets $x'(s)$.
   - Reject any duplicate `assign` or `reinit` to the same target path within the same micro-step with `[ESML-S141]`.
4. **Algebraic Re-Consistency**: Holding $x'$ and $d'$ fixed, solve $F_{\text{alg}}(t, x', y', \text{hold}(d'), p) = 0$ to obtain consistent $y'$.
5. **Advance Superdense Counter**: Increment $k \leftarrow k + 1$. Check $k \le K_{\max}$ (`K_max = 64` default); if $k > K_{\max}$, abort immediately with `[ESML-S140]`.

#### Rule `[TICK-EVENT]` — Event-Triggered Clock & Hybrid `when` Micro-Step $\Sigma \xrightarrow{\tau_{\text{evt}}} \Sigma'$
After periodic ticks at $(t, k)$ settle (or when a zero-crossing root is isolated during `[FLOW]`):
1. Identify all event clocks $c \in \mathcal{C}_{\text{event}}$ whose condition $\llbracket \text{cond}_c \rrbracket$ transitioned from `false` to `true` (rising edge) since the previous evaluation, and all unclocked hybrid `when (cond)` clauses with rising edges.
2. **Minimum-Interval & Zeno Chattering Guard**:
   - Enforce `minInterval` when `minInterval > 0`;
   - If repeated event firings occur at the exact same continuous time $t$ across micro-steps $(t, k) \to (t, k+1) \to \dots$, the superdense counter $k$ increments monotonically and aborts loudly with `[ESML-S140]` once $k > K_{\max}$.
3. Execute active event clocks in canonical lexicographical path order, followed by active unclocked `when` clauses in canonical order, enforcing left-limit evaluation (`pre`/`previous`), conflict detection (`[ESML-S141]`), and algebraic re-consistency.
4. Repeat `[TICK-EVENT]` at $(t, k+1)$ until a fixed point is reached or $k > K_{\max}$ (`[ESML-S140]`). Once quiescent, resume `[FLOW]` from $(t, k^*)$.

### 4.4 Deterministic Simultaneous-Tick Ordering & `0-ULP` Confluence Guarantee

When multiple clocks $c_1, \dots, c_m$ fire at the exact same timestamp $t_g$:
1. **No Race Conditions by Static Construction**: `[ESML-S141]` forbids two clocks from writing the same variable, and independent clocks read frozen left-limits $(x^-, y^-, d^-)$, so independent simultaneous updates commute mathematically.
2. **Exact Derivation Order**: Topological depth strictly orders $c_{\text{base}} \prec c_{\text{derived}}$, so `subSample(x, n)` sees the fresh value of $x$ computed on $c_{\text{base}}$ at that instant.
3. **Bit-Exact `0-ULP` Reproducibility**: Fixed integer-grid tick scheduling + canonical lexicographical ordering + sorted `L4FlatIr` indices guarantee identical IEEE 754 `f64` trajectories across repeated runs (`2x 0-ULP`) and across `.esml` vs `.esml.xml` surfaces.

---

## 5. Normative Diagnostic Catalogue (`[ESML-*]`)

| Code | Layer | Condition |
|---|---|---|
| **`[ESML-P003]`** | `L0` | `clock@period <= 0` or non-finite; `offset < 0`; `subSample`/`superSample` factor $n < 1$ or non-integer; `minInterval < 0`; missing required `base`/`factor`/`condition` for declared `kind`. |
| **`[ESML-T001]`** | `L2/L3` | `clockTick(c)`, `firstTick(c)`, or `clock@base` references an undeclared clock identifier `c`. |
| **`[ESML-S129]`** | `L0/L3` | Duplicate clock name in same model/system scope; incompatible static task context. |
| **`[ESML-S140]`** | `Runtime` | Superdense iteration limit $k > K_{\max}$ exceeded at $t$ (Zeno event-clock livelock or zero-step chattering loop). |
| **`[ESML-S141]`** | `L3/Runtime` | `assign` on non-`discrete` variable; `reinit` on non-`state` variable; conflicting simultaneous writes (`assign` or `reinit`) to the same variable from multiple clocks/events. |
| **`[ESML-S146]`** | `L2/L3` | **Clock-domain typing error**: mixing variables from incompatible clock domains without `hold`/`subSample`/`superSample`; `previous(x)` on continuous variable or outside `x`'s clock; cyclic clock derivation DAG; `superSample` on non-periodic event clock. |
| **`[ESML-S147]`** | `L2/L3` | **Clock/continuous boundary violation**: `der(x)` applied to a clocked discrete variable; `clockTick(c)` or `firstTick(c)` used inside a continuous `<equation>` or `<constraint>`. |

---

## 6. Minimal `L4FlatIr` Lowering Contract

Synchronous clocks lower as an additive, deterministic schedule table (`L4ClockTable`) on `L4FlatIr` without altering continuous DAE/optimization matrices:

- **Exact Base Tick Unit**: Rational `(base_num, base_den)` in SI seconds (`base_tick_sec = base_num / base_den`).
- **Sorted Clock Table**: Topologically and lexicographically ordered `L4ClockDef` entries carrying canonical flattened path, derivation depth, `Periodic { period_ticks, offset_ticks, parent_idx }` or `Event { condition_dag, min_interval_sec }`, and lowered `assign`/`reinit` actions.
- **Clocked Variable Metadata**: Deterministic map `var_path -> (clock_idx, prev_slot_idx, initial_si)`.
- **Task Semantics**:
  - In `steady` tasks, clocked variables hold their declared `initial` values (no ticks fire at equilibrium);
  - In `simulate` / `schedule` / `validate` tasks, periodic ticks act as exact integrator breakpoints and event clocks register as rising-edge zero-crossing roots;
  - In `optimize` tasks, models containing periodic clocks reject un-discretized continuous-time optimization unless lowered over a matching discrete `set kind="time"` horizon.
