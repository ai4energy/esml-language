# ESML v3.0 Canonical Reference

<!-- AUTO-GENERATED FROM spec/esml-v3-core.json — DO NOT EDIT -->

- **Language:** `ESML` (Energy System Modeling Language)
- **Spec Version:** `3.0.0`
- **Status:** `open-standard-v3.0`
- **Namespace:** `https://ai4energy.cn/ns/esml/v3` (`schema="esml/v3"`) 
- **Surfaces:** Compact Text ESML-T (`.esml`) & Canonical XML (`.esml.xml`)
- **Index Base:** `1` (1-based everywhere)
- **Matching Policy:** `exact` / case-`sensitive`
- **Standard Library:** `esml.std@3` (explicit import required)
- **SSOT SHA-256:** `9f7ee471e780d114bbf168f10ab1d3a69150bb19ad5eab5d15721dcb16d07d50`
- **Surface Counts:** 142 elements · 30 scalars · 44 enums · 51 builtins · 45 diagnostics · 25 solver params

---

## 1. Canonical Elements by Layer

### Layer: `core` (64 elements)

_Algebraic/DAE/hybrid/optimization model definitions (pure mathematics, zero solver knobs)._

| Element | Edition | Support | Content | Attributes (`*`=required) | Children | Description |
|---|---|---|---|---|---|---|
| `<esml>` | `lite` | `implemented` | `elements` | `schema*`:enum, `name*`:Ident, `version`:SemVer | `<metadata>`(0..1), `<imports>`(0..1), `<extensions>`(0..1), `<units>`(0..1), `<types>`(0..1), `<tables>`(0..1), `<sets>`(0..1), `<materialPackages>`(0..1), `<reactionSets>`(0..1), `<portTypes>`(0..1), `<functions>`(0..1), `<models>`(0..1), `<systems>`(0..1), `<tasks>`(0..1) | Canonical ESML v3.0 document root. Closed ordered sections; zero xs:anyAttribute. |
| `<imports>` | `lite` | `implemented` | `elements` | — | `<import>`(1..*) | Explicit library imports (esml.std@3 must be explicitly imported). |
| `<import>` | `lite` | `implemented` | `empty` | `package*`:LibraryCoord, `sha256`:Sha256Hex | — | Version-pinned package import; sha256 mandatory in --strict mode. |
| `<units>` | `lite` | `implemented` | `elements` | — | `<unit>`(1..*) | Custom SI-anchored unit definitions extending esml.std@3. |
| `<unit>` | `lite` | `implemented` | `empty` | `name*`:Ident, `base*`:UnitExpr, `scale`:Float, `offset`:Float, `affine`:Bool | — | SI-anchored affine unit: value_SI = scale * value + offset (scale != 0). |
| `<types>` | `lite` | `implemented` | `elements` | — | `<type>`(1..*) | Quantity or enumeration type declarations. |
| `<type>` | `lite` | `implemented` | `empty` | `name*`:Ident, `unit`:UnitExpr, `integrality`:Integrality, `lower`:Float, `upper`:Float, `default`:Value, `nominal`:Float, `affine`:Bool, `enum`:IdentList | — | Unit-bearing scalar quantity type or closed enumeration type. Type defaults/bounds use type@unit. |
| `<sets>` | `lite` | `implemented` | `elements` | — | `<set>`(1..*) | First-class index sets (discrete, ordered, cyclic, time, continuous, tuple/sparse). |
| `<set>` | `lite` | `implemented` | `empty` | `name*`:Ident, `kind`:SetKind, `over`:IdentList, `elements`:MemberList, `range`:RangeExpr, `sourceTable`:TableName, `keyCols`:IdentList, `lower`:Expr, `upper`:Expr, `unit`:UnitExpr, `start`:Float, `sampleStep`:Duration, `count`:Expr | — | Unified index set. Arity is derived from over/keyCols. Exactly one generator form: elements \| range \| sourceTable \| (lower+upper) \| (start+sampleStep+count). |
| `<portTypes>` | `lite` | `implemented` | `elements` | — | `<portType>`(1..*) | Reusable connector interface definitions. |
| `<portType>` | `lite` | `implemented` | `elements` | `name*`:Ident, `family`:Ident | `<description>`(0..1), `<portVariables>`(1..1) | Closed connector definition; shadowing an imported portType is [ESML-S132]. |
| `<portVariables>` | `lite` | `implemented` | `elements` | — | `<portVariable>`(1..*) | Mandatory wrapper for port variables. |
| `<portVariable>` | `lite` | `implemented` | `empty` | `name*`:Ident, `type*`:Ident, `portRole*`:PortRole, `causality`:Causality, `over`:IdentList, `unit`:UnitExpr, `initial`:Value | — | Single connector variable. |
| `<functions>` | `lite` | `implemented` | `elements` | — | `<function>`(1..*) | User-defined pure or external C-ABI functions. |
| `<function>` | `lite` | `implemented` | `elements` | `name*`:Ident, `kind`:FunctionKind | `<description>`(0..1), `<inputs>`(0..1), `<outputs>`(1..1), `<body>`(0..*), `<extern>`(0..1), `<derivatives>`(0..1) | Pure-expression function (<body> required; zero procedural statements, loops, or locals) or external C-ABI binding (<extern> with Ed25519 trust manifest required). Recursion forbidden in v3.0. |
| `<inputs>` | `lite` | `implemented` | `elements` | — | `<arg>`(1..*) | Function input arguments. |
| `<outputs>` | `lite` | `implemented` | `elements` | — | `<arg>`(1..*) | Function output arguments. |
| `<arg>` | `lite` | `implemented` | `empty` | `name*`:Ident, `type*`:Ident, `over`:IdentList | — | Typed function argument. |
| `<body>` | `lite` | `implemented` | `text` | `output`:Ident | — | Pure mathematical expression body for kind='pure' <function> (zero procedural statements, loops, or mutable locals). Omit output= for single-output functions; set output='argName' when binding multiple outputs. |
| `<derivatives>` | `lite` | `implemented` | `elements` | — | `<partial>`(1..*) | Analytic partial derivative contract for an external function. |
| `<partial>` | `lite` | `implemented` | `empty` | `output*`:Ident, `wrt*`:Ident, `expr`:Expr, `symbol`:Ident | — | Partial derivative d(output)/d(wrt). Exactly one of expr or symbol. |
| `<models>` | `lite` | `implemented` | `elements` | — | `<model>`(1..*) | Reusable model definitions. |
| `<model>` | `lite` | `implemented` | `elements` | `name*`:Ident, `extends`:Ident, `discipline`:Discipline, `materialSlot`:Ident, `reactionsSlot`:Ident | `<description>`(0..1), `<sets>`(0..1), `<parameters>`(0..1), `<ports>`(0..1), `<variables>`(0..1), `<clocks>`(0..1), `<instances>`(0..1), `<connections>`(0..1), `<equations>`(0..1), `<constraints>`(0..1), `<disjunctions>`(0..1), `<logics>`(0..1), `<complementarities>`(0..1), `<piecewiseLinears>`(0..1), `<sosSets>`(0..1), `<objectives>`(0..1), `<events>`(0..1), `<initials>`(0..1), `<initialEquations>`(0..1), `<symbol>`(0..1) | Unified model component for DAE, hybrid, GDP, and optimization. materialSlot/reactionsSlot declare abstract replaceable slots bound at <instance>. |
| `<parameters>` | `lite` | `implemented` | `elements` | — | `<parameter>`(1..*) | Typed constants or table-bound parameters. |
| `<parameter>` | `lite` | `implemented` | `empty` | `name*`:Ident, `type`:Ident, `elementOf`:Ident, `over`:IdentList, `default`:Value, `tableCol`:TableColRef, `unit`:UnitExpr, `structural`:Bool, `lower`:Float, `upper`:Float | — | Model/system parameter. Only structural='true' may size sets/ranges/guards. For set-member params use elementOf='SetName' (mutually exclusive with type). |
| `<ports>` | `lite` | `implemented` | `elements` | — | `<port>`(1..*) | Model/system connector instances. |
| `<port>` | `lite` | `implemented` | `empty` | `name*`:Ident, `portType*`:Ident, `direction`:FlowDirection, `over`:IdentList, `optional`:Bool | — | Connector instance. Flow sign convention: positive INTO component. |
| `<variables>` | `lite` | `implemented` | `elements` | — | `<variable>`(1..*) | Model/system variables shared by simulation and optimization. |
| `<variable>` | `lite` | `implemented` | `empty` | `name*`:Ident, `type*`:Ident, `role`:VarRole, `integrality`:Integrality, `decision`:Bool, `stage`:Ident, `over`:IdentList, `unit`:UnitExpr, `lower`:Expr, `upper`:Expr, `initial`:Value, `nominal`:Float | — | Unified variable. Defaults: role='algebraic', integrality='continuous', decision='false'. unit applies to initial/lower/upper/nominal literals (equations always evaluate in SI). |
| `<clocks>` | `lite` | `implemented` | `elements` | — | `<clock>`(1..*) | Synchronous clock declarations. |
| `<clock>` | `lite` | `implemented` | `empty` | `name*`:Ident, `kind`:enum, `period`:Duration, `offset`:Duration, `base`:Ident, `factor`:PosInt, `shift`:Int, `condition`:Expr, `minInterval`:Duration | — | Synchronous sample clock (periodic, subSampled, superSampled, or event-triggered). |
| `<instances>` | `lite` | `implemented` | `elements` | — | `<instance>`(1..*) | Sub-model or FMU instances. |
| `<instance>` | `lite` | `implemented` | `elements` | `name*`:Ident, `model`:Ident, `fmu`:FmuRef, `over`:IdentList, `material`:Ident, `reactions`:Ident, `whenActive`:Expr, `fmuMode`:FmuMode, `fmuStep`:Duration, `sha256`:Sha256Hex | `<override>`(0..*), `<initial>`(0..*) | Model or FMU component instance. modelRef='fmu:...' requires fmuMode, fmuStep, sha256 in --strict. |
| `<overrides>` | `lite` | `implemented` | `elements` | — | `<override>`(1..*) | Parameter overrides (system or task scope). |
| `<override>` | `lite` | `implemented` | `empty` | `path*`:Path, `value`:Value, `tableCol`:TableColRef, `unit`:UnitExpr | — | Single parameter override (value XOR tableCol). Never used for variables (use <pin> for variables). |
| `<initials>` | `lite` | `implemented` | `elements` | — | `<initial>`(1..*) | Initial value assignments. |
| `<initial>` | `lite` | `implemented` | `empty` | `path*`:Path, `value*`:Value, `unit`:UnitExpr | — | Initial hard value (state) or Newton start guess (algebraic). |
| `<initialEquations>` | `lite` | `implemented` | `elements` | — | `<equation>`(1..*) | Implicit initial equations active strictly at t = t0. |
| `<connections>` | `lite` | `implemented` | `elements` | — | `<connection>`(1..*) | Physical/signal port connections. |
| `<connection>` | `lite` | `implemented` | `empty` | `name`:Ident, `from*`:Path, `to*`:Path, `over`:IndexBinding | — | Port connection; both endpoints required. Generates exact equations per portRole (RFC §2.2). |
| `<equations>` | `lite` | `implemented` | `elements` | — | `<equation>`(1..*) | Acausal mathematical equalities. |
| `<equation>` | `lite` | `implemented` | `text` | `name`:Ident, `over`:IndexBinding, `at`:Path, `stage`:Ident, `dual`:Ident | — | Equality 'lhs = rhs' (oriented when dual= is present; form-invariant otherwise). Boundaries use at='z.start\|z.end'. |
| `<constraints>` | `lite` | `implemented` | `elements` | — | `<constraint>`(1..*) | Algebraic equalities/inequalities (=, <=, >=) over model variables. |
| `<constraint>` | `lite` | `implemented` | `text` | `name*`:Ident, `over`:IndexBinding, `at`:Path, `stage`:Ident, `dual`:Ident | — | Single constraint. Enforced in optimize; checked as feasibility assertion in simulate (RFC §2.2). |
| `<disjunctions>` | `pro` | `implemented` | `elements` | — | `<disjunction>`(1..*) | Grossmann GDP disjunctions (replaces external .gdp.json authoring). |
| `<disjunction>` | `pro` | `implemented` | `elements` | `name*`:Ident, `over`:IndexBinding, `exactly`:PosInt, `stage`:Ident | `<disjunct>`(2..*) | Disjunction selecting exactly k disjuncts (1 <= exactly <= \|disjuncts\|). Indicators exposed as name[idx].disjunctName (Bool). No implicit fixedCost: write explicit indicator cost terms inside named <objective>. |
| `<disjunct>` | `pro` | `implemented` | `elements` | `name*`:Ident | `<equation>`(0..*), `<constraint>`(0..*) | Single disjunct branch holding active equalities or inequalities. |
| `<logics>` | `pro` | `implemented` | `elements` | — | `<logic>`(1..*) | Propositional logic clauses over Bool indicators and binary variables. |
| `<logic>` | `pro` | `implemented` | `text` | `name`:Ident, `over`:IndexBinding, `stage`:Ident | — | Propositional formula lowered via Tseytin/CNF into LogicClause. |
| `<complementarities>` | `pro` | `implemented` | `elements` | — | `<complementarity>`(1..*) | Complementarity / MPEC relations shared by hybrid simulation and optimization. |
| `<complementarity>` | `pro` | `implemented` | `text` | `name*`:Ident, `over`:IndexBinding, `stage`:Ident | — | Complementarity 'exprA >= 0 perp exprB >= 0' (counts as 1 structural eq per scalar pair; der() forbidden inside perp). |
| `<objectives>` | `pro` | `implemented` | `elements` | — | `<objective>`(1..*) | Named scalar objectives declared inside a model or system. |
| `<objective>` | `pro` | `implemented` | `text` | `name*`:Ident, `sense*`:ObjSense | — | Named scalar objective expression with explicit sense (unit determines dual units). |
| `<events>` | `lite` | `implemented` | `elements` | — | `<when>`(1..*) | Hybrid state/time events (superdense time, Zeno guard). |
| `<when>` | `lite` | `implemented` | `elements` | `condition*`:Expr, `over`:IndexBinding | `<reinit>`(0..*), `<assign>`(0..*), `<elseWhen>`(0..*) | Rising-edge event clause. Actions evaluate simultaneously using pre() RHS; conflicting writes fail loudly. Trailing <elseWhen> clauses evaluate first-match exclusive. |
| `<elseWhen>` | `lite` | `implemented` | `elements` | `condition*`:Expr | `<reinit>`(0..*), `<assign>`(0..*) | Secondary event branch strictly inside <when> (evaluated first-match in document order). |
| `<reinit>` | `lite` | `implemented` | `empty` | `path*`:Path, `expr*`:Expr | — | Discontinuous reset of a role='state' variable at event instant (illegal on algebraic/parameter). |
| `<assign>` | `lite` | `implemented` | `empty` | `path*`:Path, `expr*`:Expr | — | Assignment to a role='discrete' variable inside <when>/<elseWhen> (illegal on continuous state/algebraic). |
| `<systems>` | `lite` | `implemented` | `elements` | — | `<system>`(1..*) | Top-level assembled systems (pure physics/algebra; zero solver/schedule). |
| `<system>` | `lite` | `implemented` | `elements` | `name*`:Ident, `discipline`:Discipline | `<description>`(0..1), `<sets>`(0..1), `<parameters>`(0..1), `<ports>`(0..1), `<variables>`(0..1), `<clocks>`(0..1), `<instances>`(0..1), `<connections>`(0..1), `<equations>`(0..1), `<constraints>`(0..1), `<disjunctions>`(0..1), `<logics>`(0..1), `<complementarities>`(0..1), `<piecewiseLinears>`(0..1), `<sosSets>`(0..1), `<objectives>`(0..1), `<events>`(0..1), `<initials>`(0..1), `<initialEquations>`(0..1), `<canvas>`(0..1) | Assembled system sharing full equation/constraint/disjunction/event expressiveness with <model>. |
| `<piecewiseLinears>` | `pro` | `implemented` | `elements` | — | `<piecewiseLinear>`(1..*) | Piecewise-linear response curves (e.g. coal heat-rate, turbine efficiency); auto-lowers convex epigraphs to LP and general curves to SOS2 MILP. |
| `<piecewiseLinear>` | `pro` | `implemented` | `empty` | `name*`:Ident, `over`:IndexBinding, `input*`:Expr, `output*`:Expr, `breakpoints*`:FloatList, `values*`:FloatList, `convexAutoLp`:Bool | — | Piecewise-linear relation output = pwl(input; breakpoints, values). Strictly increasing breakpoints; convexAutoLp=true uses LP epigraph when convex and epigraph-safe. |
| `<sosSets>` | `pro` | `implemented` | `elements` | — | `<sos>`(1..*) | Special Ordered Sets (SOS1 / SOS2) declared inside a model or system. |
| `<sos>` | `pro` | `implemented` | `empty` | `name*`:Ident, `over`:IndexBinding, `type*`:SosType, `vars*`:PathList, `weights`:FloatList | — | Special Ordered Set constraint (SOS1: at most 1 variable non-zero; SOS2: at most 2 adjacent variables non-zero). Variables must have finite bounds. |

