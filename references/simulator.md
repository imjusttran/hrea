# Deterministic Simulator Pack
## 1. Trigger
Skip on T0 (`SKILL.md` Silent Pre-Check covers T0 numerics/edges). Load on T1/T2 for state machines, workflows, retries, async/distributed, concurrency/queues/caches, financial/math/scoring, scaling risk, or unsafe/offline external systems.
## 2. Deterministic Micro-Simulator
- **Pure Transition Kernel**: Isolate `step(state, event, rng, clock) -> (next_state, effects)` with 0 wall-clock, 0 global RNG, 0 real I/O.
- **Pinned Replayability**: Inject explicit seed (`[SIM:seed=42]`) + virtual monotonic clock `t`; every failure MUST print `(seed, step_idx, event_seq)` for 1-command repro.
## 3. Simulation Modes
1. **Differential, Metamorphic & Property Fuzzing**: Compare `ReferenceModel(x)` vs `Impl(x)` over `N=200..2000` edge-biased seeded PRNG inputs; sans reference, assert metamorphic laws (round-trip, idempotence, permutation, monotonicity, conservation, partition-merge) + `>=1` golden anchor. Prefer `hypothesis`/`fast-check`/`proptest`; fuzz async via seeded ready-queue.
2. **Bounded Shrinking**: Shrink first mismatch (`ddmin`/drop-half or library, `<=100` evals) holding `same_failure_sig` + `valid_precondition` -> promote minimal repro to `C'`.
3. **Adversarial Fault-Injection**: Deterministically inject drop, duplicate, out-of-order, timeout, clock skew (`-delta/+delta`), crash-mid-write, and queue backpressure/full.
4. **Invariant Monitor**: Assert per step: conservation (balances/items), retry idempotency, monotonic IDs/timestamps, bounded queue/memory, no deadlock/livelock within `max_steps`.
5. **Scaling & Numerical Stability**: Check `N/10N/100N` for `O(N^2)` blowups. Sweep `0, -0.0, subnormals, NaN, Inf, 1e-12, 1e12, MAX_INT`, zero/degenerate leading coeffs. Use overflow-safe sign straddle `(f(lo)>0)!=(f(hi)>0)` (not `f(lo)*f(hi)`), Horner/coeff scaling, `isfinite` bracket cap, Newton->bisection fallback (`f'(x)==0`/divergence), ULP-stall guard (`mid==lo or mid==hi`) with `atol`/`rtol`.
## 4. Reality-Gap Calibration
- Tag `[SIM:assumed:<tag>]`; discharge every touched boundary via `[S:real]` in `live-coding.md` Stage 5 or block `[LOCKED:GREEN]` (`[U:<tag>]` + MVVA): `wire/serde`->round-trip (`NaN/TZ/>2^53/UTF-8`); `db/tx`->local DB (isolation/rollback); `fs/os`->`mkdtemp` (atomic rename/Win locks/case); `clock/net`, `ext-api/auth`->socket/deadline/contract.
- Keep scripts ephemeral or zero-fixture `tests/sim_*`; clean temp scratch.
