# Token Budget Pack
## 1. Per-Task
- **Turn-Folding & Slicing**: Batch reads/greps/edits; exclude `node_modules|dist|build|target|*.lock|*.min.*`. >100L: grep sigs, read `[L-2,L+18]` (`<=30L`); search `rg --max-columns 200 --max-columns-preview -m 50` (fallback: `Grep`/`Select-String`).
- **Exit-Safe Spool (`<=20L & <=4KB, col<=200c`)**: Spool to `$L=<scratch>/<ID>.log` only on >4KB or fail (avoids SIGPIPE 141 & PS exit masking); skip passing `T0 <=4KB`; print `[TRUNCATED:<log>]` on fail:
  - Bash: `cmd > $L 2>&1; rc=$?; tail -n 20 $L|cut -c1-200|tail -c 4000; exit $rc`
  - PS5.1: `cmd *> $L; $ok=$?; $rc=$LASTEXITCODE; gc $L -Tail 20|%{$_.Substring(0,[Math]::Min(200,$_.Length))}; if(-not $ok -or $rc){exit 1}`
- **Append-Only KV-Prefix**: Never rewrite prior turns or splice timestamps; tail-read lazy packs; emit 1L `[STATE: s=2/5|lock=f::sym|cmd=...|status=GREEN|bugs=0]` ONLY at T1/T2 boundaries/compaction (never T0).
## 2. Subagent ROI, Pointer-Passing & Wire Caps
- **Cold-Cache ROI Spawn Gate**: Spawn ONLY for >=2 disjoint edited files, >4 calls, or blinded `Breaker` (never if warm parent finishes <=3 turns).
- **Model Tiering**: Fast (`haiku/flash/mini/deepseek-chat`) for grep/lint/locked patches/log triage; Reasoning (`opus/sonnet/pro/deepseek-reasoner`) for `Lead`/abduction/`Breaker`.
- **Stateless Pointer-Passing**: Pass ONLY `file::sym`/`[S:f#L]`, `board.tsv` ID, `<scratch>/C_<ID>.txt`, `<scratch>/<ID>.diff`, `verify_cmd` (no `.ctx` prose; worktree fallback: inline `[S:f#L]`; keep Builder preflight).
- **Hard Wire Caps**: Brief `<=60t` (`ROLE|LOCK|GOAL|INVARIANT|CMD|CAP`); Receipt `<=30t` 1L (`OK|FAIL` + diff/sig); Critique `<=80t` (`[DISPUTE[:static]:<ID>|f#L]` + failing `C'`/CWE | `[CLEAN:<ID>|cmd|exit=0]`).
## 3. Circuit Breakers & Call Stop-Loss
- **Concurrency & Rounds**: Max `3` concurrent (`Lead`+`Builder`+`Breaker`); max `1` critique-rebuttal round/ID (deadlock -> `Lead` test arbitration).
- **Early Kill & Stop-Loss**: Abort on `dE=0` or 2x `[SAME-SIG]`. `CAP=T0<=5, T1<=12, T2<=24, subagent<=10` (verify/mutation/cleanup exempt); breach -> clean temp, halt, `[STATE:...|status=BUDGET_CAP]`.
