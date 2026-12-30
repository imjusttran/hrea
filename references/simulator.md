# Deterministic Simulator Pack (T1/T2)
**Trigger**: State machines, workflows, retries, async/distributed, queues/caches, math/finance/scoring, scaling risk, or offline/unsafe I/O.
## 1. Deterministic Micro-Simulator
- **Pure Kernel**: Isolate `step(state, event, rng, clock) -> (next_state, effects)` (0 wall-clock, 0 global RNG, 0 real I/O).
- **Replayable**: Inject seed (`[SIM:seed=42]`) + virtual monotonic clock `t`; failures MUST print `(seed, step_idx, event_seq)`.
## 2. Modes
1. **Differential/Metamorphic Fuzz**: `ReferenceModel(x)` vs `Impl(x)` over `N=200..2000` edge-biased seeded inputs; sans ref, assert laws (round-trip, idempotence, permutation, monotonicity, conservation, partition-merge) + `>=1` golden anchor. Prefer `hypothesis`/`fast-check`/`proptest`; fuzz async via seeded ready-queue.
2. **Bounded Shrinking**: Shrink first mismatch (`ddmin`/drop-half, `<=100` evals) preserving `same_failure_sig` + precondition -> promote to `C'`.
3. **Fault-Injection**: Inject drop, duplicate, out-of-order, timeout, clock skew (`-delta/+delta`), crash-mid-write, queue full/backpressure.
4. **Invariants**: Per step assert conservation, retry idempotency, monotonic IDs/time, bounded queue/mem, no deadlock/livelock within `max_steps`.
5. **Scaling & Numerics**: Check `N/10N/100N` for `O(N^2)`. Sweep `0,-0.0,subnormals,NaN,Inf,1e-12,1e12,MAX_INT`. Trim zero-lead/trailing coeffs, test `x=0` first; overflow-safe straddle `(f(lo)>0)!=(f(hi)>0)` (not product), Horner/scaling, `isfinite` cap, Newton->bisection fallback (`f'(x)==0`/diverge), ULP-stall stop (`mid==lo|hi`) vs coarse `eps` w/ `atol/rtol`, explicit rounding (half-away-from-zero vs banker's).
## 3. Reality-Gap Calibration
- Tag `[SIM:assumed:<tag>]`; discharge each touched boundary via `[S:real]` (`live-coding.md` Stage 5) or block `[LOCKED:GREEN]` (`[U:<tag>]`+MVVA): `wire/serde`->round-trip (`NaN/TZ/>2^53/UTF-8`); `db/tx`->local DB (isolation/rollback); `fs/os`->`mkdtemp` (atomic rename/Win locks/case); `clock/net`, `ext-api/auth`->socket/deadline/contract.
- Ephemeral/zero-fixture `tests/sim_*`; clean temp scratch.