### Layer: `data` (4 elements)

_Compile-time table binding and typed set instantiation with SHA-256 provenance._

| Element | Edition | Support | Content | Attributes (`*`=required) | Children | Description |
|---|---|---|---|---|---|---|
| `<tables>` | `lite` | `implemented` | `elements` | — | `<table>`(1..*) | Compile-time tabular datasets with SHA-256 provenance. |
| `<table>` | `lite` | `implemented` | `elements` | `name*`:TableName, `href`:RelativeHref, `format`:TableFormat, `sha256`:Sha256Hex | `<column>`(1..*), `<row>`(0..*) | Typed table; missing cells always fail loudly ([ESML-D003]). href and inline <row> are mutually exclusive. |
| `<column>` | `lite` | `implemented` | `empty` | `name*`:Ident, `type`:Ident, `isSymbol`:Bool, `unit`:UnitExpr, `isKey`:Bool | — | Typed column definition. unit triggers compile-time conversion to SI. |
| `<row>` | `lite` | `implemented` | `text` | — | — | Inline CSV row matching declared <column> count and types (trimmed per comma, RFC 4180 quoting). |

### Layer: `extension` (17 elements)

_Opt-in first-party extensions sharing core sets/units/expressions (materials, reactions, FMI, extern)._

| Element | Edition | Support | Content | Attributes (`*`=required) | Children | Description |
|---|---|---|---|---|---|---|
| `<extensions>` | `lite` | `implemented` | `elements` | — | `<extension>`(1..*) | Explicit opt-in extension registry declared immediately after <imports>. |
| `<extension>` | `lite` | `implemented` | `elements` | `ns*`:ExtensionNs, `tier*`:StabilityTier, `required`:Bool | `xs:any(##other)` | Declares an extension namespace URI and stability tier. Third-party payloads sit strictly in trailing foreign-namespace child elements. |
| `<materialPackages>` | `pro` | `implemented` | `elements` | — | `<materialPackage>`(1..*) | Declared thermophysics packages (external optional plugin boundary). |
| `<materialPackage>` | `pro` | `implemented` | `elements` | `name*`:Ident, `provider*`:PropertyProvider, `method*`:PropertyMethod, `components*`:Ident, `phases`:IdentList, `mixtureFile`:RelativeHref, `overlayDir`:RelativeHref, `gibbsDuhemGate`:GibbsDuhemGate, `requireFinite`:Bool, `sha256`:Sha256Hex | `<description>`(0..1), `<binaryParams>`(0..1) | Typed binding to external property provider (aligned with esml-mmprops runtime overlay: strict 4-tier BIP lookup + Gibbs-Duhem CONSISTENT gate). Implicit MMPROPS_DATA env forbidden in --strict mode. |
| `<binaryParams>` | `pro` | `implemented` | `elements` | `sourceTable`:TableName | `<bip>`(0..*) | Tier-1 explicit BIP overrides (highest priority in strict 4-tier lookup). Symmetric pairs (EOS) canonicalize alphabetically; asymmetric NRTL transposes (1<->2). |
| `<bip>` | `pro` | `implemented` | `empty` | `comp1*`:Ident, `comp2*`:Ident, `kij`:Float, `a12`:Float, `a21`:Float, `b12`:Float, `b21`:Float, `bUnit`:UnitExpr, `alpha12`:Float, `provenance*`:Text | — | Single Tier-1 explicit BIP record. PR/SRK/PC-SAFT allow kij only; NRTL requires a12, a21, b12, b21, alpha12, bUnit. |
| `<reactionSets>` | `pro` | `implemented` | `elements` | — | `<reactionSet>`(1..*) | Chemical reaction networks (compile-time element/mass/charge balance checked). |
| `<reactionSet>` | `pro` | `implemented` | `elements` | `name*`:Ident, `components*`:Ident, `checkBalance`:Bool | `<description>`(0..1), `<reaction>`(1..*) | Named reaction set over a species <set>; exposes qualified stoichiometric parameter <setName>.nu[r, i]. |
| `<reaction>` | `pro` | `implemented` | `empty` | `name*`:Ident, `stoich*`:StoichSpec, `rateKind*`:ReactionRateKind, `rateExpr`:Expr, `approach`:Float, `approachUnit`:UnitExpr | — | Single balanced reaction generating nu[name, species]. |
| `<extern>` | `pro` | `implemented` | `empty` | `library*`:RelativeHref, `symbol*`:Ident, `sha256*`:Sha256Hex, `manifest*`:RelativeHref, `abiVersion`:PosInt, `partialsSymbol`:Ident, `hessianSymbol`:Ident, `hvpSymbol`:Ident | — | External C-ABI binding (requires pinned Ed25519 trust manifest + sha256 in Strict policy, matching esml-extern/plugin_verify.rs; dev opt-in requires explicit CLI flag). |
| `<symbol>` | `lite` | `implemented` | `elements` | `equipmentClass*`:EquipmentClass, `variant`:ValveVariant, `actuator`:ActuatorKind, `viewMode`:ViewMode, `w*`:Float, `h*`:Float, `iconHref`:RelativeHref, `sha256`:Sha256Hex | `<portAnchor>`(0..*) | Optional trailing visual symbol block in <model> (esml.ext.canvas). Pure visual metadata; strictly solve-invariant. |
| `<portAnchor>` | `lite` | `implemented` | `empty` | `port*`:Ident, `side*`:PortSide, `offset`:Float, `nozzle`:NozzleStyle | — | Binds a real declared model <port> to a normalized boundary anchor for 2D/2.5D zero-jump routing (esml.ext.canvas). |
| `<canvas>` | `lite` | `implemented` | `elements` | `grid`:PosInt, `w*`:Float, `h*`:Float, `theme`:enum | `<node>`(0..*), `<edge>`(0..*), `<overlay>`(0..*), `<group>`(0..*) | Optional trailing system P&ID canvas block in <system> (esml.ext.canvas). Pure visual metadata; strictly solve-invariant; zero hardcoded RGB. |
| `<node>` | `lite` | `implemented` | `empty` | `instance*`:Ident, `x*`:Float, `y*`:Float, `rot`:Float, `mirrorX`:Bool, `mirrorY`:Bool, `zIndex`:Int | — | Places a real declared <instance> on the system <canvas> (esml.ext.canvas). |
| `<edge>` | `lite` | `implemented` | `empty` | `connection*`:ConnectionRef, `waypoints`:Waypoints, `medium`:CanvasMedium | — | Routes a real declared <connection> on the system <canvas> with semantic medium token (esml.ext.canvas). |
| `<overlay>` | `lite` | `implemented` | `empty` | `target*`:Path, `kind*`:OverlayKind, `x*`:Float, `y*`:Float, `format`:Text | — | Binds a real declared variable/parameter/port-variable path to a live DTIL/physics overlay widget (esml.ext.canvas). |
| `<group>` | `lite` | `implemented` | `empty` | `name*`:Ident, `label*`:Text, `x*`:Float, `y*`:Float, `w*`:Float, `h*`:Float | — | Named process zone box on the system <canvas> (esml.ext.canvas). |

