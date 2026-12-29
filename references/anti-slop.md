# Anti-AI-Slop Pack
## 1. Anti-AI-Slop Coding
- **Ban**: Speculative abstractions (unrequested factories/DI/wrappers), defensive bloat (swallowed catches, redundant inner null checks, fake fallbacks), obvious comments, dead/`TODO` stubs, reinventing stdlib/repo helpers, emoji logs, single-use config wrappers, `any`/`@ts-ignore` (use `unknown` + narrowing).
- **Enforce**: Mirror repo idioms; comment ONLY non-obvious *why*.
## 2. Anti-AI-Slop Design
- **Ban**: Purple/cyan blobs, glassmorphism, tinted-circle icon grids, pill spam, dead controls, fake `99+`/placeholder copy ("Supercharge"/"Seamless"/"Acme"), heading/button emojis.
- **Craft & CSS**: Reuse repo tokens first (else 1 domain-fit palette, 1 focal anchor, max 1 accent + status colors); 4-tier type, `tabular-nums`, flex `min-width:0`, `svh`/`dvh`, `:focus-visible`, WCAG AA `>=4.5:1`.
- **States & Check**: Wire `default/hover/active/focus-visible/disabled/loading/empty/error` + `Tab`/`Escape`; verify `375px` overflow & contrast via browser/axe or static + `[U]`.
## 3. Anti-AI-Slop Writing (EN & VI)
- **Ban EN**: `delve`, `tapestry`, `seamless`, `robust`, `leverage`, `not X—it's Y`, participial-tail padding, meta-hedging, em-dash/Rule-of-Three/bold-bullet spam, sycophancy.
- **Ban VI**: `trong thời đại công nghệ số`, `không chỉ... mà còn...`, `đóng vai trò quan trọng`, `một cách toàn diện`, `hãy cùng khám phá`; cap `Bên cạnh đó`/`Ngoài ra` `<=1`/sec; active verb over `việc [V] giúp...`; 1 pronoun register.
- **Craft**: Lead with verdict/claim in sentence 1; concrete numbers/mechanisms; `Zero-Dead-Word Pass` (preserve voice in narrative/brand copy). Strip HREA tags per `SKILL.md` Tag-Scope.
