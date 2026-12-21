#!/usr/bin/env python3
"""
ESML v3.0 Adversarial Negative Diagnostic Contract Runner (225 Cases).

Executes the 225 negative diagnostic contracts defined in
`adversarial_225_contracts.json` against any external conforming ESML v3.0
engine binary specified via `ESML_ENGINE_BIN`, asserting for every case:
  - 0 panics (no panic strings, backtraces, or fatal signals)
  - 0 crashes (clean user-space exit codes only, no hangs)
  - 0 silent wrong answers (every negative case emits a structured `[ESML-*]`
    diagnostic code)
  - 100% deterministic `[ESML-*]` diagnostic code across 2x repeated runs
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from collections import Counter
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

SUITE_DIR = Path(__file__).resolve().parent
CONTRACTS_PATH = SUITE_DIR / "adversarial_225_contracts.json"

CODE_RE = re.compile(r"\b(ESML-[A-Z]\d{3})\b")
PANIC_RE = re.compile(
    r"(panicked at|RUST_BACKTRACE|thread '[^']+' panicked|SIGSEGV|SIGABRT|segmentation fault)",
    re.I,
)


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


def run_once(engine_bin: Path, fpath: Path, extra_args: List[str]) -> Tuple[str, int, Optional[str], bool, bool, str]:
    def invoke(subcmd: str) -> Tuple[int, str, str, bool]:
        try:
            p = subprocess.run(
                [str(engine_bin), subcmd, str(fpath), "--json"] + extra_args,
                capture_output=True,
                text=True,
                timeout=30,
            )
            return p.returncode, p.stdout, p.stderr, False
        except subprocess.TimeoutExpired:
            return -999, "", "TIMEOUT", True

    rc, out, err, timed_out = invoke("check")
    combined = f"{out}\n{err}"
    panic = bool(PANIC_RE.search(combined))
    crash = timed_out or rc < 0 or rc >= 128
    m = CODE_RE.search(combined)
    code = m.group(1) if m else None
    if rc != 0 or code is not None or panic or crash:
        return "check", rc, code, panic, crash, combined[:240]

    rc2, out2, err2, timed_out2 = invoke("run")
    combined2 = f"{out2}\n{err2}"
    panic2 = bool(PANIC_RE.search(combined2))
    crash2 = timed_out2 or rc2 < 0 or rc2 >= 128
    m2 = CODE_RE.search(combined2)
    code2 = m2.group(1) if m2 else None
    return "run", rc2, code2, panic2, crash2, combined2[:240]


def main() -> int:
    engine_bin = resolve_engine_bin()
    if engine_bin is None or not engine_bin.exists():
        print(
            "ERROR: Set ESML_ENGINE_BIN to an external conforming ESML v3.0 engine binary.\n"
            "Example: ESML_ENGINE_BIN=/path/to/esml-engine python3 conformance/adversarial/run_adversarial_contracts.py",
            file=sys.stderr,
        )
        return 2

    payload = json.loads(CONTRACTS_PATH.read_text(encoding="utf-8"))
    cases: List[Dict[str, Any]] = payload["cases"]
    bin_sha = sha256_file(engine_bin)

    t0 = time.monotonic()
    passed = 0
    failed = 0
    panics = 0
    crashes = 0
    silent_wrong = 0
    nondet = 0
    code_hist: Counter[str] = Counter()
    results: List[Dict[str, Any]] = []

    with tempfile.TemporaryDirectory(prefix="esml_adv225_") as td:
        td_root = Path(td)
        for idx, case in enumerate(cases):
            cdir = td_root / f"c_{idx:03d}_{case['id']}"
            cdir.mkdir(parents=True, exist_ok=True)
            for rel, content in (case.get("extra_files") or {}).items():
                ep = cdir / rel
                ep.parent.mkdir(parents=True, exist_ok=True)
                ep.write_text(content, encoding="utf-8")
            fpath = cdir / f"case{case['ext']}"
            fpath.write_text(case["source"], encoding="utf-8")

            extra_args = case.get("extra_args") or []
            s1, rc1, code1, p1, cr1, msg1 = run_once(engine_bin, fpath, extra_args)
            s2, rc2, code2, p2, cr2, _ = run_once(engine_bin, fpath, extra_args)

            is_panic = p1 or p2
            is_crash = cr1 or cr2
            is_det = (s1 == s2) and (rc1 == rc2) and (code1 == code2)
            is_silent = (rc1 == 0) or (code1 is None)
            allowed = case.get("allowed_codes")
            code_ok = (code1 is not None) and (allowed is None or code1 in allowed)
            ok = (not is_panic) and (not is_crash) and is_det and (not is_silent) and code_ok

            if ok:
                passed += 1
            else:
                failed += 1
            if is_panic:
                panics += 1
            if is_crash:
                crashes += 1
            if is_silent:
                silent_wrong += 1
            if not is_det:
                nondet += 1
            if code1:
                code_hist[code1] += 1

            results.append({
                "id": case["id"],
                "category": case["category"],
                "pass": ok,
                "stage": s1,
                "rc": rc1,
                "code": code1,
                "deterministic": is_det,
                "panic": is_panic,
                "crash": is_crash,
                "silent_wrong": is_silent,
                "allowed_codes": allowed,
                "excerpt": "" if ok else msg1,
            })

    elapsed = round(time.monotonic() - t0, 2)
    print(f"ESML v3.0 Adversarial Negative Contracts ({len(cases)} cases) — {elapsed}s")
    print(f"Engine binary: {engine_bin} (SHA256: {bin_sha})")
    print(
        f"Result: {passed}/{len(cases)} PASS | {failed} FAIL | "
        f"panics={panics} crashes={crashes} silent_wrong={silent_wrong} nondet={nondet}"
    )

    if "--json-out" in sys.argv:
        idx = sys.argv.index("--json-out")
        Path(sys.argv[idx + 1]).write_text(
            json.dumps(
                {
                    "standard": payload["standard"],
                    "engine_bin": str(engine_bin),
                    "engine_sha256": bin_sha,
                    "total": len(cases),
                    "passed": passed,
                    "failed": failed,
                    "panics": panics,
                    "crashes": crashes,
                    "silent_wrong": silent_wrong,
                    "nondeterministic": nondet,
                    "elapsed_s": elapsed,
                    "code_histogram": dict(sorted(code_hist.items())),
                    "results": results,
                },
                indent=2,
            )
            + "\n",
            encoding="utf-8",
        )

    return 1 if failed > 0 else 0


if __name__ == "__main__":
    sys.exit(main())