### Layer: `task` (45 elements)

_Study specification binding systems to DOFs, horizon, risk, chance, bilevel, discretization, solver, and observables._

| Element | Edition | Support | Content | Attributes (`*`=required) | Children | Description |
|---|---|---|---|---|---|---|
| `<uncertainty>` | `pro` | `implemented` | `elements` | — | `<random>`(1..*), `<tree>`(0..1), `<scenarios>`(0..1), `<robustSet>`(0..*) | Explicit uncertainty specification at <system> or <task> scope (concrete scenarios never pollute reusable <model>). |
| `<random>` | `pro` | `implemented` | `empty` | `path*`:Path, `stage`:Ident, `tableCol`:TableColRef, `distribution`:RandomDistribution, `mean`:Value, `std`:Value | — | Declares an uncertain parameter path and reveal stage (multi-stage non-anticipativity checks transitive DAG). |
| `<tree>` | `pro` | `implemented` | `empty` | `stages*`:IdentList, `sourceTable`:TableName | — | Multi-stage scenario tree with explicit non-anticipativity constraints (NAC). Omitted => default 2-stage; sourceTable mandatory when \|stages\| > 2. |
| `<scenarios>` | `pro` | `implemented` | `elements` | `sourceTable`:TableName | `<scenario>`(0..*) | Discrete probability space (Omega, P). Probabilities must be > 0 and sum to 1.0 +/- 1e-6. sourceTable and inline <scenario> are mutually exclusive. |
| `<scenario>` | `pro` | `implemented` | `elements` | `name*`:Ident, `probability*`:Float | `<override>`(1..*) | Single discrete realization; MUST override every declared <random> path (no implicit inheritance). |
| `<robustSet>` | `pro` | `implemented` | `empty` | `name*`:Ident, `kind*`:RobustSetKind, `path*`:Path, `formulation`:RobustFormulation, `deviation*`:Value, `budget`:Expr, `budgetOver`:IdentList, `radius`:Expr, `stage`:Ident | — | Deterministic robust uncertainty set (box, Bertsimas-Sim budget, ellipsoidal) lowered to exact deterministic dual constraints. |
| `<tasks>` | `lite` | `implemented` | `elements` | — | `<task>`(1..*) | Single canonical task container shared by <esml> and <project>. |
| `<task>` | `lite` | `implemented` | `elements` | `name*`:Ident, `kind*`:TaskKind, `system`:Ident | `<description>`(0..1), `<tspan>`(0..1), `<schedule>`(0..1), `<overrides>`(0..1), `<fixed>`(0..1), `<free>`(0..1), `<selectObjective>`(0..1), `<multiObjective>`(0..1), `<uncertainty>`(0..1), `<risk>`(0..1), `<chance>`(0..*), `<bilevel>`(0..1), `<rollingHorizon>`(0..1), `<discretizations>`(0..1), `<partitions>`(0..1), `<dataBindings>`(0..1), `<perturbation>`(0..1), `<solver>`(0..1), `<solverParams>`(0..1), `<mipStart>`(0..1), `<observables>`(0..1), `<checks>`(0..1) | Study specification binding a system (or <bilevel> systems) to DOFs, horizon, uncertainty/risk, discretization, solver, and observables. |
| `<tspan>` | `lite` | `implemented` | `empty` | `start`:Duration, `end*`:Duration, `sampleStep`:Duration | — | Compact single-segment run horizon (equivalent to a single <continueFor>). |
| `<fixed>` | `lite` | `implemented` | `elements` | — | `<pin>`(1..*) | Task-level variable/decision pinning (strictly variables; use <overrides> for parameters). |
| `<pin>` | `lite` | `implemented` | `empty` | `path*`:Path, `value`:Value, `tableCol`:TableColRef, `unit`:UnitExpr | — | Pins a variable/decision path to a fixed value or table column. |
| `<free>` | `pro` | `implemented` | `elements` | — | `<release>`(1..*) | Task-level variable release for optimization/estimation (structural params forbidden). |
| `<release>` | `pro` | `implemented` | `empty` | `path*`:Path, `unit`:UnitExpr, `lower`:Float, `upper`:Float, `initial`:Float | — | Releases a variable or non-structural parameter path as a free optimization/estimation DOF. |
| `<selectObjective>` | `pro` | `implemented` | `empty` | `path*`:Path | — | Selects a declared model/system <objective> by path. |
| `<risk>` | `pro` | `implemented` | `empty` | `measure*`:RiskMeasure, `alpha`:Float, `weight`:Float, `ambiguity`:AmbiguityKind, `order`:WassersteinOrder, `groundNorm`:WassersteinNorm, `radius`:Float, `coordScale`:Value, `supportLower`:Value, `supportUpper`:Value | — | Mathematical risk functional and optional DRO ambiguity set. When measure='cvar', weight defaults to 1.0 (pure CVaR). For max objectives L_omega = -R_omega. Coupled sup_Q wraps (1-w)E_Q[L] + w*CVaR_Q[L]. |
| `<chance>` | `pro` | `implemented` | `empty` | `path*`:Path, `prob*`:Float, `bigM`:Float | — | Individual probabilistic chance constraint P(constraint holds) >= prob in (0, 1). Analytical Gaussian margin or discrete scenario Big-M MILP; equality constraints forbidden. |
| `<bilevel>` | `pro` | `implemented` | `elements` | `optimism`:Optimism | `<leader>`(1..1), `<follower>`(1..1), `<coupling>`(1..1) | Single-follower Stackelberg hierarchy with explicit typed coupling (both systems remain standalone valid). |
| `<leader>` | `pro` | `implemented` | `empty` | `system*`:Ident, `objectivePath*`:Path | — | Upper-level system and objective. |
| `<follower>` | `pro` | `implemented` | `empty` | `system*`:Ident, `objectivePath*`:Path | — | Lower-level system and objective (must be continuous convex for strongDuality/bigMKkt). |
| `<coupling>` | `pro` | `implemented` | `elements` | — | `<map>`(1..*) | Explicit leader<->follower variable/dual bindings so neither model hardcodes external instance names. |
| `<map>` | `pro` | `implemented` | `empty` | `from*`:Path, `to*`:Path | — | Binds exported leader/follower primal or dual path into an input parameter/port of the other level. |
| `<rollingHorizon>` | `pro` | `implemented` | `empty` | `set*`:Ident, `window*`:PosInt, `stride*`:PosInt, `carry*`:PathList, `terminalCostPath`:Path | — | Receding-horizon orchestration over a kind='time' set (overlap = window - stride). |
| `<discretizations>` | `lite` | `implemented` | `elements` | — | `<discretize>`(1..*) | Numerical discretization choices for continuous/time sets. |
| `<discretize>` | `lite` | `implemented` | `empty` | `set*`:Ident, `method*`:DiscretizeMethod, `intervals*`:PosInt, `order`:PosInt | — | Discretization transformation (fvmUpwind/bfdm/cfdm on continuous sets; radauCollocation on time sets in L3 esml-opt). |
| `<partitions>` | `lite` | `implemented` | `elements` | `strategy`:PartitionStrategy, `coord`:CoSimCoord, `commStep`:Duration | `<partition>`(1..*) | Co-simulation partitioning. |
| `<partition>` | `lite` | `implemented` | `empty` | `id*`:PosInt, `instances*`:PathList, `commStep`:Duration | — | Assigns instances to a 1-based partition (partition@commStep overrides partitions@commStep). |
| `<schedule>` | `lite` | `implemented` | `elements` | — | `<continueFor>`(0..*), `<continueUntil>`(0..*), `<reset>`(0..*), `<stop>`(0..*) | Timed simulation sequence (repeatableChoice allows interleaving continueFor/reset/continueUntil/stop). Either <tspan> OR <schedule> is used on simulate. |
| `<continueFor>` | `lite` | `implemented` | `empty` | `duration*`:Duration, `solver`:SolverName | — | Advance simulation by explicit duration. |
| `<continueUntil>` | `lite` | `implemented` | `empty` | `condition*`:Expr, `maxDuration*`:Duration | — | Advance until condition holds or maxDuration elapses (fails loudly on timeout). |
| `<reset>` | `lite` | `implemented` | `empty` | `path*`:Path, `expr*`:Expr | — | Explicit timed reset of a variable/input path. |
| `<stop>` | `lite` | `implemented` | `empty` | — | — | Cleanly terminates schedule. |
| `<dataBindings>` | `lite` | `implemented` | `elements` | — | `<bind>`(1..*) | Task-level measurement/validation table bindings. |
| `<bind>` | `lite` | `implemented` | `empty` | `sourceTable*`:TableName, `column*`:Ident, `path*`:Path | — | Binds a declared <table> column to a model path. |
| `<perturbation>` | `pro` | `implemented` | `empty` | `paths*`:PathList, `delta*`:Float | — | Baseline descriptor for sensitivity/surrogate tasks (sampling/perturbation params). |
| `<solver>` | `lite` | `implemented` | `empty` | `name*`:SolverName | — | Canonical solver backend selector (all tolerances live inside <solverParams>). |
| `<solverParams>` | `lite` | `implemented` | `elements` | — | `<param>`(1..*) | Strictly solver-only hyperparameters validated against solverParameterRegistry. |
| `<param>` | `lite` | `implemented` | `empty` | `name*`:Ident, `value*`:Value | — | Single solver hyperparameter key-value pair (legal ONLY inside <solverParams>). |
| `<observables>` | `lite` | `implemented` | `elements` | — | `<observable>`(1..*) | Task output selection. |
| `<observable>` | `lite` | `implemented` | `empty` | `path*`:Path, `at`:Path, `unit`:UnitExpr | — | Single recorded path (optional at='z.end' for continuous-set boundary sampling). |
| `<checks>` | `lite` | `implemented` | `elements` | — | `<check>`(1..*) | Verification assertions (pass iff \|actual - expected\| <= absTol + relTol * max(1, \|expected\|)). |
| `<check>` | `lite` | `implemented` | `empty` | `name*`:Ident, `path*`:Path, `atTime`:Duration, `expected*`:Float, `absTol`:Float, `relTol`:Float, `unit`:UnitExpr | — | Single quantitative assertion. |
| `<multiObjective>` | `pro` | `implemented` | `elements` | `method*`:MultiObjMethod, `paretoPoints`:PosInt, `relTol`:Float | `<objTerm>`(2..*) | Multi-objective optimization specification (lexicographic, epsilonConstraint, weightedSum, or paretoSweep). Mutually exclusive with <selectObjective> and <bilevel>. |
| `<objTerm>` | `pro` | `implemented` | `empty` | `path*`:Path, `priority`:PosInt, `weight`:Float, `epsilon`:Float | — | Single objective term inside <multiObjective> referencing a declared <objective>. |
| `<mipStart>` | `pro` | `implemented` | `elements` | — | `<startValue>`(1..*) | Primal MIP warm-start incumbent hints lowered to esml-opt-lp::PureMilpOptions::initial_incumbent. |
| `<startValue>` | `pro` | `implemented` | `empty` | `path*`:Path, `value*`:Float, `unit`:UnitExpr | — | Single variable initial incumbent hint inside <mipStart>. |

