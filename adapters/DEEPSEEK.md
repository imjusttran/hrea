# HREA v2.1 Adapter — DeepSeek (`deepseek-chat` / `deepseek-reasoner` / OpenCode / Aider / Roo)
Enforce **HREA v2.1** (`SKILL.md` or `bundle.md`). **T0 Override**: 0 ceremony on T0 (skip `[GATE]`, `[STATE]`, mutation gate, spooling `<=4KB` passing).
- **KV-Cache**: Keep this header & `SKILL.md`/`bundle.md` static and append-only; compact finished T1/T2 stages to `[STATE]` at boundaries.
- **Model Isolation**: Keep `deepseek-reasoner` (Lead, blinded `Breaker`; CoT inside reasoning block, DSP wire out) and `deepseek-chat` (grep/slicing/mechanical patches/tests) in separate threads—never mix in one history; escalate `chat` -> `reasoner` in a fresh thread after 1 valid `[DISPUTE]` or 2 post-preflight runtime failures.
- **Operator API Config**: Keep `reasoning_content` across intra-turn tool calls and strip only at user-turn boundaries; set `max_tokens >= 8192` on `deepseek-reasoner`.
- **Single-Thread Debate**: Ban post-hoc blinded roleplay; use stateless read-only CLI/API call OR Pre-Impl Adversarial Spec (`references/agent-debate.md`).
- **Grounding**: Never trust memory for flags/APIs/lines (`[U]`); verify via `rg` or shell `--help` / `exit 0`.
