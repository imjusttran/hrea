# Token Budget Pack (Per-Task & Per-Subagent Minimization)

## 1. Per-Task Token Optimization
- **Turn-Folding (`O(T^2) -> O(T)`)**: Issue all independent `rg`/range-reads in one parallel batch. Batch independent edits. Chain verification in one shell call: `preflight && verify_cmd && git diff -U0`.
- **Skeleton-First Slicing**: Never dump whole files >100L. Run signature index first:
  `rg -n "^(export |async |def |class |fn |func |struct |type |impl )" <file>`
  Then read `[L-2, L+18]` (<=30L per slice). Exclude `node_modules|dist|build|target|*.lock|*.min.*`.
- **Exit-Safe Pipe Recipes**:
  - Bash: `set -o pipefail; pytest -q --tb=line 2>&1 | tail -n 20`
  - Bash (JS/Rust): `npm test --silent 2>&1 | grep -iE "fail|err|assert" | head -n 20; exit ${PIPESTATUS[0]}`
  - PowerShell: `pytest -q --tb=line 2>&1 | Select-Object -Last 20; exit $LASTEXITCODE`
- **Zero-Echo & Diff Compression**: Use `git diff -U0` (0 unchanged context lines). Never re-print edited files or pasted logs. Refer via `[S:file#L10-24]`.
- **KV-Cache Stability & Stage Compaction**: Keep system/early prefix immutable. After each stage finishes, discard transient `[X]` probes and raw logs, retaining only:
  `[STATE: s=2/5|lock=auth.ts#L40-62|cmd=vitest|status=GREEN|bugs=0]`

## 2. Per-Subagent Token Optimization
- **Spawn Gate**: NEVER spawn subagents for `T0` or sequential single-file edits. Spawn ONLY for (a) disjoint parallel work or (b) blinded adversarial critique.
- **Model Tiering**:
  - Light/Fast (`haiku` / `flash` / `mini` / `deepseek-chat`): Repo grep, lint fixes, boilerplate/mechanical locked patches, log triage.
  - Frontier/Reasoning (`opus` / `sonnet` / `pro` / `deepseek-reasoner`): `Lead` (2-hop pin, DAG, arbitration), root-cause abduction, `Breaker` adversarial critique.
- **Stateless Pointer-Passing**: NEVER paste file bodies, long logs, or parent chat history into subagent prompts. Pass ONLY file paths + line ranges (`auth.ts#L40-62`), `board.tsv` task ID, invariant, and exact `verify_cmd`.
- **Hard Wire Caps**:
  - **DSP Brief (<=60 tokens)**: `ROLE|LOCK|GOAL|INVARIANT|CMD|CAP`
  - **DSP Receipt (<=30 tokens, 1 line)**:
    `OK|T2|d=+4/-2|exit=0|<scratch>/T2.diff` OR `FAIL|T2|sig=TypeError@L48|tail10`
  - **DSP Critique (<=80 tokens)**: `[DISPUTE:id|f#L] Claim -> Probe/Input -> [ALT:diff]` OR `[CLEAN:verified]`

## 3. Subagent Cost & Loop Circuit Breakers
- **Max Concurrent Agents**: `3` (`Lead` + `Builder` + `Breaker`).
- **Max Rounds**: `2` patch-critique rounds per task ID; escalate deadlock to `Lead` test arbitration immediately.
- **Early Kill**: Terminate or abort a subagent branch immediately if `dE=0` (no new evidence/state delta) or 2 consecutive `[SAME-SIG]` failures occur.
