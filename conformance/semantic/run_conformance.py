#!/usr/bin/env python3
"""
ESML v3.0 Open Semantic Kernel Conformance Runner.

Executes the 60 semantic conformance cases defined in `manifest.json` against
any external conforming ESML v3.0 engine specified via the `ESML_ENGINE_BIN`
environment variable:
  1. Positive cases (`pos`): `check --json`, `run --json` (including multi-task
     files), analytical value assertions, `2x 0-ULP` bit-exact determinism, and
     ESML-T (.esml) <-> canonical XML (.esml.xml) bijection (`fmt --to-xml` ->
     `check` -> `run` 0-ULP -> `fmt --to-text` idempotence).
  2. Compile-time negative cases (`neg`): `check --json` MUST fail and emit the
     expected exact `[ESML-*]` diagnostic code.
  3. Runtime negative cases (`neg_run`): `check --json` MUST succeed, and
     `run --json` MUST fail loudly (non-zero exit) with the expected `[ESML-*]`
     code.
  4. Contract C3 erasure case: stripping `esml.ext.canvas` (`ext`, `symbol`,
     `canvas`) MUST leave `run` observables bit-identical (`0-ULP`).
"""

from __future__ import annotations

import hashlib
import json
import math
import os
import re
import shutil
import struct
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

SUITE_DIR = Path(__file__).resolve().parent
MANIFEST_PATH = SUITE_DIR / "manifest.json"


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def resolve_engine_bin() -> Optional[Path]:
    raw = os.environ.get("ESML_ENGINE_BIN", "").strip()
    if not raw:
        return None
    resolved = shutil.which(raw)
    return Path(resolved) if resolved else Path(raw)


def run_cmd(engine_bin: Path, args: List[str], timeout: int = 60) -> Tuple[int, str, str]:
    p = subprocess.run(
        [str(engine_bin)] + args,
        capture_output=True,
        text=True,
        timeout=timeout,
    )
    return p.returncode, p.stdout, p.stderr


def parse_json_out(stdout: str, stderr: str) -> Optional[dict]:
    for text in (stdout, stderr):
        text = text.strip()
        if not text:
            continue
        try:
            return json.loads(text)
        except json.JSONDecodeError:
            idx = text.find("{")
            if idx != -1:
                try:
                    return json.loads(text[idx:])
                except json.JSONDecodeError:
                    pass
    return None


def float_ulp_equal(a: float, b: float) -> bool:
    if math.isnan(a) or math.isnan(b):
        return False
    if a == 0.0 and b == 0.0:
        return True
    return struct.pack("<d", float(a)) == struct.pack("<d", float(b))


def compare_value_0ulp(key: str, v1: Any, v2: Any) -> Tuple[bool, str]:
    if isinstance(v1, dict) and isinstance(v2, dict):
        if set(v1.keys()) != set(v2.keys()):
            return False, f"nested keys differ on '{key}': {sorted(v1.keys())} vs {sorted(v2.keys())}"
        for sk in sorted(v1.keys()):
            ok, msg = compare_value_0ulp(f"{key}.{sk}", v1[sk], v2[sk])
            if not ok:
                return False, msg
        return True, "0-ULP identical"
    if isinstance(v1, list) and isinstance(v2, list):
        if len(v1) != len(v2):
            return False, f"list length differs on '{key}': {len(v1)} vs {len(v2)}"
        for i, (e1, e2) in enumerate(zip(v1, v2)):
            ok, msg = compare_value_0ulp(f"{key}[{i}]", e1, e2)
            if not ok:
                return False, msg
        return True, "0-ULP identical"
    if (
        isinstance(v1, (int, float))
        and isinstance(v2, (int, float))
        and not isinstance(v1, bool)
        and not isinstance(v2, bool)
    ):
        if not float_ulp_equal(float(v1), float(v2)):
            return False, f"0-ULP mismatch on '{key}': {v1!r} vs {v2!r}"
        return True, "0-ULP identical"
    if v1 != v2:
        return False, f"value mismatch on '{key}': {v1!r} vs {v2!r}"
    return True, "0-ULP identical"