### Layer: `project` (5 elements)

_Multi-system / multi-task orchestration shell reusing core units/types/sets and identical <tasks>/<task>._

| Element | Edition | Support | Content | Attributes (`*`=required) | Children | Description |
|---|---|---|---|---|---|---|
| `<project>` | `lite` | `implemented` | `elements` | `schema*`:enum, `name*`:Ident, `version`:SemVer | `<metadata>`(0..1), `<imports>`(0..1), `<extensions>`(0..1), `<units>`(0..1), `<types>`(0..1), `<tables>`(0..1), `<sets>`(0..1), `<systemRefs>`(1..1), `<tasks>`(1..1), `<scenarioChain>`(0..1) | Multi-system study shell sharing core imports/units/types/sets/extensions and identical <tasks>/<task>. |
| `<systemRefs>` | `lite` | `implemented` | `elements` | — | `<systemRef>`(1..*) | Hash-pinned referenced system files. |
| `<systemRef>` | `lite` | `implemented` | `empty` | `name*`:Ident, `href*`:RelativeHref, `select`:Ident, `sha256`:Sha256Hex | — | Reference to one named <system> inside another ESML file (select required if file defines >1 system). |
| `<scenarioChain>` | `lite` | `implemented` | `elements` | — | `<chainStep>`(1..*) | Sequential multi-run parameter sweep (each chainStep runs independently unless carry='true'). |
| `<chainStep>` | `lite` | `implemented` | `elements` | `name*`:Ident, `tasks*`:IdentList, `carry`:Bool | `<override>`(0..*) | One sequential run step (structural parameter overrides forbidden). |

### Layer: `annotation` (7 elements)

_Non-semantic metadata and graphical layout payload._

| Element | Edition | Support | Content | Attributes (`*`=required) | Children | Description |
|---|---|---|---|---|---|---|
| `<metadata>` | `lite` | `implemented` | `elements` | — | `<title>`(0..1), `<description>`(0..1), `<author>`(0..*), `<license>`(0..1), `<source>`(0..1), `<provenance>`(0..1), `xs:any(##other)` | At most one non-semantic metadata block. Foreign-namespace child elements permitted trailing only (elementsOnly, zero xs:anyAttribute). |
| `<title>` | `lite` | `implemented` | `text` | — | — | Document title. |
| `<description>` | `lite` | `implemented` | `text` | — | — | Human-readable prose (element-only; no duplicate attribute form). |
| `<author>` | `lite` | `implemented` | `text` | — | — | Author entry. |
| `<license>` | `lite` | `implemented` | `text` | — | — | SPDX license identifier. |
| `<source>` | `lite` | `implemented` | `text` | — | — | Authoritative source citation or DOI. |
| `<provenance>` | `lite` | `implemented` | `text` | — | — | Origin note (clean-room derivation, paper ref). |

