# Token Budget Pack
## 1. Per-Task
- **Turn-Folding & Slicing**: Batch tool calls; skip vendor/build/lockfiles. `>100L`: grep sigs, read `[L-2,L+18]`; search `rg --max-columns 200 --max-columns-preview -m 50` (fallback: `Grep`/`Select-String`).
- **Exit-Safe Spool** (`$L=<scratch>/<ID>.log`, `>4KB`/fail only; `<=20L/4KB/200c`, print `[TRUNCATED:$L]` on fail):
  - Bash: `cmd >"$L" 2>&1; rc=$?; tail -n 20 "$L"|cut -c1-200|tail -c 4000; exit $rc`
  - PS5.1: `$LASTEXITCODE=0; cmd *> $L; $ok=$?; $rc=$LASTEXITCODE; gc $L -Tail 20|%{if($_){$_.Substring(0,[Math]::Min(200,$_.Length))}}; if(-not $ok -or $rc){exit 1}`
- **KV-Prefix**: Append-only; never rewrite turns or splice timestamps; tail-read lazy packs. T1/T2 boundary only: `[STATE: s=k/n|lock=f::sym|cmd=...|status=GREEN|bugs=0]`.
## 2. Subagents, Pointer-Passing & Wire Caps
- **ROI Spawn Gate**: Spawn ONLY for `>=2` disjoint edits, `>4` calls, or blinded `Breaker` (skip if parent finishes `<=3` turns).
- **Tiering**: Light (`haiku/flash/mini/deepseek-chat`) grep/lint/mechanical; Frontier (`opus/sonnet/pro/deepseek-reasoner`) `Lead`/abduction/`Breaker`/stateful/sec.
- **Pointer-Passing**: Pass ONLY `file::sym`/`[S:f#L]`, `board.tsv` ID, `<scratch>/C_<ID>.txt`, `<scratch>/<ID>.diff`, `verify_cmd` (no `.ctx` prose; inline `[S:f#L]` fallback; keep Builder preflight).
- **Wire Caps**: Brief `<=60t` (`ROLE|LOCK|GOAL|INVARIANT|CMD|CAP`); Receipt `<=30t` 1L (`OK|FAIL`+diff/sig); Critique `<=80t` (`[DISPUTE[:static]:<ID>|f#L]`+`C'`/CWE | `[CLEAN:<ID>|cmd|exit=0]`).
## 3. Stop-Loss
- Max `3` concurrent (`Lead+Builder+Breaker`); max `1` critique round/ID (deadlock -> `Lead` runs test).
- Abort on `dE=0` or `2x [SAME-SIG]`. `CAP=T0<=5, T1<=12, T2<=24, subagent<=10` (verify/mutation/cleanup exempt); breach -> clean temp, halt, `[STATE:...|status=BUDGET_CAP]`.