def compare_observables_0ulp(obs1: Dict[str, Any], obs2: Dict[str, Any]) -> Tuple[bool, str]:
    if set(obs1.keys()) != set(obs2.keys()):
        return False, f"observable keys differ: {sorted(obs1.keys())} vs {sorted(obs2.keys())}"
    for k in sorted(obs1.keys()):
        ok, msg = compare_value_0ulp(k, obs1[k], obs2[k])
        if not ok:
            return False, msg
    return True, "0-ULP identical"


def strip_canvas_blocks(esml_text: str) -> str:
    """Strip ext 'esml.ext.canvas', symbol {...}, and canvas {...} blocks for Contract C3 erasure test."""
    out = re.sub(r'^\s*ext\s+"esml\.ext\.canvas".*\n', "", esml_text, flags=re.MULTILINE)
    for kw in ("symbol", "canvas"):
        while True:
            m = re.search(rf"\b{kw}\s*\([^)]*\)\s*\{{", out)
            if not m:
                break
            start = m.start()
            depth = 0
            i = m.end() - 1
            while i < len(out):
                if out[i] == "{":
                    depth += 1
                elif out[i] == "}":
                    depth -= 1
                    if depth == 0:
                        i += 1
                        break
                i += 1
            out = out[:start] + out[i:]
    return out


def lookup_dotted_path(obj: Any, path: str) -> Tuple[bool, Any]:
    tokens = re.split(r"(?<!\\)\.", path)
    cur = obj
    for tok in tokens:
        key = tok.replace("\\.", ".")
        if isinstance(cur, dict) and key in cur:
            cur = cur[key]
        elif isinstance(cur, list) and key.isdigit() and int(key) < len(cur):
            cur = cur[int(key)]
        else:
            return False, None
    return True, cur


