# Live Coding Pack (Execution-Driven 5-Stage Loop)

## 1. 5-Stage Closed Execution Loop
`1. Pin+RED(C) -> 2. DAG-Patch+GREEN(C) -> 3. 7V+Mutation(C') -> 4. Polish -> 5. Lock`
1. **Pin+RED**: 1 probe batch (Hop-1 callers `rg -n -m 10 "\b<sym>\b"`, Hop-0 `[L-2,L+18]`, repo error idiom). Write/freeze executable oracle `C` and run unpatched -> MUST return non-zero `[RED]`.
2. **DAG-Patch+GREEN**: Apply Prevention Ladder (`YAGNI -> Reuse -> Stdlib -> Guard Clause -> Delete>Add`) bottom-up (`Types -> Pure Core -> Adapters -> Callers -> Tests`). Static pre-flight per layer -> run `C` -> `exit 0` `[GREEN]`.
3. **7V+Mutation**: Audit `d1` with 7 Vectors + Mutation Litmus; add adversarial regression `C'`; patch any `[BUG:v]` -> `C && C'` green (cap: 2 loops).
4. **Polish**: `git diff -U0`; strip dead code, debug logs, scope drift; keep cognitive complexity <=12.
5. **Lock**: Run `preflight && C && C' && <neighbor_tests>` -> `exit 0` `[LOCKED:GREEN]` + clean `git status --porcelain`.

## 2. Blind-Oracle Guard & Static Pre-Flight
- **Blind-Oracle Guard**: If unpatched `C` exits `0`, the test is a blind oracle. Rewrite `C` once so it genuinely fails on the target defect; 2nd blind exit `0` -> `[X]` abort & re-pin.
- **Free Static Pre-Flight**: Run syntax/type/lint before runtime tests (does not consume hypothesis budget `k`):
  `tsc --noEmit` | `python -m py_compile` / `ruff check` | `cargo check -q` | `go vet ./...` | `gcc -fsyntax-only`

## 3. Zero-Fixture Asserts & Embodied State-Delta
- **Pure-Core Isolation**: Extract math/parsing/rules into pure functions (0 I/O, 0 global mutation) for instant zero-fixture testing:
  - Python: `python -c "from m import f; assert f(x) == y"`
  - Node: `node -e "const {f}=require('./m'); if(f(x)!==y) process.exit(1)"`
  - Rust/Go: `cargo test <t> -- --exact` | `go test -run ^TestX$ ./...`
- **Embodied State-Delta (`dS = S_post - S_pre`)**: Verify real side effects beyond exit code: file exists + size/hash, bound port listening, DB read-after-write, HTTP status/payload, or DOM node + 0 console errors.
- **Cleanup**: Always remove temp scripts/artifacts via `try-finally` or `trap`.

## 4. 7-Vector Defect Audit & Mutation Litmus
Audit every patch against all 7 vectors:
1. `Bound`: `empty, 1, 0, -1, n-1, n, n+1, MAX_INT`, duplicate keys.
2. `Null/UTF8/Num`: `null/NaN`, `""`, emoji/multi-byte graphemes, float/timezone drift.
3. `Async/Race`: missing `await`, lock held across `await`, missing timeout/cancellation (`AbortSignal`/`context`).
4. `Perf/Leak`: hidden `O(N^2)`, N+1 I/O in loop, unclosed handles/listeners.
5. `Security Taint` (`Source -> Sink`): parameterized SQL (CWE-89), `shell=False` arg arrays (CWE-78), `.resolve().is_relative_to(base)` (CWE-22), escaping/CSP (CWE-79), SSRF private-IP block (CWE-918), safe deserializers (CWE-502).
6. `Atomicity`: swallowed `catch`, lost error cause chain, partial mid-op write without transaction.
7. `Blast-Radius`: mutated caller input arg, changed return/error contract breaking Hop-1 callers.
- **Mutation Litmus**: Mentally or temporarily flip 1 operator/guard (`<` -> `<=`, drop null check). If `C+C'` stays `exit 0`, harden `C'` before locking.
