# Multi-Agent Debate Pack (Adversarial & Token-Optimal)

## 1. Topology & Blinded Debate Law (Max 3 Agents)
- `Lead` (Frontier model): Runs 2-hop pin, splits bottom-up DAG into disjoint `LOCK` line ranges on `board.tsv`, writes frozen `C`, arbitrates deadlocks via executable probes.
- `Builder` (Light/Mid model; Frontier for core algo): Implements locked slice ONLY, runs `RED -> GREEN(C)`, writes patch to `<scratch>/<ID>.diff`, replies with 1-line DSP receipt.
- `Breaker` (Frontier model, **BLINDED**): Receives ONLY `LOCK` range + `INVARIANT` + diff pointer (`<scratch>/<ID>.diff`). NEVER receives `Builder`'s reasoning/CoT (prevents anchoring and sycophancy). Attacks logic, hallucinations, 7V edge cases, and simulator invariants.

## 2. Shared Blackboard (`<scratch>/board.tsv`)
One line per task; active builders MUST hold disjoint `LOCK` ranges:
```tsv
ID	ORD	ROLE	LOCK	INVARIANT	VERIFY_CMD	BUDGET	STATUS
T1	1	BUILDER	core.py#L10-38	Pure step+conservation	python -m pytest -q tests/test_core.py	1200tok	GREEN
T2	2	BREAKER	core.py#L10-38	7V+chaos seed=42	python -m pytest -q tests/test_sim.py	900tok	DISPUTE
```

## 3. Structured Adversarial Protocol (Cap: 2 Rounds)
- **Ban Empty Agreement**: "LGTM", "Looks good", and prose praise are forbidden.
- **Breaker Output (<=80 tokens)**:
  - Defect found: `[DISPUTE:<ID>|f#L] <Claim> -> <Falsifying Input/Probe> -> [ALT:<minimal diff or C'>]`
  - No defect after 7V + sim check: `[CLEAN:<ID>|7V+SIM]`
- **Builder Rebuttal (<=60 tokens)**:
  - Accept & patch: `[ADOPTED:<ID>]` + run `C && C'` -> `exit 0`.
  - Reject with proof: `[REFUTED:<ID>]` + 1-line command showing `exit 0` under Breaker's exact counterexample.
- **Runtime Arbitration**: If round 1 ends in deadlock (`[DISPUTE]` vs `[REFUTED]`), `Lead` executes a single discriminating test or micro-simulator run. **Runtime `exit 0` arbitrates; rhetoric never wins.**

## 4. Subagent Token Discipline
- Pass pointers (`f#L10-38`, `<scratch>/T1.diff`), never full files or transcript dumps.
- Brief <=60 tokens (`ROLE|LOCK|GOAL|INVARIANT|CMD|CAP`); Receipt <=30 tokens (`OK|T1|d=+8/-3|exit=0|T1.diff`).
- Drop `[X]` dead branches before merging back to `Lead`.

## 5. Virtual Debate Fallback (Single-Thread / DeepSeek CLI)
When native subagent spawning is unavailable, execute strict context-isolated passes in sequence:
`[LEAD: pin+DAG+C] -> [BUILDER: patch+GREEN] -> [BREAKER (blinded to Builder CoT; hostile 7V+sim)] -> [ARBITER: run C+C' -> LOCKED:GREEN]`
