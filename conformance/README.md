# ESML v3.0 Open Conformance Test Suites

This directory contains the engine-independent open conformance test cases and diagnostic contract specifications for **ESML (Energy System Modeling Language) Open Standard v3.0**.

`esml-language` is a pure specification, schema, and conformance test-case repository — it ships **zero solver or interpreter code**. Any conforming ESML engine (such as `esml-engine`) can validate compliance by pointing the `ESML_ENGINE_BIN` environment variable at its CLI binary.

---

## 1. Semantic Kernel Conformance Suite (`semantic/`, 60 Cases)

Covers all **5 Orthogonal Modeling Pillars (`P1`–`P5`)** and **3 Non-Axiomatic Boundary Contracts (`C1`–`C3`)**:

- [`semantic/manifest.json`](semantic/manifest.json): Machine-readable contract manifest for all `60` positive and negative `.esml` conformance models (expected observables & tolerances, expected objectives, structured detail assertions, expected `[ESML-*]` diagnostic codes, dual-surface bijection & formatter idempotence flags, and Contract `C3` canvas erasure checks).
- [`semantic/run_conformance.py`](semantic/run_conformance.py): Engine-agnostic runner consuming `manifest.json` via `ESML_ENGINE_BIN`.

```sh
ESML_ENGINE_BIN=/path/to/esml-engine python3 conformance/semantic/run_conformance.py
```

---

## 2. Adversarial Negative Diagnostic Contracts (`adversarial/`, 225 Cases)

Covers `225` distinct negative test cases across `7` attack surfaces (`1_FunctionDiagnostics`, `2_ClocksEvents`, `3_AffineUnits`, `4_StructuralOpt`, `5_SecurityIntegrity`, `6_ExtremeNumerics`, `7_ParserSchemaMat`):

- [`adversarial/adversarial_225_contracts.json`](adversarial/adversarial_225_contracts.json): Structured negative diagnostic contract specifications (`[ESML-*]`, zero panics, zero crashes, zero silent wrong answers, `2x` deterministic rejection).
- [`adversarial/run_adversarial_contracts.py`](adversarial/run_adversarial_contracts.py): Engine-agnostic contract runner consuming `adversarial_225_contracts.json` via `ESML_ENGINE_BIN`.

```sh
ESML_ENGINE_BIN=/path/to/esml-engine python3 conformance/adversarial/run_adversarial_contracts.py
```

---

## 3. Conforming Engine CLI Contract

Conforming ESML v3.0 engines tested with the runners above expose:

- `<bin> check <file> --json` — static validation returning JSON `{ "ok": bool, "code": "ESML-...", "message": "..." }`
- `<bin> run <file> [--task <name>] --json` — task execution returning JSON `{ "ok": bool, "observables": {...}, "objective": float|null, "details": {...} }`
- `<bin> fmt [--check] <file> [--to-xml | --to-text] [-o <out>]` — idempotent ESML-T formatter and lossless ESML-T $\leftrightarrow$ canonical XML converter
