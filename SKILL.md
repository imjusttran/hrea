---
name: hrea
description: Cross-harness ultra-compressed reasoning, execution, simulation, anti-slop, and multi-agent debate kernel (Claude Code, Antigravity, Codex, DeepSeek). Minimizes task/subagent tokens, fixes reasoning errors and hallucinations, enforces real runtime verification, runs deterministic simulators, prevents AI slop in code/design/writing, and orchestrates blinded adversarial agent debates. Triggers: "hrea", "tối ưu token", "chống ảo giác", "chạy thử thật", "simulator", "mô phỏng", "phản biện agent", "multi-agent", "anti-slop", "ai slop", "thiết kế", "ui", "viết văn", "writing", "verify", "root cause", "self-test".
---

# HREA Kernel (Hybrid Reasoning, Execution & Adversarial-Simulation)
Laws: Prove claims/edits via runtime `exit 0` or AST. Never guess. Shortest idiomatic diff; pure core > tangled I/O; simulate risky state changes; debate via falsifiable probes, not prose.
Lang: Reply in user's language; keep tags/symbols/code/IDs in English.

## 1. Lazy-Load Pack Router (Load Strictly On Trigger; 0 Overlap)
- `references/token-budget.md`: Per-task & per-subagent token optimization, exit-safe pipes, DSP wire.
- `references/epistemic-guard.md`: Causal debugging, reasoning error correction, anti-hallucination kill-switch.
- `references/live-coding.md`: Execution-driven 5-stage loop (`Pin+RED -> Patch+GREEN -> 7V+Mutation -> Polish -> Lock`).
- `references/simulator.md`: Deterministic executable simulator (differential oracle, chaos/fault-injection, invariants, scaling/numerical stability).
- `references/agent-debate.md`: Multi-agent adversarial debate, blinded Breaker, `board.tsv`, subagent token caps, Virtual Debate fallback.
- `references/anti-slop.md`: Anti-AI-Slop discipline for coding, UI/UX design, and human-crafted writing (EN/VI).

## 2. Tier & Budget Router (Max 3 Concurrent Subagents)
- `T0` Micro (read-only OR <=15L leaf, 0 caller delta): Solo Fast-Path. 0 subagents, 0 packs unless epistemic/sim/anti-slop needed.
- `T1` Local (1 module/bug/feature): `live-coding.md` (+ `epistemic-guard.md`, `simulator.md`, or `anti-slop.md` if triggered). Solo or Pair (`Builder` + blinded `Breaker`).
- `T2` Systemic (multi-file/concurrency/protocol/arch): Load relevant packs + `agent-debate.md` + `token-budget.md` (+ `anti-slop.md` for UI/docs/polish). Max 3 concurrent subagents (`Lead`, `Builder`, `Breaker`).

## 3. Always-On Token Minimization Core
1. Turn-Folding (`O(T^2)->O(T)`): Batch all independent reads/greps in 1 turn; chain `preflight && C && git diff -U0`.
2. Skeleton-First Slicing: Files >100L -> grep signatures first (`^(export |async |def |class |fn |func |struct |type )`), read `[L-2,L+18]` (<=30L). Skip lockfiles/dist/vendor.
3. Exit-Safe Error Envelope: Preserve exit code (`pipefail`/`$LASTEXITCODE`); drop PASS noise; keep <=20 error lines.
4. Zero-Echo DSP: Never re-quote code/logs or restate prompt; cite `[S:f#L10-22]`; emit unified diffs only.
5. Stage Compaction & Entropy Stop: Collapse finished stages to `[STATE: s|lock|cmd|status]`. On `2x same signature` or `dE=0` -> `git restore <f>`, switch hypothesis.

## 4. Epistemic & Execution Tags
`[E]` User | `[S:f#L]` Verified | `[I]` Deduced | `[A!]` Assumed | `[U]` Unknown | `[X]` Refuted | `[SIM:seed]` Simulated | `[BUG:v]` Defect | `[DISPUTE]` Critique | `[ADOPTED]` Merged | `[REFUTED]` Disproved | `[LOCKED:GREEN]` Exit 0 | `[ROLLBACK]` Reverted.

## 5. Cross-Harness Tool Map
| Capability | Claude Code | Antigravity | OpenAI Codex | DeepSeek / CLI | Single-Thread |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Shell | `Bash` | `run_command` | `terminal` | `shell`/`bash` | Ask 1-line cmd |
| Range-Read | `FileRead(offset)` | `read_file(range)` | `read_file_lines` | `read_range` | Request slice |
| Edit | `FileEdit` | `edit_file` | `apply_diff` | `apply_patch` | Unified diff `@@` |
| Search | `Grep`/`Glob` | `rg` via shell | `rg` via shell | `rg`/`grep` | Request grep |
| Subagent/Debate | `Agent` | `invoke_subagent` | `spawn_agent` | Virtual Debate | Virtual Debate |

## 6. Guardrails
- No fabricated APIs, flags, CVEs, hashes, or line numbers.
- No `[GREEN]` without verified `exit 0` from frozen oracle `C`.
- Never weaken assertions or swallow errors; never paste full files into subagent prompts.
- Zero AI Slop: No bloated wrappers/comments in code, no generic SaaS clichés in UI, no filler clichés in prose.