---

## 2. Enumerations

| Enum | Default | Values | Description |
|---|---|---|---|
| `VarRole` | `algebraic` | `algebraic`, `state`, `discrete` | Time-evolution role. 'state' is strictly reserved for variables appearing inside der(); discrete-time lagged variables remain 'algebraic' (or 'discrete' if integrality != continuous). |
| `Integrality` | `continuous` | `continuous`, `integer`, `binary`, `semiContinuous`, `semiInteger` | Value set of a variable/type: continuous, integer, binary, semiContinuous (x = 0 or lb <= x <= ub), or semiInteger (x = 0 or lb <= x <= ub, x in Z). |
| `PortRole` | — | `potential`, `flow`, `stream`, `signal` | Physical connector semantics; defines exact generated connection equations (RFC §2.2). |
| `Causality` | `local` | `local`, `input`, `output`, `independent` | Signal directionality; top-level unconnected input/output signal ports define the FMI 3.0 boundary. |
| `FlowDirection` | `bidirectional` | `inlet`, `outlet`, `bidirectional` | Port orientation metadata. Flow sign convention: positive INTO the component (Kirchhoff sum = 0). |
| `SetKind` | `discrete` | `discrete`, `ordered`, `cyclic`, `time`, `continuous` | Index set semantics. 'continuous' replaces v2 <domain> for 1D PDE coordinates. |
| `ObjSense` | — | `min`, `max` | Optimization objective sense. |
| `TaskKind` | — | `simulate`, `steady`, `optimize`, `estimate`, `control`, `sensitivity`, `validate`, `surrogate`, `linearize`, `modal` | Closed 10-kind task taxonomy. |
| `TableFormat` | — | `csv`, `tsv`, `arrowIpc` | Compile-time tabular formats. arrowIpc is planned pending offline pure-Rust crate vendoring. |
| `ExtrapPolicy` | `error` | `error`, `clamp` | Lookup/PWL extrapolation policy (wired on <lookup> and pwl()). |
| `RiskMeasure` | `expected` | `expected`, `cvar` | Mathematical risk functional over scenario losses L_omega (for max objectives, L_omega = -R_omega). |
| `AmbiguityKind` | `none` | `none`, `wasserstein` | Distributionally robust ambiguity set family (model semantics, NOT solver param). |
| `WassersteinOrder` | `1` | `1`, `2` | Wasserstein transport order p. Only p=1 (W_1) is implemented in esml-opt-stoch. |
| `WassersteinNorm` | `l1` | `l1`, `lInf` | Ground metric norm q matching esml-opt-stoch WassersteinNorm::{L1, LInf}. |
| `RobustSetKind` | — | `box`, `budget`, `ellipsoidal` | Deterministic uncertainty set geometry (box, Bertsimas-Sim budget, ellipsoidal). |
| `RobustFormulation` | `additive` | `additive`, `multiplicative` | Uncertainty parameterization: additive p + d*z vs multiplicative p*(1 + d*z), \|z\| <= 1. |
| `Optimism` | `optimistic` | `optimistic`, `pessimistic` | Stackelberg tie-breaking rule. pessimistic is rejected under KKT/strongDuality ([ESML-S145]). |
| `DiscretizeMethod` | — | `fvmUpwind`, `bfdm`, `cfdm`, `lobattoOcfe`, `radauCollocation` | Numerical discretization scheme (task-layer transformation). lobattoOcfe must be extracted from pde_macro.rs before deletion; radauCollocation lowers in L3 esml-opt. |
| `FunctionKind` | `pure` | `pure`, `external` | User-defined function implementation kind. |
| `Discipline` | — | `electrical`, `thermal`, `fluid`, `mechanical`, `chemical`, `control`, `market`, `multi` | Engineering discipline tag (replaces overloaded v2 'domain' on modelType/system). |
| `PropertyProvider` | — | `mmprops`, `builtinIf97`, `externalPlugin` | Optional external thermophysics provider plugin (outside ESML core IP boundary). |
| `PropertyMethod` | — | `IAPWS95`, `IAPWS-IF97`, `GERG2008`, `PC-SAFT`, `PR`, `SRK`, `NRTL`, `UNIQUAC`, `WILSON`, `IDEAL` | Closed thermodynamic method vocabulary using standard literature identifiers. |
| `GibbsDuhemGate` | `consistentOnly` | `consistentOnly`, `quarantineReport` | Gate for external DRS JSON records (case-insensitive check on external JSON field gibbs_duhem_grade == 'CONSISTENT'). quarantineReport logs non-CONSISTENT rows and falls through to Tier 3 without promoting them. |
| `ReactionRateKind` | — | `kinetic`, `equilibrium`, `conversion`, `gibbs` | Reaction closure formulation class. |
| `FmuMode` | — | `cs`, `me` | FMI 3.0 import mode: co-simulation (forces partition boundary) or model exchange. |
| `CoSimCoord` | `jacobi` | `jacobi`, `gaussSeidel` | Partition co-simulation coordination scheme (task-layer). |
| `StabilityTier` | — | `core`, `official`, `stableExt`, `experimentalExt` | Stability tier for extensions. |
| `PartitionStrategy` | `monolithic` | `monolithic`, `partitioned` | Execution partitioning strategy. |
| `SolverName` | — | `tsit5`, `rodas5p`, `fbdf`, `radau`, `pureLp`, `pureMilp`, `pureNlp`, `benders`, `kktMpec`, `ccg`, `ipopt`, `highs` | Closed canonical solver backend identifier. |
| `DecompositionMethod` | — | `extensive`, `benders`, `ph` | Stochastic decomposition strategy. |
| `GdpReformulation` | — | `bigM`, `hull`, `lbb` | GDP reformulation strategy. hull requires verified convex disjunct constraints and finite bounds. |
| `BilevelReformulation` | — | `strongDuality`, `bigMKkt`, `ccg` | Bilevel reformulation. strongDuality/bigMKkt valid ONLY for optimistic convex continuous followers. |
| `ChildOrder` | — | `sequence`, `repeatableChoice` | Generated XSD content model ordering. |
| `EquipmentClass` | — | `vessel`, `reactor`, `column`, `exchanger`, `pump`, `compressor`, `turbine`, `valve`, `pipe`, `junction`, `furnace`, `electrical`, `machine`, `instrument`, `control`, `source`, `sink`, `package` | 18 canonical industrial equipment symbol classes (ISO 10628 / ai4e-visual-elements v1.0). |
| `ValveVariant` | — | `gate`, `globe`, `ball`, `butterfly`, `control`, `check`, `psv` | 7 canonical industrial valve body variants (ISO 10628-2 / ai4e-visual-elements v1.0). |
| `ActuatorKind` | — | `handwheel`, `pneumatic`, `electric`, `hydraulic` | 4 canonical valve actuator symbol types (ai4e-visual-elements v1.0). |
| `ViewMode` | `iso2d` | `iso2d`, `cutaway25d` | Pixel-locked symbol view mode (ISO 10628 2D schematic vs 2.5D metallic cutaway). |
| `PortSide` | — | `left`, `right`, `top`, `bottom`, `center` | Canonical symbol boundary side for zero-jump port anchor placement. |
| `NozzleStyle` | `flange` | `flange`, `weld`, `signal`, `threaded`, `bushing`, `none` | Process or instrument nozzle connection style at a symbol port anchor. |
| `CanvasMedium` | — | `steam`, `water`, `gas`, `power`, `h2`, `signal` | Semantic process/signal medium token for <edge> rendering (zero hardcoded RGB). |
| `OverlayKind` | — | `badge`, `gauge`, `sparkline`, `heatMap` | DTIL / physics live overlay primitive kind. |
| `SosType` | — | `sos1`, `sos2` | Special Ordered Set type: sos1 (at most one non-zero) or sos2 (at most two adjacent non-zeros). |
| `MultiObjMethod` | — | `lexicographic`, `epsilonConstraint`, `weightedSum`, `paretoSweep` | Multi-objective optimization scalarization / Pareto frontier method. |
| `RandomDistribution` | — | `discrete`, `normal` | Probability distribution kind for <uncertainty><random> parameters (discrete scenarios or analytical Gaussian normal). |

---

## 3. Scalar Types

