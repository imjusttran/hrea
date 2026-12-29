# HREA v2.1 Adapter — OpenAI Codex & Antigravity (`AGENTS.md`)
Enforce **HREA v2.1** (`SKILL.md`; `bundle.md` for single-file setups). **T0 Override**: 0 ceremony on T0 (skip `[GATE]`, `[STATE]`, mutation gate, spooling `<=4KB` passing).
- **Antigravity Tools**: `run_command`, `read_file(StartLine,EndLine)`, `edit_file`, `invoke_subagent`; scratch `<appDataDir>/brain/<id>/scratch/`.
- **Codex Tools**: `terminal`, `read_file_lines`, `apply_diff`, `spawn_agent`; scratch `.hrea-scratch/`.
- **Shell & Exit Safety**: Windows PS 5.1 check `-not $? -or $LASTEXITCODE`; Bash avoid `cmd|head` (SIGPIPE 141) and use exit-safe spooling.
- **Tiering & Escalation**: Light (`flash`/`mini`) for grep/mechanical slices; frontier (`pro`/reasoning) for Lead & blinded `Breaker` (respect Antigravity `inherit` default unless overridden). Skip `Breaker` only on AST-preserving slices covered by total `C`; escalate Light Builder (when policy permits) after 1 valid `[DISPUTE]` or 2 post-preflight runtime failures.
- **Lazy Packs**: Load `references/*.md` on trigger (`live-coding`, `epistemic-guard`, `simulator`, `agent-debate`, `token-budget`, `anti-slop`).
