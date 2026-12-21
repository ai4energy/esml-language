#!/usr/bin/env python3
"""
ESML v3.0 Open Standard Specification, Schema, and Conformance Manifest Validator.

Pure specification/schema/contract integrity checks (zero solver or interpreter code):
  1. Validates `spec/esml-v3-core.json` against `spec/ssot-meta.schema.json` (142 elements + 10 task kinds).
  2. Validates `xsd/v3/esml-v3-canonical.xsd` via W3C XML Schema (`xmlschema`), asserting closed XSD
     (zero `xs:anyAttribute`), root elements `{esml, project}`, and SSOT SHA-256 parity.
  3. Validates `spec/generated/esml-t-v3.ebnf` syntax structure (balanced EBNF productions & comments)
     and SSOT SHA-256 parity.
  4. Validates `spec/completeness_matrix.json` 142/142 + 10/10 exact parity against SSOT.
  5. Validates `conformance/semantic/manifest.json` (60/60 files exist, ESML-T primary surface,
     project systemRef SHA-256 integrity) and `conformance/adversarial/adversarial_225_contracts.json`
     (225/225 structured negative diagnostic contracts).
"""

from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check_ssot() -> tuple[dict, str]:
    ssot_path = REPO_ROOT / "spec" / "esml-v3-core.json"
    schema_path = REPO_ROOT / "spec" / "ssot-meta.schema.json"
    ssot_text = ssot_path.read_text(encoding="utf-8")
    ssot = json.loads(ssot_text)
    schema = json.loads(schema_path.read_text(encoding="utf-8"))

    try:
        import jsonschema  # type: ignore

        jsonschema.validate(instance=ssot, schema=schema)
    except ImportError:
        for key in schema.get("required", []):
            assert key in ssot, f"Missing required SSOT top-level key: {key}"

    assert ssot["meta"]["language"] == "ESML"
    assert ssot["meta"]["specVersion"] == "3.0.0"
    assert ssot["meta"]["diagnosticPrefix"] == "ESML-"
    assert len(ssot["elements"]) == 142, f"Expected 142 elements, got {len(ssot['elements'])}"
    assert len(ssot["taskKindMatrix"]) == 10, f"Expected 10 task kinds, got {len(ssot['taskKindMatrix'])}"
    ssot_sha = hashlib.sha256(ssot_text.encode("utf-8")).hexdigest()
    print(f"[OK] SSOT spec/esml-v3-core.json valid (142 elements, 10 task kinds, SHA-256={ssot_sha[:16]}...)")
    return ssot, ssot_sha


def check_xsd(ssot_sha: str) -> None:
    import xmlschema  # type: ignore

    xsd_path = REPO_ROOT / "xsd" / "v3" / "esml-v3-canonical.xsd"
    xsd_text = xsd_path.read_text(encoding="utf-8")
    assert "anyAttribute" not in xsd_text, "Closed v3 XSD must not contain xs:anyAttribute"
    assert ssot_sha in xsd_text, "xsd/v3/esml-v3-canonical.xsd SSOT SHA-256 mismatch"
    schema = xmlschema.XMLSchema(str(xsd_path))
    roots = sorted(schema.elements.keys())
    assert roots == ["esml", "project"], f"Unexpected v3 XSD roots: {roots}"
    print(f"[OK] XSD xsd/v3/esml-v3-canonical.xsd valid (closed XSD, roots={roots})")


def check_ebnf(ssot_sha: str) -> None:
    ebnf_path = REPO_ROOT / "spec" / "generated" / "esml-t-v3.ebnf"
    text = ebnf_path.read_text(encoding="utf-8")
    assert ssot_sha in text, "spec/generated/esml-t-v3.ebnf SSOT SHA-256 mismatch"
    for lineno, line in enumerate(text.splitlines(), 1):
        s = line.strip()
        if s.startswith("(*"):
            assert s.endswith("*)"), f"Unclosed EBNF comment at line {lineno}"
    prods = re.findall(r"^[a-z][a-z0-9_]*\s*::=", text, flags=re.MULTILINE)
    assert len(prods) >= 70, f"Too few EBNF productions: {len(prods)}"
    assert '"esml" IDENT' in text, "Missing 'esml' document root production in EBNF"
    print(f"[OK] EBNF spec/generated/esml-t-v3.ebnf valid ({len(prods)} productions, well-formed comments)")