| Scalar | XSD Base | Pattern / Grammar | Description |
|---|---|---|---|
| `Ident` | `xs:string` | `^[A-Za-z_][A-Za-z0-9_]*$` | Canonical identifier; ASCII letter or underscore start, no double underscore. |
| `Path` | `xs:string` | `^[A-Za-z_][A-Za-z0-9_]*(\[[A-Za-z0-9_,'\s:]+\])?(\.[A-Za-z_][A-Za-z0-9_]*(\[[A-Za-z0-9_,'\s:]+\])?)*$` | Qualified dot path with optional validated subscripts/slices (e.g. iso.lmp['B2', :]); '__' forbidden in every segment. |
| `PathList` | `xs:string` | `^[A-Za-z_][A-Za-z0-9_\[\],'\.]*(\s*,\s*[A-Za-z_][A-Za-z0-9_\[\],'\.]*)*$` | Comma-separated Path list (optional ASCII whitespace around commas). |
| `IdentList` | `xs:string` | `^[A-Za-z_][A-Za-z0-9_]*(\s*,\s*[A-Za-z_][A-Za-z0-9_]*)*$` | Comma-separated Ident list (optional ASCII whitespace around commas). |
| `TableName` | `xs:string` | `^[A-Za-z_][A-Za-z0-9_]*(\.[A-Za-z_][A-Za-z0-9_]*)*$` | Logical dot-namespaced table name (e.g. grid.branch). |
| `TableColRef` | `xs:string` | `^[A-Za-z_][A-Za-z0-9_]*(\.[A-Za-z_][A-Za-z0-9_]*)*:[A-Za-z_][A-Za-z0-9_]*$` | Reference to a table column as tableName:columnName. |
| `IndexBinding` | `xs:string` | `exprGrammar.ebnf.indexBinding` | Unified binding grammar: 'i in S', '(i, j) in Lines', 'i in 1..N', optional '\| guardExpr'. |
| `RangeExpr` | `xs:string` | `^(-?[0-9]+\|[A-Za-z_][A-Za-z0-9_]*)\.\.(-?[0-9]+\|[A-Za-z_][A-Za-z0-9_]*)$` | Closed integer range 'lo..hi' using integer literals or structural parameters. |
| `UnitExpr` | `xs:string` | `^[A-Za-z0-9_*/^()\-]+$` | ASCII SI-anchored unit expression (use 'degC' for Celsius, 'deltaK' for differences, 'CUR' for currency). |
| `Expr` | `xs:string` | `exprGrammar.ebnf.expr` | Scalar/indexed mathematical expression in the single ESML v3.0 grammar. |
| `Bool` | `xs:boolean` | `^(true\|false)$` | Strict boolean ('true' or 'false'; '1'/'yes' rejected). |
| `Int` | `xs:integer` | `^-?[0-9]+$` | Signed 64-bit integer literal. |
| `PosInt` | `xs:positiveInteger` | `^[1-9][0-9]*$` | Strictly positive integer literal (>= 1). |
| `Float` | `xs:double` | `^-?([0-9]+(\.[0-9]*)?\|\.[0-9]+)([eE][+-]?[0-9]+)?$` | Finite IEEE-754 binary64 literal (NaN/Inf rejected). |
| `Value` | `xs:string` | `exprGrammar.ebnf.value` | Typed scalar literal, quoted member literal ('B1'), or bracket array/matrix literal ('[a, b]' / '[a, b; c, d]'). |
| `Sha256Hex` | `xs:string` | `^[0-9a-f]{64}$` | Lowercase 64-hex-digit SHA-256 content digest. |
| `RelativeHref` | `xs:string` | `^[A-Za-z0-9_]([A-Za-z0-9_\-]\|\.[A-Za-z0-9_\-])*(/[A-Za-z0-9_]([A-Za-z0-9_\-]\|\.[A-Za-z0-9_\-])*)*$` | Confined relative path (forbids absolute, drive/UNC, file://, '..', dotfiles, NUL). Also canonicalized at runtime to stay under declaring directory. |
| `FmuRef` | `xs:string` | `^fmu:[A-Za-z0-9_]([A-Za-z0-9_\-]\|\.[A-Za-z0-9_\-])*(/[A-Za-z0-9_]([A-Za-z0-9_\-]\|\.[A-Za-z0-9_\-])*)*\.fmu$` | Confined relative FMU 3.0 archive reference (e.g. 'fmu:models/ctrl.fmu'). |
| `LibraryCoord` | `xs:string` | `^[A-Za-z0-9_.-]+(/[A-Za-z0-9_.-]+)*@[0-9]+(\.[0-9]+){0,2}(-[A-Za-z0-9.-]+)?$` | Versioned package coordinate (e.g. esml.std@3). |
| `SemVer` | `xs:string` | `^[0-9]+\.[0-9]+\.[0-9]+(-[A-Za-z0-9.-]+)?(\+[A-Za-z0-9.-]+)?$` | Semantic version string (MAJOR.MINOR.PATCH). |
| `Uri` | `xs:anyURI` | `^https?://[A-Za-z0-9._\-/:#?&=]+$` | Absolute HTTP(S) URI identifying an extension namespace. |
| `Duration` | `xs:string` | `^[0-9]+(\.[0-9]+)?([eE][+-]?[0-9]+)?(ns\|us\|ms\|s\|min\|h\|d)$` | Explicit time duration with SI suffix ('d' = fixed 86400 s). |
| `StoichSpec` | `xs:string` | `^[A-Za-z0-9_]+:-?[0-9]+(\.[0-9]+)?(\s*,\s*[A-Za-z0-9_]+:-?[0-9]+(\.[0-9]+)?)*$` | Comma-separated species:coeff entries (e.g. 'CO:-1,H2O:-1,CO2:1,H2:1'). |
| `SetMemberLit` | `xs:string` | `^'[^'\r\n]+'$` | Quoted set-member literal (e.g. 'B2', '101', 'BUS-1'). |
| `MemberList` | `xs:string` | `^[^,\r\n]+(\s*,\s*[^,\r\n]+)*$` | Comma-separated inline discrete set members (trimmed per token; no empty tokens). |
| `Text` | `xs:string` | `—` | Free UTF-8 prose. |
| `ExtensionNs` | `xs:string` | `^(https?://[A-Za-z0-9._\-/:#?&=]+\|[a-z][a-z0-9]*(\.[a-z][a-z0-9]*)+)$` | Extension namespace URI (https://...) or official dot-qualified extension ID (e.g. 'esml.ext.canvas'). |
| `ConnectionRef` | `xs:string` | `^[A-Za-z_][A-Za-z0-9_]*(\.[A-Za-z_][A-Za-z0-9_]*)*(->[A-Za-z_][A-Za-z0-9_]*(\.[A-Za-z_][A-Za-z0-9_]*)*)?$` | Reference to a declared <connection> either by connection@name ('c_feed') or exact endpoint pair ('instA.portA->instB.portB'). |
| `Waypoints` | `xs:string` | `^-?([0-9]+(\.[0-9]*)?\|\.[0-9]+),-?([0-9]+(\.[0-9]*)?\|\.[0-9]+)(;-?([0-9]+(\.[0-9]*)?\|\.[0-9]+),-?([0-9]+(\.[0-9]*)?\|\.[0-9]+))*$` | Semicolon-separated orthogonal 2D canvas waypoints 'x1,y1;x2,y2'. |
| `FloatList` | `xs:string` | `^-?([0-9]+(\.[0-9]*)?\|\.[0-9]+)([eE][+-]?[0-9]+)?(\s*,\s*-?([0-9]+(\.[0-9]*)?\|\.[0-9]+)([eE][+-]?[0-9]+)?)*$` | Comma-separated list of finite IEEE-754 binary64 literals (NaN/Inf rejected). |

---

## 4. Standard Library (`esml.std@3`)

### 4.1 SI Base Units

| Unit | Dimension | Description |
|---|---|---|
| `kg` | `M` | mass |
| `m` | `L` | length |
| `s` | `T` | time |
| `K` | `Theta` | thermodynamic temperature |
| `mol` | `N` | amount of substance |
| `A` | `I` | electric current |
| `cd` | `J` | luminous intensity |
| `rad` | `1` | plane angle |
| `CUR` | `CUR` | currency base dimension (abstract monetary unit, e.g. USD/CNY/EUR mapped via project unit) |
| `1` | `1` | dimensionless unity |

### 4.2 Derived Units

| Unit | Base | Scale | Offset | Affine | Notes |
|---|---|---|---|---|---|
| `g` | `kg` | `0.001` | `0.0` | `false` | — |
| `km` | `m` | `1000.0` | `0.0` | `false` | — |
| `min` | `s` | `60.0` | `0.0` | `false` | — |
| `h` | `s` | `3600.0` | `0.0` | `false` | — |
| `d` | `s` | `86400.0` | `0.0` | `false` | Fixed 86400 SI seconds (no DST/leap seconds). |
| `degC` | `K` | `1.0` | `273.15` | `true` | ASCII canonical Celsius; allowed only on affine Temperature points, never TemperatureDifference. |
| `deltaK` | `K` | `1.0` | `0.0` | `false` | Temperature difference unit. |
| `N` | `kg*m/s^2` | `1.0` | `0.0` | `false` | — |
| `Pa` | `kg/(m*s^2)` | `1.0` | `0.0` | `false` | — |
| `kPa` | `Pa` | `1000.0` | `0.0` | `false` | — |
| `MPa` | `Pa` | `1000000.0` | `0.0` | `false` | — |
| `bar` | `Pa` | `100000.0` | `0.0` | `false` | — |
| `Pag` | `Pa` | `1.0` | `101325.0` | `true` | ISO 2533 standard-atmosphere gauge pressure in Pa (p_abs = p_g + 101325.0 Pa); affine point scale, forbidden in compound units and affine sums/products. |
| `kPag` | `Pa` | `1000.0` | `101325.0` | `true` | ISO 2533 standard-atmosphere gauge pressure in kPa (p_abs = p_g * 1e3 + 101325.0 Pa); affine point scale, forbidden in compound units and affine sums/products. |
| `MPag` | `Pa` | `1000000.0` | `101325.0` | `true` | ISO 2533 standard-atmosphere gauge pressure in MPa (p_abs = p_g * 1e6 + 101325.0 Pa); affine point scale, forbidden in compound units and affine sums/products. |
| `barg` | `Pa` | `100000.0` | `101325.0` | `true` | ISO 2533 standard-atmosphere gauge pressure in bar (p_abs = p_g * 1e5 + 101325.0 Pa); affine point scale, forbidden in compound units and affine sums/products. |
| `J` | `kg*m^2/s^2` | `1.0` | `0.0` | `false` | — |
| `kJ` | `J` | `1000.0` | `0.0` | `false` | — |
| `MJ` | `J` | `1000000.0` | `0.0` | `false` | — |
| `kWh` | `J` | `3600000.0` | `0.0` | `false` | — |
| `MWh` | `J` | `3600000000.0` | `0.0` | `false` | — |
| `W` | `kg*m^2/s^3` | `1.0` | `0.0` | `false` | — |
| `kW` | `W` | `1000.0` | `0.0` | `false` | — |
| `MW` | `W` | `1000000.0` | `0.0` | `false` | — |
| `V` | `W/A` | `1.0` | `0.0` | `false` | — |
| `kmol` | `mol` | `1000.0` | `0.0` | `false` | — |

### 4.3 Canonical Quantity Types

| Type | Unit | Integrality | Default | Bounds |
|---|---|---|---|---|
| `Real` | `1` | `continuous` | `0.0` | — |
| `Integer` | `1` | `integer` | `0` | — |
| `Flag` | `1` | `binary` | `0` | — |
| `Length` | `m` | `continuous` | `0.0` | — |
| `Time` | `s` | `continuous` | `0.0` | — |
| `Mass` | `kg` | `continuous` | `0.0` | — |
| `Moles` | `mol` | `continuous` | `0.0` | — |
| `Temperature` | `K` | `continuous` | `298.15` | — |
| `TemperatureDifference` | `K` | `continuous` | `0.0` | — |
| `Acceleration` | `m/s^2` | `continuous` | `0.0` | — |
| `Velocity` | `m/s` | `continuous` | `0.0` | — |
| `Volume` | `m^3` | `continuous` | `0.0` | — |
| `Density` | `kg/m^3` | `continuous` | `1000.0` | — |
| `MassConcentration` | `kg/m^3` | `continuous` | `0.0` | — |
| `MassFraction` | `1` | `continuous` | `0.0` | [0.0, 1.0] |
| `MassFlow` | `kg/s` | `continuous` | `0.0` | — |
| `MolarFlow` | `mol/s` | `continuous` | `0.0` | — |
| `MolarMass` | `kg/mol` | `continuous` | `0.0` | — |
| `Pressure` | `Pa` | `continuous` | `101325.0` | — |
| `PressureDifference` | `Pa` | `continuous` | `0.0` | — |
| `Power` | `W` | `continuous` | `0.0` | — |
| `Energy` | `J` | `continuous` | `0.0` | — |
| `SpecificEnthalpy` | `J/kg` | `continuous` | `0.0` | — |
| `VolumetricEnergy` | `J/m^3` | `continuous` | `0.0` | — |
| `Angle` | `rad` | `continuous` | `0.0` | — |
| `Voltage` | `V` | `continuous` | `0.0` | — |
| `Current` | `A` | `continuous` | `0.0` | — |
| `Currency` | `CUR` | `continuous` | `0.0` | — |
| `EnergyPrice` | `CUR/J` | `continuous` | `0.0` | — |
| `PowerCostRate` | `CUR/s` | `continuous` | `0.0` | — |
| `Susceptance` | `W/rad` | `continuous` | `0.0` | — |

---

## 5. Built-in Functions

| Function | Category | Parameters | Returns | Edition | Support |
|---|---|---|---|---|---|
| `der` | `calculus` | `x: RealUnit` | `RealUnit/s` | `lite` | `implemented` |
| `timeIntegral` | `calculus` | `expr: RealUnit` | `RealUnit*s` | `lite` | `implemented` |
| `spatialIntegral` | `continuousSet` | `expr: RealUnit`, `z: ContinuousSet` | `RealUnit*dim(z)` | `lite` | `implemented` |
| `partial` | `continuousSet` | `u: RealUnit`, `z: ContinuousSet` | `RealUnit/dim(z)` | `lite` | `implemented` |
| `partial2` | `continuousSet` | `u: RealUnit`, `z: ContinuousSet` | `RealUnit/dim(z)^2` | `lite` | `implemented` |
| `pre` | `hybrid` | `x: Any` | `typeof(x)` | `lite` | `implemented` |
| `edge` | `hybrid` | `cond: Bool` | `Bool` | `lite` | `implemented` |
| `noEvent` | `hybrid` | `expr: Any` | `typeof(expr)` | `lite` | `implemented` |
| `ifelse` | `logic` | `cond: Bool`, `a: T`, `b: T` | `T` | `lite` | `implemented` |
| `inStream` | `stream` | `portVar: StreamVar` | `typeof(portVar)` | `lite` | `planned` |
| `actualStream` | `stream` | `portVar: StreamVar` | `typeof(portVar)` | `lite` | `planned` |
| `sum` | `reduction` | `binding: IndexBinding`, `expr: RealUnit` | `RealUnit` | `lite` | `implemented` |
| `prod` | `reduction` | `binding: IndexBinding`, `expr: Real` | `Real` | `lite` | `implemented` |
| `minOf` | `reduction` | `binding: IndexBinding`, `expr: RealUnit` | `RealUnit` | `lite` | `implemented` |
| `maxOf` | `reduction` | `binding: IndexBinding`, `expr: RealUnit` | `RealUnit` | `lite` | `implemented` |
| `card` | `set` | `s: DiscreteSet` | `Int` | `lite` | `implemented` |
| `inSet` | `set` | `elem: MemberOrTuple`, `s: DiscreteSet` | `Bool` | `lite` | `implemented` |
| `common` | `set` | `s1: DiscreteSet`, `s2: DiscreteSet` | `DiscreteSet` | `lite` | `implemented` |
| `prev` | `set` | `idx: OrderedElem` | `OrderedElem` | `lite` | `implemented` |
| `prevK` | `set` | `idx: OrderedElem`, `k: ConstPosInt` | `OrderedElem` | `lite` | `implemented` |
| `next` | `set` | `idx: OrderedElem` | `OrderedElem` | `lite` | `implemented` |
| `nextK` | `set` | `idx: OrderedElem`, `k: ConstPosInt` | `OrderedElem` | `lite` | `implemented` |
| `first` | `set` | `s: OrderedSet` | `Member` | `lite` | `implemented` |
| `last` | `set` | `s: OrderedSet` | `Member` | `lite` | `implemented` |
| `ord` | `set` | `elem: Member`, `s: OrderedSet` | `PosInt` | `lite` | `implemented` |
| `dt` | `timeSet` | `t: TimeSet` | `Time` | `lite` | `implemented` |
| `clockTick` | `clock` | `c: Clock` | `Bool` | `lite` | `implemented` |
| `previous` | `clock` | `x: ClockedVar` | `typeof(x)` | `lite` | `implemented` |
| `hold` | `clock` | `x: ClockedVar` | `typeof(x)` | `lite` | `implemented` |
| `subSample` | `clock` | `x: ClockedVar`, `n: ConstPosInt` | `typeof(x)` | `lite` | `implemented` |
| `superSample` | `clock` | `x: ClockedVar`, `n: ConstPosInt` | `typeof(x)` | `lite` | `implemented` |
| `firstTick` | `clock` | `c: Clock` | `Bool` | `lite` | `implemented` |
| `exp` | `math` | `x: Real` | `Real` | `lite` | `implemented` |
| `ln` | `math` | `x: Real` | `Real` | `lite` | `implemented` |
| `sqrt` | `math` | `x: RealUnit` | `RealUnit^(1/2)` | `lite` | `implemented` |
| `abs` | `math` | `x: RealUnit` | `RealUnit` | `lite` | `implemented` |
| `sin` | `math` | `x: Angle` | `Real` | `lite` | `implemented` |
| `cos` | `math` | `x: Angle` | `Real` | `lite` | `implemented` |
| `tan` | `math` | `x: Angle` | `Real` | `lite` | `implemented` |
| `min` | `math` | `a: T`, `b: T` | `T` | `lite` | `implemented` |
| `max` | `math` | `a: T`, `b: T` | `T` | `lite` | `implemented` |
| `pwl` | `data` | `x: XUnit`, `xCol: TableColRef`, `yCol: TableColRef`, `extrap: ExtrapPolicy` | `YUnit` | `pro` | `planned` |
| `implies` | `propositional` | `a: Bool`, `b: Bool` | `Bool` | `pro` | `implemented` |
| `iff` | `propositional` | `a: Bool`, `b: Bool` | `Bool` | `pro` | `implemented` |
| `atMost` | `propositional` | `k: ConstInt`, `args: BoolList` | `Bool` | `pro` | `implemented` |
| `atLeast` | `propositional` | `k: ConstInt`, `args: BoolList` | `Bool` | `pro` | `implemented` |
| `exactly` | `propositional` | `k: ConstInt`, `args: BoolList` | `Bool` | `pro` | `implemented` |
| `notBoth` | `propositional` | `a: Bool`, `b: Bool` | `Bool` | `pro` | `implemented` |
| `materials.h` | `materialsExt` | `pkg: MaterialSlot`, `T: Temperature`, `P: Pressure`, `w: MassFractionVec` | `SpecificEnthalpy` | `pro` | `planned` |
| `materials.molarMass` | `materialsExt` | `pkg: MaterialSlot`, `species: Member` | `MolarMass` | `pro` | `planned` |
| `materials.gibbsMin` | `materialsExt` | `pkg: MaterialSlot`, `T: Temperature`, `P: Pressure`, `wIn: MassFractionVec`, `rxn: ReactionSetRef` | `MassFractionVec` | `pro` | `planned` |

---

## 6. Task Kind Matrix & Solver Parameter Registry

### 6.1 Task Kinds

| TaskKind | Edition | Support | Required Children | Allowed Children |
|---|---|---|---|---|
| `simulate` | `lite` | `implemented` | — | `<description>`, `<tspan>`, `<schedule>`, `<overrides>`, `<fixed>`, `<discretizations>`, `<partitions>`, `<solver>`, `<solverParams>`, `<observables>`, `<checks>` |
| `steady` | `lite` | `implemented` | — | `<description>`, `<overrides>`, `<fixed>`, `<discretizations>`, `<solver>`, `<solverParams>`, `<observables>`, `<checks>` |
| `optimize` | `pro` | `implemented` | — | `<description>`, `<tspan>`, `<overrides>`, `<fixed>`, `<free>`, `<selectObjective>`, `<uncertainty>`, `<risk>`, `<chance>`, `<bilevel>`, `<rollingHorizon>`, `<discretizations>`, `<solver>`, `<solverParams>`, `<observables>`, `<checks>`, `<multiObjective>`, `<mipStart>` |
| `estimate` | `pro` | `implemented` | `<dataBindings>` | `<description>`, `<tspan>`, `<overrides>`, `<fixed>`, `<free>`, `<dataBindings>`, `<solver>`, `<solverParams>`, `<observables>`, `<checks>` |
| `control` | `pro` | `implemented` | `<rollingHorizon>` | `<description>`, `<tspan>`, `<overrides>`, `<fixed>`, `<free>`, `<selectObjective>`, `<rollingHorizon>`, `<dataBindings>`, `<solver>`, `<solverParams>`, `<observables>`, `<checks>` |
| `sensitivity` | `pro` | `implemented` | `<perturbation>` | `<description>`, `<tspan>`, `<overrides>`, `<fixed>`, `<perturbation>`, `<solver>`, `<solverParams>`, `<observables>`, `<checks>` |
| `validate` | `lite` | `implemented` | `<dataBindings>` | `<description>`, `<tspan>`, `<schedule>`, `<overrides>`, `<fixed>`, `<dataBindings>`, `<solver>`, `<solverParams>`, `<observables>`, `<checks>` |
| `surrogate` | `pro` | `implemented` | `<perturbation>` | `<description>`, `<tspan>`, `<overrides>`, `<fixed>`, `<perturbation>`, `<solver>`, `<solverParams>`, `<observables>`, `<checks>` |
| `linearize` | `lite` | `implemented` | — | `<description>`, `<overrides>`, `<fixed>`, `<solver>`, `<solverParams>`, `<observables>`, `<checks>` |
| `modal` | `lite` | `implemented` | — | `<description>`, `<overrides>`, `<fixed>`, `<solver>`, `<solverParams>`, `<observables>`, `<checks>` |

### 6.2 Solver Parameter Registry (`<solverParams><param/>` only)

| Parameter | Type | Backend | Support |
|---|---|---|---|
| `absTol` | `Float` | `all` | `implemented` |
| `relTol` | `Float` | `all` | `implemented` |
| `saveEvery` | `Duration` | `dae` | `implemented` |
| `maxSteps` | `PosInt` | `dae` | `implemented` |
| `mipRelGap` | `Float` | `milp` | `implemented` |
| `mipAbsGap` | `Float` | `milp` | `implemented` |
| `intTol` | `Float` | `milp` | `implemented` |
| `feasibilityTol` | `Float` | `lp/milp/nlp` | `implemented` |
| `ipmTol` | `Float` | `lp/nlp` | `implemented` |
| `maxNodes` | `PosInt` | `milp` | `implemented` |
| `maxGmiRounds` | `Int` | `milp` | `implemented` |
| `enableGmiCuts` | `Bool` | `milp` | `implemented` |
| `timeLimit` | `Duration` | `all` | `implemented` |
| `parallelWorkers` | `PosInt` | `all` | `implemented` |
| `decompositionMethod` | `DecompositionMethod` | `stochastic` | `implemented` |
| `bendersMaxIters` | `PosInt` | `stochastic` | `implemented` |
| `bendersCutLimit` | `PosInt` | `stochastic` | `implemented` |
| `thetaLb` | `Float` | `stochastic` | `implemented` |
| `gdpReformulation` | `GdpReformulation` | `gdp` | `implemented` |
| `bigMPrimal` | `Float` | `gdp/bilevel` | `implemented` |
| `bigMDual` | `Float` | `bilevel` | `implemented` |
| `bilevelReformulation` | `BilevelReformulation` | `bilevel` | `implemented` |
| `leakageTol` | `Float` | `bilevel` | `implemented` |
| `ccgMaxIters` | `PosInt` | `bilevel/robust` | `planned` |
| `upwindEps` | `Float` | `pde` | `implemented` |

---

## 7. Diagnostic Catalogue

| Code | Severity | Message Template |
|---|---|---|
| `ESML-P000` | `error` | XML lexical/well-formedness error: {detail}. |
| `ESML-P001` | `error` | Unknown element <{tag}> under <{parent}>. |
| `ESML-P002` | `error` | Unknown attribute '{attr}' on <{tag}>. |
| `ESML-P003` | `error` | Legacy v2 spelling '{found}' rejected in v3; run 'esml migrate' (target: '{canonical}'). |
| `ESML-P004` | `error` | Invalid identifier '{name}': must match ^[A-Za-z_][A-Za-z0-9_]*$ and contain no '__'. |
| `ESML-P005` | `error` | Invalid value '{value}' for enum {enum}; allowed: {allowed}. |
| `ESML-P006` | `error` | Attribute constraint violation on <{tag}>: {detail}. |
| `ESML-U001` | `error` | Dimensional mismatch: expected {expected}, got {actual}. |
| `ESML-U002` | `error` | Illegal affine unit operation on '{unit}': {detail}. |
| `ESML-U005` | `error` | Missing explicit unit on non-zero literal for dimensioned type '{type}' in --strict mode. |
| `ESML-T001` | `error` | Unresolved set/index/symbol '{name}'. |
| `ESML-T002` | `error` | Ordered-set boundary error: {op} out of range on set '{set}'. |
| `ESML-T003` | `error` | Expected Bool/binary operand in <logic>, got '{actual}'. |
| `ESML-T004` | `error` | Empty set reduction '{op}' has no identity element. |
| `ESML-D001` | `error` | Resource '{target}' missing SHA-256 digest in --strict mode. |
| `ESML-D002` | `error` | Resource '{target}' SHA-256 mismatch (expected {expected}, got {actual}). |
| `ESML-D003` | `error` | Table '{table}' missing value at row {row}, column '{col}'. |
| `ESML-D004` | `error` | Path '{href}' violates declaring-directory confinement (absolute, '..', dotfile, URI, or symlink escape). |
| `ESML-D005` | `error` | Table '{table}' malformed row or exceeding resource limits: {detail}. |
| `ESML-D006` | `error` | Duplicate key '{key}' in table '{table}'. |
| `ESML-M001` | `error` | Reaction '{rxn}' violates element/mass/charge balance (residual {res}). |
| `ESML-M002` | `error` | Runtime DRS overlay record '{system}' rejected by Gibbs-Duhem gate (grade='{grade}', required='CONSISTENT'). |
| `ESML-M003` | `error` | Runtime overlay file '{file}' contains non-finite value (NaN/Inf) or invalid JSON. |
| `ESML-M004` | `error` | No BIP found for pair ({c1}, {c2}) across Tiers 1-3 (explicit, runtime DRS, built-in DRS); Tier-4 fail-loud refuses silent 0.0 fallback. |
| `ESML-M005` | `error` | Conflicting or method-incompatible BIP records for pair ({c1}, {c2}). |
| `ESML-S129` | `error` | Solver hyperparameter '{name}' leaked into model/task element <{tag}>; move inside <solverParams>. |
| `ESML-S130` | `error` | Scenario override path '{path}' is not declared in <uncertainty><random>. |
| `ESML-S131` | `error` | Disjunction '{name}' hull reformulation requires finite bounds and verified convex constraints. |
| `ESML-S132` | `error` | Local declaration '{name}' shadows imported library definition '{origin}'. |
| `ESML-S133` | `error` | Non-anticipativity violated: stage '{stage}' element '{name}' transitively depends on future-stage symbol '{path}'. |
| `ESML-S140` | `error` | Zeno/superdense iteration limit exceeded at t={time}. |
| `ESML-S141` | `error` | Conflicting or illegal reinit/assign on '{path}' (role='{role}'). |
| `ESML-S143` | `error` | Invalid scenario tree/probabilities: {detail}. |
| `ESML-S144` | `error` | Invalid risk/DRO/chance specification: {detail}. |
| `ESML-S145` | `error` | Unsound bilevel reformulation '{reform}' for optimism='{optimism}' or nonconvex/MILP follower. |
| `ESML-S146` | `error` | Nesting depth limit exceeded or clock-domain typing error: {detail}. |
| `ESML-S147` | `error` | Clock/continuous boundary violation: {detail}. |
| `ESML-X001` | `error` | Required extension '{ns}' is unsupported by this runtime. |
| `ESML-E001` | `error` | Solver execution failed: {detail}. |
| `ESML-V901` | `error` | Feature '{feature}' requires Pro edition or is marked support='planned' in this build. |
| `ESML-C001` | `error` | Dangling <portAnchor port='{port}'> in <model name='{model}'>: port is not declared in <ports>. |
| `ESML-C002` | `error` | Dangling <node instance='{instance}'> in <system name='{system}'>: instance is not declared in <instances>. |
| `ESML-C003` | `error` | Dangling <edge connection='{connection}'> in <system name='{system}'>: connection does not match any declared <connection>. |
| `ESML-C004` | `error` | Dangling <overlay target='{target}'> in <system name='{system}'>: target does not resolve to any declared instance variable, parameter, or port variable. |
| `ESML-C005` | `error` | Invalid esml.ext.canvas attribute in {context}: {detail}. |
