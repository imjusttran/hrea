# Epistemic Guard Pack
- **Scope**: Skip abduction/duel on T0 (`SKILL.md` Silent Pre-Check handles T0 spec/numeric edges). On T1/T2, audit hidden spec invariants before patching.
## 1. Abduction & Falsification (T1/T2)
- **Backward Causal Abduction**: From failure/goal `G`, step backward through necessary preconditions (`G<=P_k<=...<=Root R`); inspect ONLY nodes able to cause `G`.
- **Falsification Duel (T1/T2)**: Pit before patching:
  - `H0` Env/Oracle: stale build, wrong binary/venv, env/cache drift, buggy test.
  - `H1` Local: typo, off-by-one, stale config, missing null guard, wrong default.
  - `H2` Edge/State: algorithm flaw, UTF-8, IEEE-754 float drift, async race.
  - `H3` Contract: schema drift, input aliasing, caller/callee mismatch, version skew.
- **Decisive Probe**: If preflight/trace lacks root cause, pre-declare `P(cmd) => O1:[X]{Hi} | O2:[X]{Hj}` (concrete predicates; no catch-all `else`; tool error=`[U]`; 1 pass cannot `[X]` race `H2`).
- **Four Causal Gates**: `X->Y` iff `T(X)<T(Y)`, AST path `[S:f#L]`, alternative `Z` ruled out, and fix/revert flips `RED->GREEN` (correlation != causation).
## 2. Hallucination Kill-Switch & Grounding
- **Precedence**: `1. Runtime exit 0 > 2. Local AST/Source > 3. Pinned Spec (Entity@Ver) > 4. Curated Docs > 5. LLM Memory [U]`.
- **Zero-Fabrication**: Verify APIs/flags/versions/CVEs/hashes/lines via `rg`/AST/`--help`. `K` copies of 1 upstream = 1 source; check primary/runtime. Tag unverified memory `[U]` + 1L MVVA.
- **Chain, Invalidation & Version Gate**: Chains inherit lowest tag (`[S]+[A!]->[A!]`, `[U]->[U]`; <=2 unanchored `[I]` hops). Edits/side-effects invalidate prior `[S:f#L]` at/below changed lines until re-verified. External docs require matching `major.minor` (exempt stdlib; fallback local AST/probe `[S]`).
## 3. Self-Correction & Anti-Sycophancy
- **Premise & Circuit Breaker**: Contradicted output -> halt & check `[A!]`. Repeated `tool+code+file:line` (`[SAME-SIG]`) -> restore `<scratch>/pre.diff` (or `git restore <f>` if clean), `k++` (cap `2`), switch hypothesis.
- **Anti-Sycophancy**: Quarantine factual/causal `[E]` as `[A!]` (keep user specs). Never retract verified `[S]`/`[X]` without evidence (restate once, else `[U]`); ONLY untested prod/env `H0` pushback downgrades to local-only + probe.
