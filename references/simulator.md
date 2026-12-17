# Deterministic Simulator Pack (Dry-Run, Chaos & Invariants)

## 1. Trigger Conditions
Load before coding or locking when task involves:
- State machines, workflows, retries, or distributed/async protocols.
- Concurrency, locking, queues, caches, or race-prone scheduling.
- Financial, mathematical, physics, or scoring/ranking algorithms.
- Performance/scaling risk or external systems that are unsafe/unavailable to hit live.

## 2. Deterministic Micro-Simulator Architecture
- **Pure Transition Kernel**: Separate simulation logic into `step(state, event, rng, clock) -> (next_state, effects)` with ZERO wall-clock calls, ZERO global RNG, and ZERO real network/disk I/O.
- **Pinned Replayability**: Inject explicit seed (`[SIM:seed=42]`) and virtual monotonic clock `t`. Every failure MUST print `(seed, step_idx, event_seq)` so any agent can reproduce it in 1 command.

## 3. Four Simulation Modes
1. **Differential Oracle & Shrinking**:
   - Pit simple slow `ReferenceModel(x)` (trusted spec) against optimized `Impl(x)` across `N=200..2000` randomized + edge-biased inputs.
   - On first mismatch, shrink failing input/event sequence to minimal counterexample and promote it to permanent test `C'`.
2. **Adversarial Fault-Injection (Chaos)**:
   - Deterministically inject: message drop, duplicate delivery, out-of-order arrival, timeout, clock skew (`-delta/+delta`), crash-mid-write, and queue backpressure/full.
3. **Invariant & Conservation-Law Monitor**:
   - Assert after EVERY simulation step: conservation (sum of balances/items), idempotency of retries, monotonic IDs/timestamps, bounded queue/memory, and absence of deadlock/livelock within `max_steps`.
4. **Empirical Scaling & Numerical Stability**:
   - Run workload at `N`, `10N`, `100N` and measure elapsed time/allocations to catch hidden `O(N^2)` blowups before shipping.
   - Sweep boundary numbers (`0, -0, NaN, Inf, 1e-12, 1e12, MAX_INT`) to expose precision loss, rounding drift, or integer overflow.

## 4. Reality-Gap Calibration
- Tag every simulation assumption explicitly as `[SIM:assumed:<detail>]` (e.g., `[SIM:assumed:FIFO_channel]`).
- Never treat `[SIM:seed]` alone as end-to-end proof when real I/O differs from model: pair simulation pass with at least 1 embodied check `[S:real]` at the integration boundary (serializer, DB constraint, socket/CLI).
- Keep simulator scripts ephemeral or under `tests/sim_*` as clean zero-fixture checks; clean up temp scratch artifacts.
