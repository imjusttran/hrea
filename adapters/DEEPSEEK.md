# HREA Harness Adapter — DeepSeek Harness (`deepseek-chat` / `deepseek-reasoner` / OpenCode / Aider / Roo)

Enforce **HREA** (`SKILL.md` or single-file `bundle.md`):
- **KV-Cache Discipline**: Keep this header & `SKILL.md`/`bundle.md` prefix static across turns (maximizes DeepSeek prefix cache hits); compact finished stages to `[STATE: s|lock|cmd|status]`.
- **Reasoner vs Chat Split**:
  - `deepseek-reasoner`: Lead (Tri-Hypothesis `H1/H2/H3`, 4 Causal Gates, DAG, `simulator.md`) and blinded `Breaker` critique. Keep CoT strictly inside reasoning block; emit concise DSP wire only.
  - `deepseek-chat`: Fast `rg` slicing, boilerplate patches, test execution, log triage.
- **Single-Thread Virtual Debate**: If harness lacks subagent spawning, run sequential context-isolated passes `[LEAD] -> [BUILDER] -> [BREAKER (blinded)] -> [ARBITER]` and arbitrate via real shell `exit 0`.
- **Grounding**: Never trust memory for flags/APIs/lines (`[U]`); verify via `rg` or shell `--help` / `exit 0` first.
