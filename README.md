# esml-language — ESML (Energy System Modeling Language) Open Standard

**ESML (Energy System Modeling Language)** is an **open, declarative, equation-based modeling standard** for multi-energy, power, thermal, and chemical process systems.

**ESML Open Standard v3.0** defines a minimal, orthogonal **5-Pillar Semantic Kernel + 3 Non-Axiomatic Boundary Contracts** covering **`142` canonical elements** and **`10` task kinds**, with a **lossless dual-surface architecture** (compact text primary surface **ESML-T** `.esml` $\leftrightarrow$ canonical XML interchange surface `.esml.xml`), structured `[ESML-*]` diagnostic contracts, a complete machine-readable Single Source of Truth (SSOT), and **open conformance test cases** verifiable by conforming ESML engines (such as `esml-engine`).

> **Open Standard Boundary**:
> - `esml-language` is strictly a **pure open specification, schema, and conformance test-case repository** (`0` solver code, `0` reference interpreter). Any conforming ESML engine (such as `esml-engine`) validates compliance directly against [`spec/`](spec/), [`xsd/v3/`](xsd/v3/), and [`conformance/`](conformance/).
> - **Legacy ESML v2.1 XML-Only Baseline**: Preserved intact at annotated tag [`v2.1.0-legacy-xml`](https://github.com/ai4energy/esml-language/releases/tag/v2.1.0-legacy-xml) (and legacy `SPEC.md` / `xsd/esml-*.xsd` / `D-skeleton/`…`X-use/` directories remain in-tree with all 8 legacy `make check` gates passing).

---

## ESML v3.0 Architecture at a Glance

### Five Orthogonal Modeling Pillars (`P1`–`P5`)

| Pillar | Scope | Core Guarantees |
|---|---|---|
| **`P1` Quantities, Units & Affine References** | 8D SI dimension group $\mathcal{D}=\mathbb{Z}^8$, linear vs. affine point scales (`degC`, `barg`, `kPag`), user-defined SI-anchored units/types | Static dimensional soundness (`[ESML-U001]`), affine torsor guard (`[ESML-U002]`), explicit literal units (`[ESML-U005]`) |
| **`P2` Declarative Models & Acausal Composition** | Typed hierarchical `model`/`system`, parametric `set` domains, `portType` (`potential`/`flow`/`stream`/`signal`), pure `function` macros | Fully acausal topology, zero port shadowing (`[ESML-S132]`), compile-time index bounds (`[ESML-T001]`/`[ESML-T002]`) |
| **`P3` Mathematical Relations & Feasibility** | Acausal `equation`, `constraint`, Kirchhoff $\llbracket \text{connect} \rrbracket$ conservation, `complementarity`, `ifelse`, `objective`, integer/binary integrality, GDP/PWL/SOS derived sugar | Zero hidden solver/name special-cases; complete declarative lowering |
| **`P4` Time, Differentiation & Hybrid Dynamics** | Continuous `der`/`timeIntegral`, 1D spatial `partial`/`partial2`/`spatialIntegral`, hybrid superdense `when`/`reinit`/`assign`, multi-rate synchronous `clocks`/`clock` | Exact rational integer-grid clock ticks, Zeno guard (`[ESML-S140]`), role & clock-domain typing (`[ESML-S141]`/`[ESML-S146]`/`[ESML-S147]`) |
| **`P5` Tasks, Decisions & Study Lifting** | Single-model multi-task algebra (`P5a`: `steady`, `simulate`, `optimize`, `estimate`, `control`, `sensitivity`, `validate`, `surrogate`, `linearize`, `modal`) + study orchestration (`P5b`: `uncertainty`/`risk`/`chance`, `bilevel`, `discretize`, `rollingHorizon`, `schedule`, `partitions`, `dataBindings`, `checks`, `project`/`scenarioChain`) | One physical model derives all `10` study task kinds without mutating physics |

### Three Non-Axiomatic Boundary Contracts (`C1`–`C3`)

- **Contract `C1` (Compilation, Bijection & Determinism)**: Five-stage lowering (`L0`–`L4`), ESML-T (`.esml`) $\leftrightarrow$ canonical XML (`.esml.xml`) bijection, formatter idempotence `fmt(fmt(x)) == fmt(x)`, `2x 0-ULP` bit-exact determinism, and strict solver-parameter isolation (`[ESML-S129]`).
- **Contract `C2` (External Pure Oracles & Thermophysics)**: Pure deterministic `extern` C-ABI, `materialPackage`/`bip`, `reactionSet`/`reaction`, and FMU contracts with explicit `PropertyMethod` binding, conservation/Gibbs-Duhem gates (`[ESML-M001]`/`[ESML-M002]`/`[ESML-M004]`), and cryptographic provenance.
- **Contract `C3` (Non-Semantic Annotations & Visual Canvas)**: Metadata and visual `esml.ext.canvas` (`symbol`/`canvas`/`node`/`edge`/`overlay`/`group`) annotations guaranteed to erase cleanly with **`0-ULP` zero impact** on physical observables (`[ESML-C001]`–`[ESML-C005]`).

---

## Repository Layout

| Path | Contents |
|---|---|
| [`spec/SEMANTIC_KERNEL.md`](spec/SEMANTIC_KERNEL.md) | Normative ESML v3.0 Semantic Kernel Specification (5 pillars, 3 boundary contracts, Euclid independence proofs, 6 completeness criteria, explicit scope exclusions) |
| [`spec/DUAL_SURFACE_SPEC.md`](spec/DUAL_SURFACE_SPEC.md) | Normative Dual-Surface Specification (ESML-T `.esml` primary surface $\leftrightarrow$ `.esml.xml` canonical XML interchange surface, auto-detection, idempotence) |
| [`spec/CLOCKS_SEMANTICS.md`](spec/CLOCKS_SEMANTICS.md) | Normative Synchronous Clocks small-step operational semantics & rational integer-grid schedule |
| [`spec/esml-v3-core.json`](spec/esml-v3-core.json) | Machine-readable ESML v3.0 SSOT (`142` elements, `10` task kinds, `30` scalars, `44` enums, `51` built-ins, `45` `[ESML-*]` diagnostics, `25` solver params) + [`spec/ssot-meta.schema.json`](spec/ssot-meta.schema.json) |
| [`spec/COMPLETENESS_MATRIX.md`](spec/COMPLETENESS_MATRIX.md) | Complete 142-element + 10-task-kind completeness matrix (+ [`spec/completeness_matrix.json`](spec/completeness_matrix.json)) |
| [`spec/generated/`](spec/generated/) | Generated ESML-T EBNF grammar ([`esml-t-v3.ebnf`](spec/generated/esml-t-v3.ebnf)) and 142-element [`REFERENCE.md`](spec/generated/REFERENCE.md) |
| [`xsd/`](xsd/) | Closed W3C XSD 1.0 canonical schema for ESML v3.0 ([`xsd/v3/esml-v3-canonical.xsd`](xsd/v3/esml-v3-canonical.xsd)) plus preserved legacy v2.1 XML schemas (`xsd/esml-*.xsd`) |
| [`conformance/`](conformance/) | Open conformance test cases & diagnostic contracts: `60` positive/negative semantic kernel models ([`conformance/semantic/`](conformance/semantic/)) + `225` adversarial negative diagnostic contracts ([`conformance/adversarial/`](conformance/adversarial/)) |
| [`tools/validate_v3_spec.py`](tools/validate_v3_spec.py) | ESML v3.0 SSOT, JSON Schema, XSD, EBNF, completeness matrix, and conformance manifest integrity validator |
| [`SPEC.md`](SPEC.md), `D-skeleton/`…`X-use/`, [`docs/`](docs/), [`tools/`](tools/) | Preserved ESML v2.1 legacy XML-only specification, examples, and 8-gate schema/ledger validators (`v2.1.0-legacy-xml` compatibility) |

---

## Verification & Conformance Testing

### 1. Validate ESML v3.0 Specification, SSOT, XSD & Conformance Manifests

```sh
python3 tools/validate_v3_spec.py
```

### 2. Run ESML v3.0 Open Conformance Suites Against a Conforming Engine

Set `ESML_ENGINE_BIN` to any external conforming ESML v3.0 engine binary (such as `esml-engine`):

```sh
# 60-case Semantic Kernel Conformance Suite (2x 0-ULP + ESML-T<->XML bijection + C3 erasure)
ESML_ENGINE_BIN=/path/to/esml-engine python3 conformance/semantic/run_conformance.py

# 225-case Adversarial Negative Diagnostic Contract Suite (7 surfaces, 2x deterministic [ESML-*])
ESML_ENGINE_BIN=/path/to/esml-engine python3 conformance/adversarial/run_adversarial_contracts.py
```

### 3. Validate Preserved Legacy ESML v2.1 XML Gates

```sh
make check
```

---

## Conventions

- **ESML v3.0 Dual Surface**: Primary authoring surface is **ESML-T** compact text (`.esml`); derived canonical XML interchange surface is `.esml.xml` (namespace `https://ai4energy.cn/ns/esml/v3`).
- **Identifiers**: Match `^[A-Za-z_][A-Za-z0-9_]*$`; double underscore `__` is reserved as an internal structural separator and forbidden in user identifiers (`[ESML-P005]`).
- **Indexing**: 1-based indexing everywhere (`indexBase = 1`); instance paths use `.` notation.
- **Units**: Internal computation strictly in canonical SI (`esml.std@3`); non-zero dimensioned literals require explicit units (`[ESML-U005]`); affine point units (`degC`, `barg`, `kPag`) obey affine torsor typing (`[ESML-U002]`).

## License

MIT — see [`LICENSE.md`](LICENSE.md).
