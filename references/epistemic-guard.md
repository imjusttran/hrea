# Epistemic Guard Pack (T1/T2)
## 1. Abduction & Falsification
- **Backward Causal Abduction**: Step back from failure/goal `G` through necessary preconditions (`G<=P_k<=...<=R`); inspect ONLY nodes able to cause `G`.
- **Falsification Duel** (before patching):
  - `H0` Env/Oracle: stale build, wrong binary/venv, cache drift, buggy test/spec mismatch.
  - `H1` Local: typo, off-by-one, wrong default, missing null guard.
  - `H2` Edge/State: delimiter/empty/rounding/Unicode/type-loss, IEEE-754 drift, async race.
  - `H3` Contract: schema drift, aliasing, caller/callee mismatch, version skew.
- **Decisive Probe**: If cause unclear, declare `P(cmd) => O1:[X]{Hi} | O2:[X]{Hj}` (concrete predicates; no catch-all `else`; tool error=`[U]`; 1 pass cannot `[X]` race `H2`).
- **Four Causal Gates**: `X->Y` iff `T(X)<T(Y)`, AST path `[S:f#L]`, alternative `Z` ruled out, and fix/revert flips `RED->GREEN`.
## 2. Hallucination Kill-Switch & Grounding
- **Precedence**: `1. Runtime exit 0 > 2. Local AST/Source > 3. Pinned Spec@Ver > 4. Curated Docs > 5. Memory [U]`.
- **Zero-Fabrication**: Verify APIs/flags/versions/CVEs/hashes/lines via `rg`/AST/`--help`. `K` mirrors = 1 source. Unverified memory -> `[U]` + 1L MVVA.
- **Propagation & Version Gate**: Chains take lowest tag (`[S]+[A!]->[A!]`, `[U]->[U]`; `<=2` unanchored `[I]` hops). Edits invalidate `[S:f#L]` at/below changed lines. External docs require matching `major.minor` (exempt stdlib; fallback local AST/probe `[S]`).
## 3. Self-Correction & Anti-Sycophancy
- Contradicted output -> check `[A!]`. Repeated `[SAME-SIG]` (`tool+code+f:L`) -> rollback (`pre.diff` or clean `git restore <f>`), `k++` (cap `2`), switch `Hi`.
- Quarantine factual/causal `[E]` as `[A!]` (keep user specs). Never retract verified `[S]`/`[X]` without new evidence (restate once, else `[U]`); only untested prod/env `H0` pushback downgrades to local-only + probe.