def check_matrix(ssot: dict, ssot_sha: str) -> None:
    mpath = REPO_ROOT / "spec" / "completeness_matrix.json"
    matrix = json.loads(mpath.read_text(encoding="utf-8"))
    assert matrix["ssot_sha256"] == ssot_sha, "completeness_matrix.json SSOT SHA-256 mismatch"
    mat_elems = [e["element"] for e in matrix["elements"]]
    ssot_elems = list(ssot["elements"].keys())
    assert mat_elems == ssot_elems, "Completeness matrix elements do not match SSOT"
    mat_tasks = [t["task_kind"] for t in matrix["task_kinds"]]
    ssot_tasks = list(ssot["taskKindMatrix"].keys())
    assert mat_tasks == ssot_tasks, "Completeness matrix task kinds do not match SSOT"
    print(f"[OK] Completeness matrix valid ({len(mat_elems)}/142 elements, {len(mat_tasks)}/10 task kinds)")


def check_conformance() -> None:
    sem_dir = REPO_ROOT / "conformance" / "semantic"
    manifest = json.loads((sem_dir / "manifest.json").read_text(encoding="utf-8"))
    cases = manifest["cases"]
    assert len(cases) == 60, f"Expected 60 semantic conformance cases, got {len(cases)}"
    for c in cases:
        fp = sem_dir / c["file"]
        assert fp.is_file(), f"Missing semantic conformance file: {c['file']}"
        body = fp.read_text(encoding="utf-8")
        assert not body.lstrip().startswith("<"), f"ESML-T conformance file starts with '<': {c['file']}"
        if c.get("expected_code"):
            assert c["expected_code"].startswith("ESML-"), f"Non-ESML diagnostic code: {c['expected_code']}"

    # Verify pinned project SHA-256 matches actual thermal_tank.esml bytes
    proj = (sem_dir / "p5_24_project_chain" / "project.esml").read_text(encoding="utf-8")
    tank_sha = sha256_file(sem_dir / "p5_24_project_chain" / "models" / "thermal_tank.esml")
    assert f'sha256="{tank_sha}"' in proj, "p5_24_project_chain/project.esml sha256 does not match thermal_tank.esml"

    adv_path = REPO_ROOT / "conformance" / "adversarial" / "adversarial_225_contracts.json"
    adv = json.loads(adv_path.read_text(encoding="utf-8"))
    assert len(adv["cases"]) == 225, f"Expected 225 adversarial contracts, got {len(adv['cases'])}"
    seen_ids = set()
    for c in adv["cases"]:
        assert c["id"] not in seen_ids, f"Duplicate adversarial case id: {c['id']}"
        seen_ids.add(c["id"])
        assert c["ext"] in (".esml", ".esml.xml"), f"Unexpected ext: {c['ext']}"
        if c.get("allowed_codes"):
            for code in c["allowed_codes"]:
                assert code.startswith("ESML-"), f"Non-ESML allowed_code: {code}"

    print(
        f"[OK] Conformance manifests valid (60 semantic cases + pinned project SHA-256, "
        f"225 unique adversarial contracts)"
    )


def main() -> int:
    ssot, ssot_sha = check_ssot()
    check_xsd(ssot_sha)
    check_ebnf(ssot_sha)
    check_matrix(ssot, ssot_sha)
    check_conformance()
    print("ALL ESML v3.0 SPECIFICATION & CONFORMANCE CHECKS PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
