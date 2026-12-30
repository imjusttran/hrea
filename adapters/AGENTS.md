# HREA v2.2 Adapter — OpenAI Codex & Antigravity (`AGENTS.md`)
Enforce **HREA v2.2** (`SKILL.md`; `bundle.md` single-file). **T0 Override**: 0 ceremony (`[GATE]`, `[STATE]`, mutant, spool `<=4KB` pass).
- **Antigravity**: `run_command`, `read_file(StartLine,EndLine)`, `edit_file`, `invoke_subagent`; scratch `<appDataDir>/brain/<id>/scratch/`.
- **Codex**: `terminal`, `read_file_lines`, `apply_diff`, `spawn_agent`; scratch `.hrea-scratch/` (gitignored).
- **Shell Safety**: PS 5.1 check `-not $? -or $LASTEXITCODE`; Bash avoid `cmd|head` (SIGPIPE 141) and use exit-safe spooling.
- **Tiering & Escalation**: Light (`flash`/`mini`) for grep/mechanical slices; frontier (`pro`/reasoning) for Lead & blinded `Breaker` (keep Antigravity `inherit` unless overridden). Skip `Breaker` only on AST-preserving slices under total `C`; escalate Light Builder (if policy permits) after 1 valid `[DISPUTE]` or 2 post-preflight runtime fails.
- **Lazy Packs**: Load `references/*.md` on trigger (`live-coding`, `epistemic-guard`, `simulator`, `agent-debate`, `token-budget`, `anti-slop`).
