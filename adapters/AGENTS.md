# HREA Harness Adapter — OpenAI Codex & Antigravity (`AGENTS.md`)

Enforce **HREA** (`SKILL.md`):
- **Tools**:
  - Antigravity: `run_command`, `read_file(StartLine,EndLine)`, `edit_file`, `invoke_subagent`.
  - Codex: `terminal`, `read_file_lines`, `apply_diff`, `spawn_agent`.
- **Token Core**: Batch parallel reads/greps; skeleton-first `rg` before slicing <=30L; preserve exit codes (`$LASTEXITCODE` on Windows PowerShell, `pipefail` on Bash); zero-echo diffs (`git diff -U0`).
- **Subagent Tiering & Pointers**: Light model (`flash`/`mini`) for grep & mechanical slices; frontier (`pro`/reasoning) for Lead & blinded Breaker. Brief <=60 tok (`ROLE|LOCK|GOAL|INVARIANT|CMD|CAP`), receipt <=30 tok.
- **Execution, Simulator & Anti-Slop**: Always run frozen oracle `C` (`RED -> GREEN`); load `references/simulator.md` (`[SIM:seed]`) for state/concurrency/math/scaling; load `references/anti-slop.md` for code polish, UI/UX design, or prose (`bundle.md` provides all packs combined).
