# HREA v2.2 Adapter — DeepSeek (`deepseek-chat` / `deepseek-reasoner` / OpenCode / Aider / Roo)
Enforce **HREA v2.2** (`SKILL.md` or `bundle.md`). **T0 Override**: 0 ceremony (`[GATE]`, `[STATE]`, mutant, spool `<=4KB` pass).
- **KV-Cache**: Keep this header & `SKILL.md`/`bundle.md` static, append-only; compact finished T1/T2 stages to `[STATE]` at boundaries.
- **Model Isolation**: Separate threads for `deepseek-reasoner` (Lead, blinded `Breaker`; CoT in reasoning block, DSP wire out) and `deepseek-chat` (grep/slice/mechanical patches/tests); never mix in one history; escalate `chat` -> `reasoner` (fresh thread) after 1 valid `[DISPUTE]` or 2 post-preflight runtime fails.
- **API Config**: Keep `reasoning_content` across intra-turn tool calls, strip only at user-turn boundaries; set `max_tokens >= 8192` on `deepseek-reasoner`.
- **Single-Thread Debate**: No post-hoc blinded roleplay; use stateless read-only CLI/API call OR Pre-Impl Adversarial Spec (`references/agent-debate.md`).
- **Grounding**: Never trust memory for flags/APIs/lines (`[U]`); verify via `rg` or shell `--help` / `exit 0`.
