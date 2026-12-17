"""Compile single-file bundle.md and optionally install /hrea into a target skills directory."""

import argparse
from pathlib import Path
import re
import shutil

ROOT = Path(__file__).resolve().parent.parent
REF_ORDER = [
    "references/token-budget.md",
    "references/epistemic-guard.md",
    "references/live-coding.md",
    "references/simulator.md",
    "references/agent-debate.md",
    "references/anti-slop.md",
]
DEFAULT_INSTALL_DIR = Path.home() / ".gemini" / "config" / "skills" / "hrea"


def build_bundle() -> Path:
    skill_text = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    body = re.sub(r"^---\n.*?\n---\n+", "", skill_text, count=1, flags=re.DOTALL)
    # Strip Lazy-Load Pack Router section since all packs are inlined into bundle.md
    body = re.sub(
        r"^## 1\. Lazy-Load Pack Router.*?(?=^## 2\.)",
        "",
        body,
        count=1,
        flags=re.DOTALL | re.MULTILINE,
    ).strip()

    parts = ["<!-- HREA Ultra-Compressed Single-File Bundle -->", body]
    for rel in REF_ORDER:
        parts.append((ROOT / rel).read_text(encoding="utf-8").strip())

    bundle_path = ROOT / "bundle.md"
    bundle_path.write_text("\n\n".join(parts) + "\n", encoding="utf-8")
    return bundle_path


def install_skill(target: Path) -> None:
    target.mkdir(parents=True, exist_ok=True)
    for rel_file in ("SKILL.md", "bundle.md"):
        shutil.copy2(ROOT / rel_file, target / rel_file)

    for rel_dir in ("references", "adapters"):
        dst_dir = target / rel_dir
        if dst_dir.exists():
            shutil.rmtree(dst_dir)
        shutil.copytree(ROOT / rel_dir, dst_dir)


def main() -> int:
    parser = argparse.ArgumentParser(description="Package HREA bundle.md and install /hrea.")
    parser.add_argument(
        "--install",
        nargs="?",
        const=str(DEFAULT_INSTALL_DIR),
        default=None,
        help="Install packaged /hrea skill to target path (default: ~/.gemini/config/skills/hrea).",
    )
    args = parser.parse_args()

    bundle_path = build_bundle()
    lines = len(bundle_path.read_text(encoding="utf-8").splitlines())
    print(f"Built {bundle_path} ({lines} lines)")

    if args.install:
        target = Path(args.install).expanduser().resolve()
        install_skill(target)
        print(f"Installed /hrea skill to {target}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
