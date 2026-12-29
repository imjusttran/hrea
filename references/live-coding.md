# Live Coding Pack
## 1. Tiered 5-Stage Loop
- **T0**: Skip on T0 (`SKILL.md` Fast-Path; bugfix still requires pre-patch fail).
1. **Pin+RED (T1/T2)**: 1 probe (Hop-1 callers, `[L-2,L+18]`, error idiom); freeze `C`; unpatched MUST exit non-zero `[RED]`.
2. **DAG-Patch+GREEN**: `YAGNI->Reuse->Stdlib->Guard->Delete>Add`, bottom-up (`Types->Core->Adapters->Callers->Tests`), preflight/layer -> `C` `exit 0` `[GREEN]`.
3. **7V+Mutation**: 7V Audit + Mutation Gate (`T2`, or `T1` state/I/O/sec/concurrency); add `C'`; fix `[BUG:v]` -> `C+C'` green (cap 2).
4-5. **Polish->Lock**: `git diff -U0` strip dead code/logs/drift (complexity <=12); fail-fast (`&&` POSIX / `-not $? -or $LASTEXITCODE` PS5.1) `preflight; C; C'; <neighbor_tests>` -> `SKILL.md` Lock-Gate `[GATE]` -> `[LOCKED:GREEN]` + 0 temp/scratch leaks in `git status --porcelain`.
## 2. Blind-Oracle Guard & Pre-Flight
- **Blind-Oracle Guard**: Unpatched `C` exits `0` = blind; rewrite once to fail on defect; 2nd `0` -> `[X]` abort & re-pin.
- **Free Static Pre-Flight** (0 `k`): Syntax/type/lint check (`tsc`/`py_compile`/`ruff`/`cargo check`/`go vet`/`gcc -fsyntax-only`) before runtime tests.
## 3. State-Delta & Cross-OS Hygiene
- **Pure-Core Isolation**: Isolate math/parsing/rules (0 I/O, 0 globals) for instant 1-line asserts.
- **Embodied State-Delta (`dS`)**: Verify post-state (file/hash, port, DB read/rollback or `[U:db]`, HTTP, DOM + 0 console errors) + round-trip (`NaN/null/BigInt/Date/TZ/-0/UTF-8`).
- **Cross-OS/Anti-Flake**: `try-finally` close (no `trap`); ban `sleep()` & fixed ports (`:0`, no TOCTOU); `mkdtemp`, deadline polls, OS-safe paths. Stress Vector-3 (`-race`/TSAN or `3x`/`10x` if `<2s`).
## 4. 7-Vector Defect Audit & Mutation Gate
1. `Bound`: `empty,1,0,-1,n-1,n,n+1,MAX_INT`, dup keys.
2. `Null/UTF8/Num`: `null/NaN`, `""`, graphemes, float/TZ drift.
3. `Async/Race`: missing `await`, lock across `await`, missing timeout/`AbortSignal`/`context`.
4. `Perf/Leak`: hidden `O(N^2)`, N+1 I/O, unclosed handles.
5. `Security Taint` (`Source->Sink`): CWE-89/78/22/79/918/502 (param SQL, `shell=False`, `.resolve().is_relative_to(base)`, escape/CSP, SSRF private-IP block, safe deser).
6. `Atomicity`: swallowed `catch`, lost cause, partial write sans tx.
7. `Blast-Radius`: mutated caller arg, broken Hop-1 contract.
- **Executed Mutation Gate (`T2`, `T1` state/I/O/sec/concurrency; exempt `T0`)**: Flip `1` (`T1`) or `2-3` batched (`T2`) `boundary/guard/effect` mutants; `C+C'` must turn `[RED]`; revert via pre-mutation snapshot (never blindly `git checkout`/`restore` a dirty tree); survivor -> harden `C'` unless `equiv`.
