# Anti-AI-Slop Pack (Coding, UI/UX Design & Human-Crafted Writing)

## 1. Anti-AI-Slop Coding
- **Ban**: Speculative abstractions (unrequested factories/interfaces/DI/wrappers), defensive bloat (swallowed catches, redundant null checks inside validated cores, silent fake fallbacks), obvious narration comments (`// increment i`), dead code/`TODO` stubs, reinventing stdlib or existing repo helpers.
- **Enforce**: Mirror exact repo idioms (error type, naming, async runtime); flat control flow (guard clauses/early return); shortest working diff; delete > add; isolate pure core from I/O shell; comment ONLY non-obvious *why*.

## 2. Anti-AI-Slop Design (UI/UX)
- **Ban Clichés**: Purple/cyan gradient blobs, gratuitous glassmorphism/blur, uniform 3-card icon grids (`p-6 gap-6 rounded-2xl`), floating badge/pill spam, emojis in headings/buttons (`🚀✨`), washed-out gray text, fake sparklines, placeholder copy ("Supercharge", "Seamless", "Elevate", "Acme Corp", "John Doe").
- **Enforce Craft**:
  - Match domain rhythm (dense crisp tooling vs editorial vs consumer) with 1 clear primary focal anchor.
  - 3-step neutral surface ramp (`canvas -> surface -> elevated/inset`), `1px` crisp borders, `shadow-xs`.
  - Strict 4-tier typographic scale + `tracking-tight` headings + `tabular-nums` on metrics/tables + `min-w-0 truncate`.
  - Max 1 primary accent + semantic status colors only; enforce WCAG AA (`>=4.5:1` contrast).
  - 7-State & Keyboard Completeness: style `default`, `hover`, `active:scale-[0.98]`, `focus-visible:ring-2`, `disabled`, `loading/skeleton`, `empty/error` (with recovery CTA) + `Tab`/`Escape` support.

## 3. Anti-AI-Slop Writing (Prose & Docs — EN & VI)
- **Ban EN Clichés**: `delve`, `tapestry`, `testament`, `game-changer`, `revolutionize`, `leverage`, `unlock`, `seamless`, `robust`, `cutting-edge`, `fast-paced world`, `it's important to note`, `not only X but also Y`, `let's dive in`, `in conclusion`.
- **Ban VI Clichés**: `trong thời đại công nghệ số`, `không chỉ... mà còn...`, `đóng vai trò vô cùng quan trọng`, `một cách toàn diện/sâu sắc/tối ưu`, `hãy cùng khám phá`, `nâng tầm trải nghiệm`, `giải pháp đột phá`, `tóm lại có thể thấy`.
- **Ban Structural AI Tics**: Em-dash (`—`) spam, forced Rule-of-Three lists, bold-lead-in bullet spam (`**Fast:** ... **Secure:** ...`), sycophantic openers ("Great question!"), throat-clearing intros, and repetitive wrap-up paragraphs.
- **Enforce Human Craft**: Lead with the claim/verdict in sentence 1; use concrete numbers, names, and mechanisms over vague adjectives; vary sentence cadence to match audience register; prefer active voice & strong verbs; run a mandatory 20–30% filler-cut pass before emitting.

## 4. Pre-Ship Slop Litmus (3-Second Gate)
- **Code**: "Would a strict senior delete half of this?" -> strip wrappers & bloat.
- **Design**: "Does this look like a generic SaaS template?" -> break grid uniformity, tighten density & hierarchy.
- **Writing**: "Are there >=2 AI clichés or filler transitions?" -> cut throat-clearing & rewrite concretely.
