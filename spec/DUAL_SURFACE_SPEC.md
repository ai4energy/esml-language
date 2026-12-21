# ESML v3.0 Dual-Surface Specification (ESML-T & Canonical XML)

- **Document ID**: `ESML-SPEC-DUAL-SURFACE-V3`
- **Status**: Normative Open Standard Specification (ESML v3.0.0)
- **Date (UTC)**: `2026-12-21`
- **Grammar & Schema Anchors**:
  - Compact Text Surface (**ESML-T**): [`generated/esml-t-v3.ebnf`](generated/esml-t-v3.ebnf)
  - Canonical XML Interchange Surface: [`../xsd/v3/esml-v3-canonical.xsd`](../xsd/v3/esml-v3-canonical.xsd)
  - Single Source of Truth (SSOT): [`esml-v3-core.json`](esml-v3-core.json)

---

## 1. Primary Surface & Interchange Surface Convention (Normative)

ESML v3.0 defines **two semantically identical, losslessly bijective surface syntaxes** over the same `L0Document` abstract syntax tree and `L4FlatIr` flat intermediate representation:

1. **Primary Authoring Surface = ESML-T Compact Text (`.esml`)**
   - Human authoring, open model libraries, textbooks, documentation examples, code review (`git diff`), and automated model generation MUST use **ESML-T compact text** as the Single Source of Truth with file extension **`.esml`**.
   - `ESML-T` is the normative name of the compact text surface; implementations MUST NOT introduce an alternate `.esmlt` file extension.
2. **Canonical Interchange & Archival Surface = Canonical XML (`.esml.xml`)**
   - `.esml.xml` is the closed W3C XSD 1.0 interchange representation (namespace `https://ai4energy.cn/ns/esml/v3`, zero `xs:anyAttribute`) for XML schema validation, long-term archival, cross-tool exchange, and compliance auditing.
   - `.esml.xml` artifacts MUST be deterministically derived from primary `.esml` sources by a conforming ESML formatter (`esml fmt --to-xml`). Repositories MUST NOT hand-maintain parallel `.esml` and `.esml.xml` copies of the same model.

---

## 2. First-Character Auto-Detection & Legacy Compatibility

1. **Deterministic Surface Auto-Detection**:
   - A conforming ESML v3.0 parser determines the surface format solely by inspecting the first character after skipping an optional UTF-8 BOM (`U+FEFF`) and leading Unicode whitespace:
     - If the first non-whitespace character is `<`, invoke the **Canonical XML** parser;
     - Otherwise, invoke the **ESML-T** compact text parser.
2. **Legacy ESML v2.1 XML Documents**:
   - Historical ESML v2.1 XML-only documents (namespace `https://www.ai4energy.cn/esml/v1`, preserved at tag `v2.1.0-legacy-xml`) remain valid against the legacy v2.1 XML schemas (`xsd/esml-*.xsd`).
   - All newly authored ESML v3.0 `.esml` files MUST use ESML-T compact text (never XML `<` at document start); XML interchange files MUST use the `.esml.xml` extension and target namespace `https://ai4energy.cn/ns/esml/v3`.

---

## 3. Normative Bijection, Formatting & Erasure Invariants

Every conforming ESML v3.0 engine (such as `esml-engine`) MUST satisfy four verifiable dual-surface invariants:

1. **Extension–Content Consistency**:
   - ESML v3.0 `.esml` primary files parse as valid ESML-T (first non-whitespace character != `<`);
   - `.esml.xml` interchange files validate cleanly against [`../xsd/v3/esml-v3-canonical.xsd`](../xsd/v3/esml-v3-canonical.xsd).
2. **Formatter Idempotence**:
   - Formatting any valid ESML-T source is strictly idempotent: `fmt(fmt(x)) == fmt(x)` (`esml fmt --check`).
3. **Lossless Dual-Surface Bijection (`0-ULP`)**:
   - Converting `ESML-T (.esml) -> Canonical XML (.esml.xml) -> ESML-T (.esml)` preserves comments (`// ...` <-> `<!-- ... -->`), metadata (`meta { ... }` <-> `<metadata>`), documentation (`doc "..."` <-> `<description>`), and AST structure, and compiles to bit-identical `L4FlatIr` producing `0-ULP` identical solver observables.
4. **Zero Semantic Divergence**:
   - Every lexical convenience in ESML-T (such as ternary `cond ? a : b` desugaring to `ifelse(cond, a, b)` at `L0`, or unit-bearing literals and declaration bound unit inheritance per `esml-t-v3.ebnf` rules `R1`–`R3`) lowers strictly to canonical `L0Document` nodes with zero semantics exclusive to either surface.

---

## 4. Lexical & Unit-Inheritance Summary (`ESML-T`)

Full grammar rules are generated directly from SSOT in [`generated/esml-t-v3.ebnf`](generated/esml-t-v3.ebnf):

- **Unit-Bearing Literals (`R1`)**: Same-line binding `number (SP+ unit_expr | adjacent_time_unit)`; compound units (`kg/m^3`, `CUR/MWh`, `m/s^2`) carry no internal whitespace; polymorphic zero (`0 MW`, `0.0 s`) lowers to `0.0`; unknown units fail loudly with `[ESML-U005]`.
- **Declaration Unit Inheritance (`R2`)**: Bare numeric bounds, defaults, and initial values in typed physical declarations inherit the declared unit (or the type's canonical SI unit if no display unit is specified); explicit mismatched units fail loudly with `[ESML-U001]`.
- **Identifier Rules**: Author identifiers match `^[A-Za-z_][A-Za-z0-9_]*$`; double underscore `__` is reserved as an internal structural separator and statically rejected (`[ESML-P005]`).
- **Indexing**: 1-based indexing everywhere (`indexBase = 1`); hierarchical paths use dot `.` notation.
