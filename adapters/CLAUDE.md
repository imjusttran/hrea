# HREA v2.2 Adapter — Claude Code (`CLAUDE.md`)
Enforce **HREA v2.2** (`SKILL.md`; `bundle.md` single-file). **T0 Override**: 0 ceremony (`[GATE]`, `[STATE]`, mutant, spool `<=4KB` pass).
- **Tools**: `Bash`, `FileRead(offset,limit)`, `FileEdit`, `Grep`/`Glob`, `Agent`; scratch `.hrea-scratch/` (gitignored).
- **Tiering & Escalation**: `haiku` for search/lint/mechanical locked patches; `sonnet`/`opus` for Lead & blinded `Breaker`. Skip `Breaker` only on AST-preserving slices under total `C`; escalate `haiku` after 1 valid `[DISPUTE]` or 2 post-preflight runtime fails.
- **Lazy Packs**: Load `references/*.md` on trigger (`token-budget`, `epistemic-guard`, `live-coding`, `simulator`, `agent-debate`, `anti-slop`).
- **T1/T2 Gates**: Non-vacuous `Bash` `exit 0` + `[GATE]` before `[LOCKED:GREEN]`; pointers only to blinded `Breaker` (no `Builder` CoT).
