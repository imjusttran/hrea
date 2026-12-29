# Multi-Agent Debate Pack
Skip on T0 (`SKILL.md`); wire caps/pointers per `token-budget.md`. Tags: `[DISPUTE]` flaw, `[ADOPTED]` patched, `[REFUTED]` invalid.
## 1. Topology & Blinded Law (Max 3)
- `Lead` (Frontier): 2-hop pin, disjoint `file::sym` locks (max 1 active writer/file; out-of-scope edit=`[DISPUTE]`), frozen `C` + `<scratch>/C_<ID>.txt` (contract+`C_int`+1-hop sigs `<=15L`), `exit 0` arbiter.
- `Builder` (Light mechanical; Frontier stateful/concurrency/sec): locked `file::sym` ONLY, `RED->GREEN(C)`, `<scratch>/<ID>.diff`, 1L receipt.
- `Breaker` (Frontier, **BLINDED** to Builder CoT/logs): read/`inherit` workspace; reads repo/`C`+`C_<ID>.txt`+`<ID>.diff` ONLY; attacks logic/7V/sec/invariants.
- **Skip/Escalate**: Skip LLM `Breaker` ONLY on AST-preserving slices covered by total `C`. Escalate Light `Builder`->Frontier (policy permitting) after 1 valid `[DISPUTE]` or 2 post-preflight fails.
## 2. Blackboard (`<scratch>/board.tsv`)
- 1 row/task, disjoint `file::sym` locks: `ID|ORD|ROLE|LOCK|INVARIANT|VERIFY_CMD|BUDGET|STATUS`. Drop `[X]` dead branches before `Lead` merge.
## 3. Adversarial Protocol (Cap: 1 Round)
- **Executable-Probe-First**: Ban "LGTM"/prose. Reproducible `[DISPUTE:<ID>|f#L]` MUST include failing `C'` (else auto-drop). Non-runnable sec/taint/leak/race uses `[DISPUTE:static|<ID>|f#L]` (`[S:f#L]`+violated `INVARIANT`/CWE) -> `Lead`.
- **Breaker Receipt (`<=80t`)**: `[CLEAN:<ID>|cmd_alias|exit=0]` requires executed adversarial probe/mutant *distinct* from `C` (read-only Breakers emit `C'` for `Lead`).
- **Direct Patch & Runtime Arbitration**: Valid failing `C'` honoring `INVARIANT` -> Builder patches (`C+C'` `exit 0`, `[ADOPTED:<ID>]`). `[REFUTED:<ID>]` ONLY on `C'` syntax/invariant violation -> `Lead` runs discriminating check (**Runtime `exit 0` arbitrates**).
## 4. Virtual Debate Fallback
- Ban post-hoc "blinded" roleplay in 1 context: (a) stateless CLI/API -> single-turn read-only (`no-recursion`) zero-history call on `C_<ID>.txt`+`<ID>.diff` ONLY; (b) single-thread -> **Pre-Implementation Adversarial Spec**: `[LEAD:pin+INVARIANT+C] -> [HOSTILE SPEC:falsifying C' BEFORE coding] -> [BUILDER:patch->GREEN(C+C')] -> [POST-DIFF:7V/taint/lint+mutant]`.