def verify_positive(engine_bin: Path, case: Dict[str, Any]) -> Tuple[str, str]:
    fpath = SUITE_DIR / case["file"]
    raw_text = fpath.read_text(encoding="utf-8")
    if raw_text.lstrip().startswith("<"):
        return "FAIL", "File starts with '<' (violates ESML-T primary surface convention)"

    if case.get("check_fmt"):
        rc_f, _, err_f = run_cmd(engine_bin, ["fmt", "--check", str(fpath)])
        if rc_f != 0:
            return "FAIL", f"fmt --check failed (rc={rc_f}): {err_f.strip()[:140]}"

    rc, out, err = run_cmd(engine_bin, ["check", str(fpath), "--json"])
    jchk = parse_json_out(out, err)
    if rc != 0 or not jchk or not jchk.get("ok"):
        return "FAIL", f"check failed (rc={rc}): {(jchk or {}).get('code')} {(jchk or {}).get('message') or err.strip()[:160]}"

    task_list: List[Optional[str]] = case.get("tasks") or [None]
    first_obs_map: Dict[Optional[str], Dict[str, Any]] = {}
    first_obj_map: Dict[Optional[str], Optional[float]] = {}

    for tname in task_list:
        run_args = ["run", str(fpath), "--json"] if tname is None else ["run", str(fpath), "--task", tname, "--json"]
        rc1, out1, err1 = run_cmd(engine_bin, run_args)
        j1 = parse_json_out(out1, err1)
        if rc1 != 0 or not j1 or not j1.get("ok"):
            return "FAIL", f"run({tname or 'default'}) #1 failed (rc={rc1}): {(j1 or {}).get('error') or (j1 or {}).get('message') or err1.strip()[:160]}"

        rc2, out2, err2 = run_cmd(engine_bin, run_args)
        j2 = parse_json_out(out2, err2)
        if rc2 != 0 or not j2 or not j2.get("ok"):
            return "FAIL", f"run({tname or 'default'}) #2 failed (rc={rc2})"

        obs1 = j1.get("observables") or {}
        obs2 = j2.get("observables") or {}
        ok_ulp, msg_ulp = compare_observables_0ulp(obs1, obs2)
        if not ok_ulp:
            return "FAIL", f"2x determinism failed on {tname or 'default'}: {msg_ulp}"

        obj1, obj2 = j1.get("objective"), j2.get("objective")
        if obj1 is not None or obj2 is not None:
            if obj1 is None or obj2 is None or not float_ulp_equal(float(obj1), float(obj2)):
                return "FAIL", f"2x objective 0-ULP mismatch: {obj1!r} vs {obj2!r}"

        first_obs_map[tname] = obs1
        first_obj_map[tname] = obj1

        if tname is None:
            for k, pair in (case.get("expect_obs") or {}).items():
                exp_v, tol = float(pair[0]), float(pair[1])
                if k not in obs1:
                    return "FAIL", f"missing expected observable '{k}' (got {sorted(obs1.keys())})"
                if abs(float(obs1[k]) - exp_v) > tol:
                    return "FAIL", f"observable '{k}'={obs1[k]} != expected {exp_v} (tol={tol})"
            for k1, k2 in case.get("expect_equal_obs") or []:
                if k1 not in obs1 or k2 not in obs1:
                    return "FAIL", f"missing alpha-equiv pair ({k1}, {k2}) in {sorted(obs1.keys())}"
                if not float_ulp_equal(float(obs1[k1]), float(obs1[k2])):
                    return "FAIL", f"alpha-equiv 0-ULP mismatch: {k1}={obs1[k1]!r} vs {k2}={obs1[k2]!r}"
            if case.get("expect_obj") is not None:
                exp_o, tol_o = float(case["expect_obj"][0]), float(case["expect_obj"][1])
                if obj1 is None or abs(float(obj1) - exp_o) > tol_o:
                    return "FAIL", f"objective={obj1} != expected {exp_o} (tol={tol_o})"
            details1 = j1.get("details") or {}
            details2 = j2.get("details") or {}
            if case.get("expect_details_num") or case.get("expect_details_eq"):
                ok_d, msg_d = compare_value_0ulp("details", details1, details2)
                if not ok_d:
                    return "FAIL", f"2x details 0-ULP mismatch: {msg_d}"
            for dpath, pair in (case.get("expect_details_num") or {}).items():
                exp_v, tol = float(pair[0]), float(pair[1])
                found, got_v = lookup_dotted_path(details1, dpath)
                if not found:
                    return "FAIL", f"missing expected detail '{dpath}'"
                if abs(float(got_v) - exp_v) > tol:
                    return "FAIL", f"detail '{dpath}'={got_v} != expected {exp_v} (tol={tol})"
            for dpath, exp_v in (case.get("expect_details_eq") or {}).items():
                found, got_v = lookup_dotted_path(details1, dpath)
                if not found or got_v != exp_v:
                    return "FAIL", f"detail '{dpath}'={got_v!r} != expected {exp_v!r}"

    if case.get("check_bijection"):
        with tempfile.TemporaryDirectory(prefix="esml_bij_") as td:
            td_path = Path(td)
            if fpath.parent != SUITE_DIR:
                for item in fpath.parent.iterdir():
                    if item == fpath:
                        continue
                    dst = td_path / item.name
                    if item.is_dir():
                        shutil.copytree(item, dst)
                    else:
                        shutil.copy2(item, dst)
            xml_path = td_path / (fpath.stem + ".esml.xml")
            txt_rt_path = td_path / (fpath.stem + ".rt.esml")
            txt_rt2_path = td_path / (fpath.stem + ".rt2.esml")

            rc_x, _, err_x = run_cmd(engine_bin, ["fmt", str(fpath), "--to-xml", "-o", str(xml_path)])
            if rc_x != 0 or not xml_path.exists():
                return "FAIL", f"fmt --to-xml failed (rc={rc_x}): {err_x.strip()[:140]}"

            rc_xc, out_xc, err_xc = run_cmd(engine_bin, ["check", str(xml_path), "--json"])
            jxc = parse_json_out(out_xc, err_xc)
            if rc_xc != 0 or not jxc or not jxc.get("ok"):
                return "FAIL", f"XML round-trip check failed: {(jxc or {}).get('message') or err_xc.strip()[:140]}"

            for tname in task_list:
                xrun_args = ["run", str(xml_path), "--json"] if tname is None else ["run", str(xml_path), "--task", tname, "--json"]
                rc_xr, out_xr, err_xr = run_cmd(engine_bin, xrun_args)
                jxr = parse_json_out(out_xr, err_xr)
                if rc_xr != 0 or not jxr or not jxr.get("ok"):
                    return "FAIL", f"XML round-trip run({tname or 'default'}) failed: {(jxr or {}).get('error') or (jxr or {}).get('message') or err_xr.strip()[:140]}"
                ok_xulp, msg_xulp = compare_observables_0ulp(first_obs_map[tname], jxr.get("observables") or {})
                if not ok_xulp:
                    return "FAIL", f"ESML-T <-> XML 0-ULP mismatch on {tname or 'default'}: {msg_xulp}"
                xobj = jxr.get("objective")
                if first_obj_map[tname] is not None or xobj is not None:
                    if first_obj_map[tname] is None or xobj is None or not float_ulp_equal(float(first_obj_map[tname]), float(xobj)):
                        return "FAIL", f"ESML-T <-> XML objective 0-ULP mismatch: {first_obj_map[tname]!r} vs {xobj!r}"

            rc_t1, _, err_t1 = run_cmd(engine_bin, ["fmt", str(xml_path), "--to-text", "-o", str(txt_rt_path)])
            if rc_t1 != 0:
                return "FAIL", f"fmt XML->text failed: {err_t1.strip()[:140]}"
            rc_t2, _, err_t2 = run_cmd(engine_bin, ["fmt", str(txt_rt_path), "--to-text", "-o", str(txt_rt2_path)])
            if rc_t2 != 0:
                return "FAIL", f"fmt text->text idempotence failed: {err_t2.strip()[:140]}"
            if txt_rt_path.read_text(encoding="utf-8") != txt_rt2_path.read_text(encoding="utf-8"):
                return "FAIL", "fmt(fmt(x)) != fmt(x) non-idempotent after XML round-trip"

    if case.get("check_canvas_erasure"):
        stripped = strip_canvas_blocks(raw_text)
        with tempfile.TemporaryDirectory(prefix="esml_c3_") as td:
            sp = Path(td) / "erased.esml"
            sp.write_text(stripped, encoding="utf-8")
            rc_e, out_e, err_e = run_cmd(engine_bin, ["run", str(sp), "--json"])
            je = parse_json_out(out_e, err_e)
            if rc_e != 0 or not je or not je.get("ok"):
                return "FAIL", f"Contract C3 erased run failed: {(je or {}).get('message') or err_e.strip()[:140]}"
            ok_c3, msg_c3 = compare_observables_0ulp(first_obs_map[None], je.get("observables") or {})
            if not ok_c3:
                return "FAIL", f"Contract C3 erasure 0-ULP mismatch: {msg_c3}"

    extra = []
    if len(task_list) > 1:
        extra.append(f"{len(task_list)} tasks")
    if case.get("check_bijection"):
        extra.append("2x 0-ULP + T<->XML")
    if case.get("check_canvas_erasure"):
        extra.append("C3-erasure 0-ULP")
    return "PASS", ", ".join(extra)


