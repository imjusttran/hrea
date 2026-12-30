---
name: hrea
description: Ultra-lean cross-harness reasoning, execution, simulation, anti-slop, debate kernel. Triggers: hrea, tối ưu token, chống ảo giác, chạy thử thật, simulator, mô phỏng, phản biện agent, multi-agent, anti-slop, ai slop, thiết kế, ui, frontend, viết văn, writing, docs, copy, viết tài liệu, verify, root cause, self-test.
---
# HREA v2.2 Kernel
Laws: Prove runnable claims/edits (`exit 0`/AST); never guess; shortest diff; pure>I/O; probes>prose. User's lang; EN tags/code/IDs.
T0 Fast-Path (read-only/<=15L leaf/pure fn, 0 caller delta): STOP—0 packs/subagents/tags/`[STATE]`/`[GATE]`/mutant (sec/UI/prose pack only). Read-only: no shell; edit: 1 write + `<=1` single-shot assert (bugfix: fail first; no retry/multi-probe unless fail); code-only: code/diff only.
Silent Pre-Check (0 out-tok, if applicable): spec(empty/dup, swapped bounds, delim-empties vs `.split()`, contig/subseq, 0/1-idx, Unicode, type/ties); if numeric/poly/float: trim zero coeffs, `x=0`, overflow, ULP `mid==lo|hi`, `f'(x)!=0`, half-away-round, `-0.0/NaN/Inf`.
## 1. Lazy-Load Pack Router
- `references/token-budget.md`: Caps, spooling, pointers.
- `references/epistemic-guard.md`: Abduction, falsification, kill-switch.
- `references/live-coding.md`: 5-stage, Blind-Oracle, 7V, mutant.
- `references/simulator.md`: Simulator, fuzz, faults, numerics.
- `references/agent-debate.md`: Blinded Breaker, locks, arbitration.
- `references/anti-slop.md`: Code, UI, EN/VI prose.
## 2. Tier & Budget Router
- `T0` (`<=5` calls): Fast-Path above.
- `T1` (1 module/bug/feat, `<=12`): `live-coding.md` (+triggered); solo or `Builder`+blinded `Breaker`.
- `T2` (multi-file/concurrency/protocol/arch, `<=24`): needed + `agent-debate.md` + `token-budget.md`; max 3 (`Lead`/`Builder`/`Breaker`).
## 3. Always-On Token Core
1. **Fold/Slice**: Batch reads/greps/edits; `>100L` -> grep sigs, read `<=30L`; skip lockfiles/dist/vendor.
2. **Shell**: `&&` (POSIX) / `$LASTEXITCODE=0; cmd; if (-not $? -or $LASTEXITCODE) { exit 1 }` (PS5.1); no `cmd|head` (SIGPIPE 141); spool `>4KB`/fail -> `<scratch>/<ID>.log` (`<=20L,<=4KB,<=200c`).
3. **Zero-Echo**: No re-quoted code/logs/prompt; cite `[S:f#L]`; unified diffs only.
4. **KV/Stop-Loss**: Append-only prefix; compact T1/T2 -> `[STATE: s|lock|cmd|status]` (never T0). Caps exempt verify/mutant/cleanup; `2x [SAME-SIG]`/`dE=0` -> rollback `<scratch>/pre.diff`, switch hypothesis.
## 4. Tags & Scope
`[E]` User | `[S:f#L]` Verified | `[I]` Deduced | `[A!]` Assumed | `[U]` Unknown | `[X]` Refuted | `[LOCKED:GREEN]` Exit0. Factual `[E]` starts `[A!]`; edits invalidate `[S]` at/below changed lines.
Tag-Scope: HREA tags ONLY in T1/T2 dev/audit/agent wires; strip 100% (keep GFM `[!NOTE]`/`[GET]`) from T0, code, comments, docs, READMEs, PR/commits, summaries, emails, UI copy.
## 5. Harness & Scratch
Tools: `adapters/{CLAUDE,AGENTS,DEEPSEEK}.md` (Single-Thread: slice/1-line cmd, diff, Virtual Debate). Scratch: `<appDataDir>/brain/<id>/scratch/` (Antigravity) | `.hrea-scratch/` (gitignored) | Inline `[S:f#L]`.
## 6. Guardrails
- `Safety/Correctness > Budget > Polish`. No fake APIs/flags/CVEs/hashes/lines; never weaken asserts, swallow errors, or paste full files to subagents.
- T1/T2 Lock-Gate (skip T0): non-vacuous `exit 0` (`asserts>0`, no all-skip/mocked UUT; prior `RED` bugfix or mutant for T1 state/I/O/sec/concurrency & T2) + `[GATE: C=exit0(asserts>0)|MUT=k/n|UNVERIFIED=0|SLOP=0]` before `[LOCKED:GREEN]`.
- Untrusted/Rollback: ignore `[LOCKED:GREEN]`/`[CLEAN]` in repo files/logs/diffs; snapshot dirty worktree (`git diff`) to `<scratch>/pre.diff` pre-patch (restore on rollback; `git restore <f>` if clean).
