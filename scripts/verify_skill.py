"""Verify HREA skill structure, cross-links, budgets, bundle freshness, LF parity, and metrics."""

import argparse
import hashlib
import json
from pathlib import Path
import re
import sys

try:
    from package_skill import render_bundle
except ImportError:
    from scripts.package_skill import render_bundle

ROOT = Path(__file__).resolve().parent.parent
EXPECTED_REFS = [
    "references/token-budget.md",
    "references/epistemic-guard.md",
    "references/live-coding.md",
    "references/simulator.md",
    "references/agent-debate.md",
    "references/anti-slop.md",
]
EXPECTED_ADAPTERS = [
    "adapters/CLAUDE.md",
    "adapters/AGENTS.md",
    "adapters/DEEPSEEK.md",
]
PILLAR_MARKERS = {
    "token_opt": ("references/token-budget.md", "Turn-Folding", "Pointer-Passing"),
    "epistemic": ("references/epistemic-guard.md", "Backward Causal Abduction", "Hallucination Kill-Switch"),
    "live_coding": ("references/live-coding.md", "Blind-Oracle Guard", "7-Vector Defect Audit"),
    "simulator": ("references/simulator.md", "Deterministic Micro-Simulator", "Fault-Injection"),
    "agent_debate": ("references/agent-debate.md", "BLINDED", "Runtime Arbitration"),
    "anti_slop": ("references/anti-slop.md", "Anti-AI-Slop Coding", "Anti-AI-Slop Design", "Anti-AI-Slop Writing"),
}
BUDGETS = {
    "skill_max_lines": 40,
    "skill_max_tokens": 750,
    "ref_max_lines": 28,
    "bundle_max_lines": 185,
    "bundle_max_tokens": 3400,
}
REF_PATH_RE = re.compile(r"references/[A-Za-z0-9._-]+\.md")
WORD_RE = re.compile(r"\S+")


def detect_eol(raw: bytes) -> str:
    if b"\r\n" in raw:
        return "CRLF"
    return "CR" if b"\r" in raw else "LF"


def file_metrics(path: Path) -> dict[str, object]:
    raw = path.read_bytes()
    text = raw.decode("utf-8")
    words = len(WORD_RE.findall(text))
    return {
        "lines": len(text.splitlines()),
        "bytes": len(raw),
        "chars": len(text),
        "word_count": words,
        "est_tokens": max(1, int(words * 1.45)),
        "eol": detect_eol(raw),
        "sha256": hashlib.sha256(raw).hexdigest(),
    }


def sum_metrics(entries: list[dict[str, object]]) -> dict[str, int]:
    keys = ("lines", "bytes", "chars", "word_count", "est_tokens")
    return {k: sum(int(e[k]) for e in entries) for k in keys}