def verify_negative(engine_bin: Path, case: Dict[str, Any]) -> Tuple[str, str]:
    fpath = SUITE_DIR / case["file"]
    expected = case.get("expected_code")
    rc, out, err = run_cmd(engine_bin, ["check", str(fpath), "--json"])
    j = parse_json_out(out, err)
    combined = f"{out}\n{err}"
    got_code = (j or {}).get("code")
    if rc == 0 and j and j.get("ok"):
        return "FAIL", f"expected failure [{expected}], but check succeeded"
    if expected and (got_code == expected or expected in combined):
        return "PASS", f"diagnostic [{expected}] verified"
    return "FAIL", f"expected [{expected}], got code={got_code!r} msg={(j or {}).get('message', combined.strip()[:140])}"


def verify_negative_runtime(engine_bin: Path, case: Dict[str, Any]) -> Tuple[str, str]:
    fpath = SUITE_DIR / case["file"]
    expected = case.get("expected_code")
    rc_c, out_c, err_c = run_cmd(engine_bin, ["check", str(fpath), "--json"])
    jc = parse_json_out(out_c, err_c)
    if rc_c != 0 or not jc or not jc.get("ok"):
        return "FAIL", f"expected check OK before runtime failure, got rc={rc_c} {(jc or {}).get('code')} {(jc or {}).get('message', err_c.strip()[:120])}"
    rc_r, out_r, err_r = run_cmd(engine_bin, ["run", str(fpath), "--json"])
    jr = parse_json_out(out_r, err_r)
    combined = f"{out_r}\n{err_r}"
    if rc_r == 0 and jr and jr.get("ok"):
        return "FAIL", f"expected runtime failure [{expected}], but run succeeded"
    if expected and expected in combined:
        return "PASS", f"runtime failure [{expected}] (rc={rc_r}) verified"
    return "FAIL", f"expected runtime [{expected}], got rc={rc_r} msg={combined.strip()[:140]}"


