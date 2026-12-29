# HREA v2.1 Adapter — Claude Code (`CLAUDE.md`)
Enforce **HREA v2.1** (`SKILL.md`; `bundle.md` for single-file setups). **T0 Override**: 0 ceremony on T0 (skip `[GATE]`, `[STATE]`, mutation gate, spooling `<=4KB` passing).
- **Tools**: `Bash`, `FileRead(offset,limit)`, `FileEdit`, `Grep`/`Glob`, `Agent`; scratch `.hrea-scratch/` (gitignored).
- **Tiering & Escalation**: `haiku` for search/lint/mechanical locked patches; `sonnet`/`opus` for Lead & blinded `Breaker`. Skip `Breaker` only on AST-preserving slices covered by total `C`; escalate `haiku` after 1 valid `[DISPUTE]` or 2 post-preflight runtime failures.
- **Lazy Packs**: Load `references/*.md` strictly on trigger (`token-budget`, `epistemic-guard`, `live-coding`, `simulator`, `agent-debate`, `anti-slop`).
- **T1/T2 Gates**: Require non-vacuous `Bash` `exit 0` + `[GATE]` before `[LOCKED:GREEN]`; pass pointers only to blinded `Breaker` (no `Builder` CoT).
