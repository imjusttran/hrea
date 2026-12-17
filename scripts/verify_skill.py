"""Verify HREA skill structure, cross-links, line/token budgets, bundle, and installed copy."""

import argparse
from pathlib import Path
import re
import sys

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


def est_tokens(text: str) -> int:
    return max(1, int(len(re.findall(r"\S+", text)) * 1.45))


def verify_installed(installed_dir: Path, errors: list[str]) -> None:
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
    print(f"[installed] verified parity at {installed_dir}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify HREA skill integrity and budgets.")
    parser.add_argument("--installed", default=None, help="Verify parity with installed /hrea directory.")
    args = parser.parse_args()

    errors: list[str] = []
    skill_path = ROOT / "SKILL.md"
    if not skill_path.is_file():
        print("FAIL: SKILL.md missing")
        return 1

    skill_text = skill_path.read_text(encoding="utf-8")
    skill_lines = skill_text.splitlines()
    skill_tokens = est_tokens(skill_text)

    fm_match = re.match(r"^---\n(.*?)\n---\n", skill_text, re.DOTALL)
    if not fm_match:
        errors.append("SKILL.md missing valid YAML frontmatter")
    else:
        fm = fm_match.group(1)
        if not re.search(r"^name:\s*hrea\s*$", fm, re.MULTILINE):
            errors.append("SKILL.md frontmatter missing 'name: hrea'")
        if not re.search(r"^description:\s*\S+", fm, re.MULTILINE):
            errors.append("SKILL.md frontmatter missing non-empty description")

    if len(skill_lines) > 85:
        errors.append(f"SKILL.md exceeds 85 lines ({len(skill_lines)})")
    if skill_tokens > 1200:
        errors.append(f"SKILL.md exceeds 1200 estimated tokens ({skill_tokens})")
    print(f"[SKILL.md] lines={len(skill_lines)}/85 est_tokens={skill_tokens}/1200")

    all_texts: dict[str, str] = {"SKILL.md": skill_text}
    for rel in EXPECTED_REFS:
        if rel not in skill_text:
            errors.append(f"SKILL.md does not reference {rel}")
        p = ROOT / rel
        if not p.is_file():
            errors.append(f"Missing reference pack: {rel}")
            continue
        txt = p.read_text(encoding="utf-8")
        lines = txt.splitlines()
        toks = est_tokens(txt)
        all_texts[rel] = txt
        if len(lines) > 85:
            errors.append(f"{rel} exceeds 85 lines ({len(lines)})")
        print(f"[{rel}] lines={len(lines)}/85 est_tokens={toks}")

    for rel in [*EXPECTED_ADAPTERS, "README.md"]:
        p = ROOT / rel
        if not p.is_file() or not p.read_text(encoding="utf-8").strip():
            errors.append(f"Missing or empty file: {rel}")
        else:
            print(f"[{rel}] lines={len(p.read_text(encoding='utf-8').splitlines())}")

    bundle_path = ROOT / "bundle.md"
    if not bundle_path.is_file():
        errors.append("Missing bundle.md (run scripts/package_skill.py)")
        bundle_text = ""
    else:
        bundle_text = bundle_path.read_text(encoding="utf-8")
        print(f"[bundle.md] lines={len(bundle_text.splitlines())} est_tokens={est_tokens(bundle_text)}")

    for pillar, (ref, *markers) in PILLAR_MARKERS.items():
        body = all_texts.get(ref, "")
        for marker in markers:
            if marker not in body:
                errors.append(f"Pillar '{pillar}' missing marker '{marker}' in {ref}")
            if bundle_text and marker not in bundle_text:
                errors.append(f"bundle.md missing marker '{marker}' from {ref}")

    if args.installed:
        verify_installed(Path(args.installed).expanduser().resolve(), errors)

    if errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 1

    print("ALL CHECKS PASSED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