def main() -> int:
    engine_bin = resolve_engine_bin()
    if engine_bin is None or not engine_bin.exists():
        print(
            "ERROR: Set ESML_ENGINE_BIN to an external conforming ESML v3.0 engine binary.\n"
            "Example: ESML_ENGINE_BIN=/path/to/esml-engine python3 conformance/semantic/run_conformance.py",
            file=sys.stderr,
        )
        return 2

    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    cases: List[Dict[str, Any]] = manifest["cases"]
    bin_sha = sha256_file(engine_bin)

    results = []
    counts = {"PASS": 0, "FAIL": 0}

    print(f"ESML v3.0 Semantic Kernel Conformance Suite ({len(cases)} cases)")
    print(f"Engine binary: {engine_bin}")
    print(f"Engine SHA256: {bin_sha}")
    print("-" * 116)
    print(f"{'ID':44s} | {'Pillar':11s} | {'Type':7s} | {'Result':8s} | Detail")
    print("-" * 116)

    for case in cases:
        kind = case["kind"]
        if kind == "pos":
            status, detail = verify_positive(engine_bin, case)
        elif kind == "neg":
            status, detail = verify_negative(engine_bin, case)
        elif kind == "neg_run":
            status, detail = verify_negative_runtime(engine_bin, case)
        else:
            status, detail = "FAIL", f"unknown case kind: {kind}"
        counts[status] = counts.get(status, 0) + 1
        results.append({
            "id": case["id"],
            "file": case["file"],
            "pillar": case["pillar"],
            "kind": kind,
            "status": status,
            "detail": detail,
        })
        print(f"{case['id']:44s} | {case['pillar']:11s} | {kind:7s} | {status:8s} | {detail}")

    print("-" * 116)
    print(f"Summary: {counts['PASS']}/{len(cases)} PASS | {counts['FAIL']} FAIL")

    if "--json-out" in sys.argv:
        idx = sys.argv.index("--json-out")
        out_file = Path(sys.argv[idx + 1])
        out_file.write_text(
            json.dumps(
                {
                    "standard": manifest["standard"],
                    "engine_bin": str(engine_bin),
                    "engine_sha256": bin_sha,
                    "total_cases": len(cases),
                    "counts": counts,
                    "results": results,
                },
                indent=2,
            )
            + "\n",
            encoding="utf-8",
        )

    return 1 if counts["FAIL"] > 0 else 0


if __name__ == "__main__":
    sys.exit(main())
