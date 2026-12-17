# Epistemic Guard Pack (Causal Debugging & Anti-Hallucination)

## 1. Backward Causal Abduction
- Never trace forward aimlessly from entrypoints (`main -> router -> service -> db`).
- Start at observed failure or goal `G` and step backward strictly through necessary preconditions: `G <= P_k <= ... <= P_0 <= Root R`.
- Inspect ONLY nodes capable of producing `G`.

## 2. Tri-Hypothesis Falsification Duel
Before writing any fix for a non-trivial defect, pit 3 competing hypotheses:
- `H1` **Base-Rate Local**: typo, off-by-one, stale config, missing null guard, wrong default.
- `H2` **Deep Edge/State**: algorithm flaw, encoding/UTF-8, IEEE-754 float drift, async race.
- `H3` **Contract/Interface**: schema drift, input aliasing, caller/callee mismatch, version skew.
Design 1 discriminating probe `P` that partitions `{H1, H2, H3}`. Prune falsified hypotheses `[X]` immediately; never force evidence to fit a favorite hypothesis.

## 3. Four Causal Gates
Assert `X -> Y` (`X` causes `Y`) ONLY if ALL 4 hold:
1. **Temporal Precedence**: `T(X) < T(Y)`.
2. **Verified Path**: Direct AST/data/control path verified via `[S:f#L]`.
3. **Confounder Control**: Alternative cause `Z` ruled out by probe.
4. **Counterfactual Reversibility**: Reverting/fixing `X` removes `Y` (`RED -> GREEN`).
Separate *necessary* from *sufficient* conditions; never equate correlation with causation.

## 4. Hallucination Kill-Switch & Grounding Precedence
- **Source Authority Hierarchy**:
  `1. Session Runtime exit 0` > `2. Local AST / Source` > `3. Pinned Spec (Entity@Ver)` > `4. Curated Docs` > `5. LLM Memory [U]`
- **Zero-Fabrication Law**: Never invent APIs, CLI flags, package versions, CVEs, commit hashes, or file line numbers. Verify symbol existence via `rg`/AST or `--help` before citing.
- **Circular Citation Collapse**: `K` blog posts or wrappers repeating 1 upstream source count as 1 source; verify against primary source/runtime.
- **Unknowns**: Mark unverified memory `[U]` and attach a 1-line Minimal Viable Verification Action (MVVA) before acting.

## 5. Reasoning Self-Correction & Anti-Sycophancy
- **Premise Audit**: Whenever runtime output contradicts your prediction, halt patching and re-check the hidden premise (`[A!]`) you relied on.
- **Same-Signature Circuit Breaker**: If `tool + error_code + file:line` repeats (`[SAME-SIG]`), run `git restore <f>`, increment hypothesis counter `k` (cap `k=2`), and switch hypothesis. Never repeat the same failing edit.
- **Anti-Sycophancy**: If user premise or peer agent claim fails an AST/runtime check, reject politely with `[X]` + 1-line falsifying proof.
