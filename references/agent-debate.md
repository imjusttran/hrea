# Multi-Agent Debate Pack (T1/T2)
Tiering/wire caps/pointers: `token-budget.md`. Tags: `[DISPUTE]` flaw, `[ADOPTED]` patched, `[REFUTED]` invalid.
## 1. Topology & Blinded Law
- `Lead`: 2-hop pin, disjoint `file::sym` locks (1 writer/file; out-of-scope=`[DISPUTE]`), frozen `C` + `<scratch>/C_<ID>.txt` (contract+`C_int`+1-hop sigs `<=15L`), `exit 0` arbiter.
- `Builder`: locked `file::sym` ONLY, `RED->GREEN(C)`, `<scratch>/<ID>.diff`, 1L receipt.
- `Breaker` (**BLINDED** to Builder CoT/logs): read/`inherit` workspace; reads repo/`C`+`C_<ID>.txt`+`<ID>.diff` ONLY; attacks logic/7V/sec/invariants.
- **Skip/Escalate**: Skip `Breaker` ONLY on AST-preserving slices under total `C`. Escalate Light->Frontier after 1 valid `[DISPUTE]` or 2 post-preflight fails.
## 2. Blackboard (`<scratch>/board.tsv`)
- 1 row/task: `ID|ORD|ROLE|LOCK|INVARIANT|VERIFY_CMD|BUDGET|STATUS`. Drop `[X]` dead branches before merge.
## 3. Protocol (Cap: 1 Round)
- **Probe-First**: Ban "LGTM"/prose. `[DISPUTE:<ID>|f#L]` needs failing `C'` (else drop). Non-runnable sec/taint/leak/race uses `[DISPUTE:static|<ID>|f#L]` (`[S:f#L]`+violated `INVARIANT`/CWE) -> `Lead`.
- **Receipt (`<=80t`)**: `[CLEAN:<ID>|cmd_alias|exit=0]` requires executed probe/mutant *distinct* from `C` (read-only Breakers emit `C'` for `Lead`).
- **Patch & Runtime Arbitration**: Valid failing `C'` honoring `INVARIANT` -> Builder patches (`C+C'` `exit 0`, `[ADOPTED:<ID>]`). `[REFUTED:<ID>]` ONLY on syntax/invariant breach -> `Lead` runs check (**`exit 0` arbitrates**).
## 4. Virtual Debate Fallback
- Ban post-hoc "blinded" roleplay in 1 context: (a) stateless CLI/API -> 1-turn read-only (`no-recursion`) zero-history call on `C_<ID>.txt`+`<ID>.diff`; (b) single-thread -> `[LEAD:pin+INVARIANT+C] -> [HOSTILE SPEC:falsifying C' pre-code] -> [BUILDER:patch->GREEN(C+C')] -> [POST-DIFF:7V/taint/lint+mutant]`.
