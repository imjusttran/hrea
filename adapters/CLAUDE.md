# HREA Harness Adapter — Claude Code (`CLAUDE.md`)

Enforce **HREA** (`SKILL.md`):
- **Tools**: `Bash` (exit-safe pipe <=20 err lines), `FileRead(offset,limit)` (<=30L after `Grep`), `FileEdit` (surgical diff), `Agent` (max 3 concurrent, pointer-only briefs <=60 tok, receipts <=30 tok).
- **Model Tiering**: Use `haiku` for search/lint/mechanical locked patches; `sonnet`/`opus` for Lead root-cause & blinded Breaker critique.
- **Lazy Packs**: Read `references/*.md` ONLY on trigger (`token-budget`, `epistemic-guard`, `live-coding`, `simulator`, `agent-debate`, `anti-slop`). Use `bundle.md` for single-file system-prompt setups.
- **Execution Law**: `Pin+RED(C) -> Patch+GREEN(C) -> 7V+Mutation(C') -> Polish -> Lock`. Never claim `[GREEN]` without `Bash` `exit 0`.
- **Debate Law**: Pass diff/line pointers ONLY to blinded `Breaker` (no `Builder` CoT). Arbitrate disputes by running a test/simulator, never prose.
