# Changelog

## [1.0.0] - 2026-12-17
### Added
- `SKILL.md` micro-kernel (46 lines, ~858 est. tokens) with progressive disclosure and cross-harness tool map (Claude Code, Antigravity, OpenAI Codex, DeepSeek Harness, Single-Thread Chat).
- Six zero-overlap lazy packs under `references/`:
  - `token-budget.md`: Per-task and per-subagent token minimization (turn-folding, skeleton-first slicing, exit-safe pipes, pointer-passing, wire caps).
  - `epistemic-guard.md`: Backward causal abduction, tri-hypothesis falsification (`H1/H2/H3`), 4 causal gates, hallucination kill-switch, and same-signature circuit breaker.
  - `live-coding.md`: Execution-driven 5-stage loop (`Pin+RED -> Patch+GREEN -> 7V+Mutation -> Polish -> Lock`), blind-oracle guard, zero-fixture asserts, and embodied state-delta verification.
  - `simulator.md`: Deterministic pure-kernel micro-simulator (`[SIM:seed]`) with differential oracle, chaos fault-injection, invariant monitoring, and empirical scaling probes.
  - `agent-debate.md`: Blinded adversarial debate (`Lead` / `Builder` / `Breaker`), `board.tsv` disjoint locks, runtime arbitration, and Virtual Debate fallback.
  - `anti-slop.md`: Anti-AI-Slop rules for coding, UI/UX design, and human-crafted writing (EN/VI).
- Harness adapters (`adapters/CLAUDE.md`, `adapters/AGENTS.md`, `adapters/DEEPSEEK.md`) and single-file compiled `bundle.md`.
- Zero-dependency packaging/verification scripts (`scripts/package_skill.py`, `scripts/verify_skill.py`), installers (`install.ps1`, `install.sh`), and GitHub Actions CI.