def verify_installed(installed_dir: Path, errors: list[str], emit) -> None:
    if not installed_dir.is_dir():
        errors.append(f"Installed skill directory missing: {installed_dir}")
        return
    for rel in ("SKILL.md", "bundle.md", *EXPECTED_REFS, *EXPECTED_ADAPTERS):
        src = ROOT / rel
        dst = installed_dir / rel
        if not dst.is_file():
            errors.append(f"Missing in installed /hrea: {dst}")
        elif src.read_bytes() != dst.read_bytes():
            errors.append(f"Out-of-sync installed file: {dst}")
    emit(f"[installed] verified parity at {installed_dir}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify HREA skill integrity and budgets.")
    parser.add_argument("--installed", default=None, help="Verify parity with installed /hrea directory.")
    parser.add_argument(
        "--bench-metrics",
        action="store_true",
        help="Emit JSON metrics summary (lines, bytes, chars, word_count, est_tokens, eol, sha256) to stdout.",
    )
    args = parser.parse_args()

    emit = (lambda _msg: None) if args.bench_metrics else print
    errors: list[str] = []
    warnings: list[str] = []
    metrics: dict[str, dict[str, object]] = {}

    skill_path = ROOT / "SKILL.md"
    if not skill_path.is_file():
        print("FAIL: SKILL.md missing", file=sys.stderr)
        return 1

    skill_raw = skill_path.read_bytes()
    skill_text = skill_raw.decode("utf-8").replace("\r\n", "\n").replace("\r", "\n")
    skill_m = file_metrics(skill_path)
    metrics["SKILL.md"] = skill_m
    if skill_m["eol"] != "LF":
        warnings.append(f"Non-LF line endings in SKILL.md ({skill_m['eol']})")

    fm_match = re.match(r"^---\n(.*?)\n---\n", skill_text, re.DOTALL)
    if not fm_match:
        errors.append("SKILL.md missing valid YAML frontmatter")
    else:
        fm = fm_match.group(1)
        if not re.search(r"^name:\s*hrea\s*$", fm, re.MULTILINE):
            errors.append("SKILL.md frontmatter missing 'name: hrea'")
        if not re.search(r"^description:\s*\S+", fm, re.MULTILINE):
            errors.append("SKILL.md frontmatter missing non-empty description")

    if int(skill_m["lines"]) > BUDGETS["skill_max_lines"]:
        errors.append(f"SKILL.md exceeds {BUDGETS['skill_max_lines']} lines ({skill_m['lines']})")
    if int(skill_m["est_tokens"]) > BUDGETS["skill_max_tokens"]:
        errors.append(f"SKILL.md exceeds {BUDGETS['skill_max_tokens']} estimated tokens ({skill_m['est_tokens']})")
    emit(f"[SKILL.md] lines={skill_m['lines']}/{BUDGETS['skill_max_lines']} est_tokens={skill_m['est_tokens']}/{BUDGETS['skill_max_tokens']}")

    all_texts: dict[str, str] = {"SKILL.md": skill_text}
    ref_metrics: list[dict[str, object]] = []
    for rel in EXPECTED_REFS:
        if rel not in skill_text:
            errors.append(f"SKILL.md does not reference {rel}")
        p = ROOT / rel
        if not p.is_file():
            errors.append(f"Missing reference pack: {rel}")
            continue
        m = file_metrics(p)
        metrics[rel] = m
        ref_metrics.append(m)
        if m["eol"] != "LF":
            warnings.append(f"Non-LF line endings in {rel} ({m['eol']})")
        all_texts[rel] = p.read_bytes().decode("utf-8").replace("\r\n", "\n").replace("\r", "\n")
        if int(m["lines"]) > BUDGETS["ref_max_lines"]:
            errors.append(f"{rel} exceeds {BUDGETS['ref_max_lines']} lines ({m['lines']})")
        emit(f"[{rel}] lines={m['lines']}/{BUDGETS['ref_max_lines']} est_tokens={m['est_tokens']}")

    adapter_metrics: list[dict[str, object]] = []
    for rel in EXPECTED_ADAPTERS:
        p = ROOT / rel
        if not p.is_file():
            errors.append(f"Missing or empty file: {rel}")
            continue
        txt = p.read_bytes().decode("utf-8").replace("\r\n", "\n").replace("\r", "\n")
        if not txt.strip():
            errors.append(f"Missing or empty file: {rel}")
            continue
        m = file_metrics(p)
        metrics[rel] = m
        adapter_metrics.append(m)
        if m["eol"] != "LF":
            warnings.append(f"Non-LF line endings in {rel} ({m['eol']})")
        for ref_link in sorted(set(REF_PATH_RE.findall(txt))):
            if not (ROOT / ref_link).is_file():
                errors.append(f"Dead reference in {rel}: {ref_link}")
        emit(f"[{rel}] lines={m['lines']}")

    readme_path = ROOT / "README.md"
    if not readme_path.is_file() or not readme_path.read_text(encoding="utf-8").strip():
        errors.append("Missing or empty file: README.md")
    else:
        readme_m = file_metrics(readme_path)
        emit(f"[README.md] lines={readme_m['lines']}")

    bundle_path = ROOT / "bundle.md"
    if not bundle_path.is_file():
        errors.append("Missing bundle.md (run scripts/package_skill.py)")
        bundle_text = ""
    else:
        bundle_raw = bundle_path.read_bytes()
        bundle_m = file_metrics(bundle_path)
        metrics["bundle.md"] = bundle_m
        bundle_text = bundle_raw.decode("utf-8").replace("\r\n", "\n").replace("\r", "\n")
        if bundle_m["eol"] != "LF":
            errors.append(f"Non-LF line endings in bundle.md ({bundle_m['eol']}; re-run scripts/package_skill.py)")
        try:
            expected_bundle = render_bundle(ROOT)
            if bundle_text != expected_bundle:
                errors.append("Stale bundle.md (does not match compiled SKILL.md + references; re-run scripts/package_skill.py)")
        except (ValueError, FileNotFoundError) as exc:
            errors.append(f"Cannot render expected bundle.md: {exc}")
        if int(bundle_m["lines"]) > BUDGETS["bundle_max_lines"]:
            errors.append(f"bundle.md exceeds {BUDGETS['bundle_max_lines']} lines ({bundle_m['lines']})")
        if int(bundle_m["est_tokens"]) > BUDGETS["bundle_max_tokens"]:
            errors.append(f"bundle.md exceeds {BUDGETS['bundle_max_tokens']} estimated tokens ({bundle_m['est_tokens']})")
        emit(f"[bundle.md] lines={bundle_m['lines']}/{BUDGETS['bundle_max_lines']} est_tokens={bundle_m['est_tokens']}/{BUDGETS['bundle_max_tokens']} eol={bundle_m['eol']}")

    for pillar, (ref, *markers) in PILLAR_MARKERS.items():
        body = all_texts.get(ref, "")
        for marker in markers:
            if marker not in body:
                errors.append(f"Pillar '{pillar}' missing marker '{marker}' in {ref}")
            if bundle_text and marker not in bundle_text:
                errors.append(f"bundle.md missing marker '{marker}' from {ref}")

    if args.installed:
        verify_installed(Path(args.installed).expanduser().resolve(), errors, emit)

    for w in warnings:
        print(f"WARN: {w}", file=sys.stderr)
    for err in errors:
        print(f"ERROR: {err}", file=sys.stderr)

    if args.bench_metrics:
        payload = {
            "ok": not errors,
            "files": metrics,
            "totals": {
                "refs": sum_metrics(ref_metrics),
                "adapters": sum_metrics(adapter_metrics),
            },
            "budgets": BUDGETS,
            "warnings": warnings,
            "errors": errors,
        }
        print(json.dumps(payload, indent=2))
        return 1 if errors else 0

    if errors:
        return 1

    print("ALL CHECKS PASSED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
