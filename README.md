# HREA — Hybrid Reasoning, Execution & Adversarial-Simulation Skill

[![Verify Skill](https://github.com/imjusttran/hrea/actions/workflows/verify.yml/badge.svg)](https://github.com/imjusttran/hrea/actions/workflows/verify.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

Cross-harness agent skill for **Claude Code**, **Antigravity**, **OpenAI Codex**, and **DeepSeek Harness** (OpenCode, Aider, Roo, CLI/API).

HREA v2.1 (evolved via 10-agent + 15-agent adversarial debates and grounded in EvalPlus HumanEval+) uses progressive disclosure: an always-on 33-line kernel (`SKILL.md`, ~701 est. tokens) routes to six zero-overlap lazy packs (12–23 lines each) only when triggered.

## Six Pillars

| Pillar | Pack | What It Enforces |
| :--- | :--- | :--- |
| **Token Minimization** | [`references/token-budget.md`](references/token-budget.md) | Turn-folding, skeleton-first slicing (`<=30L`), exit-safe log spooling (`<=20L & <=4KB`, `col<=200c`), append-only KV-prefix, call stop-losses, Cold-Cache ROI spawn gate, and pointer-passing briefs (`<=60 tok`). |
| **Epistemic Guard** | [`references/epistemic-guard.md`](references/epistemic-guard.md) | Backward causal abduction, `H0/H1/H2/H3` pre-registered falsification, 4 causal gates, weakest-link chain, write-invalidation, installed-version gate, and evidence-monotonicity. |
| **Live Execution Coding** | [`references/live-coding.md`](references/live-coding.md) | 5-stage loop (`Pin+RED -> Patch+GREEN -> 7V+Mutation -> Polish -> Lock`), blind-oracle guard, cross-OS/anti-flake hygiene, embodied state-delta + round-trip checks, and Executed Mutation Gate. |
| **Deterministic Simulator** | [`references/simulator.md`](references/simulator.md) | Pure `step(state, event, rng, clock)` micro-simulators with `[SIM:seed]` covering differential/metamorphic fuzzing + `ddmin` shrinking, chaos fault-injection, invariants, scaling probes, and 5-boundary reality-gap handoff. |
| **Adversarial Agent Debate** | [`references/agent-debate.md`](references/agent-debate.md) | Max 3 agents (`Lead`, `Builder`, blinded `Breaker`) with `file::sym` locks + `C_<ID>.txt` contracts, executable-probe-first disputes (1-round cap), runtime `exit 0` arbitration, and Pre-Impl Adversarial Spec fallback. |
| **Anti-AI-Slop** | [`references/anti-slop.md`](references/anti-slop.md) | Strips speculative code bloat & `any` escapes, enforces framework-agnostic UI craft with headless `[U]` honesty, bans EN/VI syntactic slop tells, runs `Zero-Dead-Word Pass`, and strips HREA tags from user deliverables. |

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
Append [`adapters/DEEPSEEK.md`](adapters/DEEPSEEK.md) + [`bundle.md`](bundle.md) (single-file compiled bundle, 128 lines / ~2,888 est. tokens) into your system prompt or rules file. Keep the prefix static across turns for KV-cache hits.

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
