# HREA — Hybrid Reasoning, Execution & Adversarial-Simulation Skill

[![Verify Skill](https://github.com/imjusttran/hrea/actions/workflows/verify.yml/badge.svg)](https://github.com/imjusttran/hrea/actions/workflows/verify.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

Cross-harness agent skill for **Claude Code**, **Antigravity**, **OpenAI Codex**, and **DeepSeek Harness** (OpenCode, Aider, Roo, CLI/API).

HREA uses progressive disclosure: an always-on 46-line kernel (`SKILL.md`, ~858 est. tokens) routes to six zero-overlap lazy packs (25–33 lines each) only when triggered.

## Six Pillars

| Pillar | Pack | What It Enforces |
| :--- | :--- | :--- |
| **Token Minimization** | [`references/token-budget.md`](references/token-budget.md) | Turn-folding, skeleton-first slicing (`<=30L`), exit-safe pipes (`<=20` error lines), `git diff -U0`, stage compaction `[STATE: ...]`, pointer-passing subagent briefs (`<=60 tok`), receipts (`<=30 tok`), and light/frontier model tiering. |
| **Epistemic Guard** | [`references/epistemic-guard.md`](references/epistemic-guard.md) | Backward causal abduction (`G <= P_k <= Root`), tri-hypothesis falsification (`H1/H2/H3`), 4 causal gates, grounding precedence (`exit 0 > AST > Spec > Docs > Memory [U]`), `[SAME-SIG]` circuit breaker, and anti-sycophancy. |
| **Live Execution Coding** | [`references/live-coding.md`](references/live-coding.md) | 5-stage loop (`Pin+RED -> Patch+GREEN -> 7V+Mutation -> Polish -> Lock`), blind-oracle guard, free static pre-flight, zero-fixture asserts, embodied state-delta (`dS`), and 7-vector security/edge audit. |
| **Deterministic Simulator** | [`references/simulator.md`](references/simulator.md) | Pure `step(state, event, rng, clock)` micro-simulators with pinned `[SIM:seed]` covering differential oracle + shrinking, chaos fault-injection, conservation/invariant checks, and `N/10N/100N` scaling probes. |
| **Adversarial Agent Debate** | [`references/agent-debate.md`](references/agent-debate.md) | Max 3 agents (`Lead`, `Builder`, blinded `Breaker`) with disjoint `board.tsv` line locks. `Breaker` never sees `Builder` CoT; disputes (`[DISPUTE]`/`[ADOPTED]`/`[REFUTED]`) are arbitrated by runtime `exit 0`, with Virtual Debate fallback for single-thread harnesses. |
| **Anti-AI-Slop** | [`references/anti-slop.md`](references/anti-slop.md) | Strips speculative wrappers/bloat in code, bans generic SaaS UI clichés (gradient blobs, 3-card grids, emoji buttons), and cuts EN/VI LLM prose clichés with a mandatory 20–30% filler-reduction pass. |

## Quick Install

Clone the repository once:

```bash
git clone https://github.com/imjusttran/hrea.git
cd hrea
```

### Windows (PowerShell)
```powershell
.\install.ps1 -Target antigravity   # ~/.gemini/config/skills/hrea
.\install.ps1 -Target claude        # ~/.claude/skills/hrea
.\install.ps1 -Target codex         # ~/.codex/skills/hrea
.\install.ps1 -Target all           # All three
```

### macOS / Linux
```bash
bash install.sh antigravity   # or: claude | codex | all
```

### DeepSeek Harness / Single-Prompt Agents
Append [`adapters/DEEPSEEK.md`](adapters/DEEPSEEK.md) + [`bundle.md`](bundle.md) (single-file compiled bundle, 225 lines) into your system prompt or rules file. Keep the prefix static across turns for KV-cache hits.

Optional drop-in rule shims are provided in [`adapters/CLAUDE.md`](adapters/CLAUDE.md) and [`adapters/AGENTS.md`](adapters/AGENTS.md).

## Usage Examples

```text
/hrea fix the race condition in queue.py, run a chaos simulator with a pinned seed, and verify exit 0
/hrea refactor auth middleware using blinded Builder/Breaker debate under strict token caps
/hrea design an order-management dashboard with zero AI slop and write concise docs
```

## Repository Structure

```text
hrea/
├── SKILL.md                     # Always-on micro-kernel (<=85 lines, <=1200 est. tokens)
├── bundle.md                    # Compiled single-file bundle (auto-built from SKILL.md + references/)
├── references/                  # 6 lazy-loaded domain packs
│   ├── token-budget.md
│   ├── epistemic-guard.md
│   ├── live-coding.md
│   ├── simulator.md
│   ├── agent-debate.md
│   └── anti-slop.md
├── adapters/                    # Drop-in harness shims (CLAUDE.md, AGENTS.md, DEEPSEEK.md)
├── scripts/
│   ├── package_skill.py         # Rebuilds bundle.md and installs /hrea
│   └── verify_skill.py          # Zero-dependency stdlib CI verifier
├── install.ps1 / install.sh     # One-command cross-platform installers
├── .github/workflows/verify.yml # CI check on push & PR
├── CHANGELOG.md
└── LICENSE
```

## Development & Verification

After editing `SKILL.md` or any file in `references/`, rebuild `bundle.md` and run the verifier:

```bash
python scripts/package_skill.py
python scripts/verify_skill.py
```

Both scripts use Python 3 standard library only (zero external dependencies).

## License

[MIT](LICENSE)
