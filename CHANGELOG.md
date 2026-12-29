# Changelog

## [2.1.0] - 2026-12-29
### Optimized via 15-Agent 4-Phase Adversarial Debate (Grounded in EvalPlus HumanEval+ Benchmark)
- **-39% Bundle Token Compression (`4,750 -> 2,888 est. tokens`, `223L -> 128L`)**: Cut `SKILL.md` to 33 lines (~701 est. tokens, -34% vs v2.0 and -18% vs v1.0) and compressed all 6 `references/*.md` packs to 12–23 lines each with zero overlap.
- **T0 Zero-Ceremony Fast-Path + Silent Spec-Edge & Numeric Pre-Check**: Eliminated v2.0's small-model latency/token overhead on `T0`/pure-function tasks while hoisting a 1-line silent Spec-Edge & Numeric Pre-Check into `SKILL.md` so edge-case traps (`HumanEval/32`, `125`, `132`) are caught without loading heavy packs.
- **Safety & Cross-Harness Fixes**: Fixed dirty-worktree snapshot timing (snapshot to `<scratch>/pre.diff` *before patching*, not before rollback), preserved PowerShell 5.1 `-not $? -or $LASTEXITCODE` & Bash SIGPIPE safety, harmonized `[DISPUTE[:static]:<ID>|f#L]` wire formats, and extended Tag-Scope stripping to user summaries (`0/6` tag leaks).

## [2.0.0] - 2026-12-18
### Evolved via 10-Agent Adversarial Debate (5 Proposers x 4 Blinded Critics -> Chief Arbiter)
- **Kernel (`SKILL.md`)**: Fixed PowerShell 5.1 exit-code chaining (`-not $? -or $LASTEXITCODE`), added byte/column output envelope (`<=20L & <=4KB`, `col<=200c`), call stop-losses (`T0<=5, T1<=12, T2<=24`), Tag-Scope Boundary (100% strip of HREA tags from user-facing docs/README/UI copy), cross-harness `Scratch` map, Pre-Lock Gate (`[GATE: ...]`), and Untrusted Data & Dirty-Worktree snapshot hygiene.
- **Token Budget (`token-budget.md`)**: Replaced SIGPIPE-prone pipes with per-task `<scratch>/<ID>.log` exit-safe spooling, append-only KV-prefix discipline, and Cold-Cache ROI Spawn Gate.
- **Epistemic Guard (`epistemic-guard.md`)**: Added `H0` Env/Oracle/Artifact hypothesis, Pre-Registered Falsification Partition, Weakest-Link multi-hop chain, Write-Invalidation, Installed-Version Gate, and Evidence-Monotonicity.
- **Live Coding & Simulator (`live-coding.md`, `simulator.md`)**: Banned mental mutation in favor of Executed Mutation Gate, added Cross-OS & Anti-Flake Hygiene (`:0` direct bind, handle-close before cleanup), added oracle-free Metamorphic/Property Fuzzing + bounded `ddmin` shrinking, and 5-category Reality-Gap boundary handoff blocking `[LOCKED:GREEN]` until discharged.
- **Agent Debate (`agent-debate.md`)**: Upgraded to `file::sym` symbol locks + `<scratch>/C_<ID>.txt` contract packets, Executable-Probe-First disputes (1-round cap), Risk-Tiered Breaker Skip & Light-Builder Escalation, and replaced post-hoc blinded roleplay with Pre-Implementation Adversarial Spec.
- **Anti-AI-Slop & Adapters (`anti-slop.md`, `adapters/*`)**: De-Tailwinded UI craft (framework-agnostic CSS + headless `[U]` honesty), expanded EN/VI syntactic slop tells + `Zero-Dead-Word Pass`, deleted redundant §4, and added DeepSeek `reasoning_content` / `max_tokens >= 8192` operator config.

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
