"""Compile deterministic LF bundle.md and optionally install or sync /hrea."""

import argparse
from pathlib import Path
import re
import shutil
import sys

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
COPY_IGNORE = shutil.ignore_patterns("__pycache__", "*.pyc", "*.pyo", ".DS_Store")
FRONTMATTER_RE = re.compile(r"^---\n.*?\n---\n+", re.DOTALL)
ROUTER_RE = re.compile(r"^## 1\. Lazy-Load Pack Router\b.*?(?=^## 2\.)", re.DOTALL | re.MULTILINE)


def normalize_lf(text: str) -> str:
    return text.replace("\r\n", "\n").replace("\r", "\n")


def render_bundle(root: Path = ROOT) -> str:
    skill_text = normalize_lf((root / "SKILL.md").read_bytes().decode("utf-8"))
    body, fm_count = FRONTMATTER_RE.subn("", skill_text, count=1)
    if fm_count != 1:
        raise ValueError("SKILL.md missing valid YAML frontmatter block")

    # Strip Lazy-Load Pack Router section since all packs are inlined into bundle.md
    body, router_count = ROUTER_RE.subn("", body, count=1)
    if router_count != 1:
        raise ValueError("SKILL.md missing expected '## 1. Lazy-Load Pack Router' ... '## 2.' section")

    parts = ["<!-- HREA Ultra-Compressed Single-File Bundle -->", body.strip()]
    for rel in REF_ORDER:
        ref_text = normalize_lf((root / rel).read_bytes().decode("utf-8")).strip()
        parts.append(ref_text)

    return "\n\n".join(parts) + "\n"


def build_bundle(out_path: Path | None = None) -> Path:
    rendered = render_bundle(ROOT)
    target = out_path.resolve() if out_path else ROOT / "bundle.md"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(rendered.encode("utf-8"))
    return target


def _check_target(target: Path) -> None:
    if target.resolve() == ROOT.resolve():
        raise ValueError(f"Target directory must differ from repository root: {target}")


def _replace_dir(src: Path, dst: Path) -> None:
    if dst.exists():
        shutil.rmtree(dst)
    shutil.copytree(src, dst, ignore=COPY_IGNORE)


def _copy_skill_tree(target: Path, bundle_src: Path, extra_dirs: tuple[str, ...] = ()) -> None:
    _check_target(target)
    target.mkdir(parents=True, exist_ok=True)
    shutil.copy2(ROOT / "SKILL.md", target / "SKILL.md")
    shutil.copy2(bundle_src, target / "bundle.md")
    for rel_dir in ("references", "adapters", *extra_dirs):
        _replace_dir(ROOT / rel_dir, target / rel_dir)


def install_skill(target: Path, bundle_src: Path | None = None) -> None:
    _copy_skill_tree(target, bundle_src or (ROOT / "bundle.md"))


def sync_github(target: Path, bundle_src: Path | None = None) -> None:
    if not target.is_dir():
        raise FileNotFoundError(f"GitHub sync target directory does not exist: {target}")
    _copy_skill_tree(target, bundle_src or (ROOT / "bundle.md"), extra_dirs=("scripts",))


def main() -> int:
    parser = argparse.ArgumentParser(description="Package HREA bundle.md and install or sync /hrea.")
    parser.add_argument(
        "--check",
        action="store_true",
        help="Verify bundle.md matches compiled LF output without writing to disk.",
    )
    parser.add_argument(
        "--out",
        default=None,
        help="Write compiled bundle to a custom path instead of overwriting bundle.md.",
    )
    parser.add_argument(
        "--install",
        nargs="?",
        const=str(DEFAULT_INSTALL_DIR),
        default=None,
        help="Install packaged /hrea skill to target path (default: ~/.gemini/config/skills/hrea).",
    )
    parser.add_argument(
        "--sync-github",
        default=None,
        help="Copy SKILL.md, bundle.md, references/, adapters/, and scripts/ into an existing repo dir.",
    )
    args = parser.parse_args()

    if args.check and (args.out or args.install or args.sync_github):
        parser.error("--check cannot be combined with --out, --install, or --sync-github")

    try:
        if args.check:
            expected = render_bundle(ROOT).encode("utf-8")
            bundle_path = ROOT / "bundle.md"
            if not bundle_path.is_file():
                print(f"ERROR: Missing {bundle_path}", file=sys.stderr)
                return 1
            actual = bundle_path.read_bytes()
            if actual != expected:
                hint = " (non-LF newlines detected)" if b"\r" in actual else ""
                print(f"ERROR: Out-of-date {bundle_path}{hint}", file=sys.stderr)
                return 1
            print(f"OK: {bundle_path} is up to date ({len(actual.decode('utf-8').splitlines())} lines, LF)")
            return 0

        install_target = Path(args.install).expanduser().resolve() if args.install else None
        sync_target = Path(args.sync_github).expanduser().resolve() if args.sync_github else None
        if install_target:
            _check_target(install_target)
        if sync_target:
            _check_target(sync_target)
            if not sync_target.is_dir():
                raise FileNotFoundError(f"GitHub sync target directory does not exist: {sync_target}")

        out_path = Path(args.out).expanduser() if args.out else None
        bundle_path = build_bundle(out_path)
        lines = len(bundle_path.read_bytes().decode("utf-8").splitlines())
        print(f"Built {bundle_path} ({lines} lines)")

        if install_target:
            install_skill(install_target, bundle_path)
            print(f"Installed /hrea skill to {install_target}")

        if sync_target:
            sync_github(sync_target, bundle_path)
            print(f"Synced /hrea files to {sync_target}")
    except (ValueError, FileNotFoundError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
