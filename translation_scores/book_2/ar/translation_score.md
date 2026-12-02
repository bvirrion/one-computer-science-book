# Translation score: One Computer Science Book 2, Arabic (`ar`)

| Field | Value |
|-------|--------|
| **Book** | One Computer Science Book 2, grades 10–12 (`grade-10`, `grade-11`, `grade-12`) |
| **Language** | Arabic (`ar`), Modern Standard Arabic, right to left |
| **Overall score** | **88 / 100**, sampled: 20 passages (seed 1; 7 per year, 6 in grade 12), not read in full |
| **Ship status** | **Pilot tier**: gates green; not read sentence by sentence; figure lint 0 after two fixes (pages 329 and 342 checked on the page) |
| **Date** | 2026-12-01 |
| **Model** | `claude-haiku-5-5` (Haiku 5.5), pilot method: one headless call per section, 459 calls (translation, retries, repairs); glossary and coordinator `claude-opus-5-5` (Opus 5.5), one coordinator for the whole multi-language run of both series, no subagents |
| **Canon** | English "verified and read" (fresh Opus reader, 2026-11-21); not re-verified here. |
| **Tokens** | 459 calls, **$4.09 at list price**. Coordinator: shared, see `../one-economics-book/sources/TRANSLATION_BOOKS_1-5_ML.md` |
| **Scope** | course + solutions of grades 10–12; glossary `sources/GLOSSARY_BOOK_2_AR.md` |

## Verdict

Clear Modern Standard Arabic for readers aged 15 to 18. Code stays English: listings, outputs, inline code, program
data in figures (variable names, a Python function drawn in a box, the generated book titles of the search-tree
figure, CSV headers). Brenmoor's place names stay in Latin script. Paper and journal titles stay in Latin script inside
`\babelsublr`; *postfix* and *invariant* stay Latin as the glossary says. The glossary renders *recursion* as
*التكرار* and *variant* as *متغيّر*, consistently; a reader may prefer *العودية*, which is a glossary choice, not a defect.

## Build and gates

- `build/one_computer_science_book_2_high_school_ar.pdf`: 500 pp (English 523). Errors 0, undefined 0, overfull 0,
  missing characters 0. TeX Live 2026.
- `tools/check_translation.sh <year> ar`: PASSED for grades 10, 11 and 12.
- `pdfsweep.py` (reference: `fr`): 0 English-only word types.

## Defects found and fixed, by class

| Class | Count | Example |
|---|---:|---|
| Program data translated in figures (missing glyphs in lmmono, or a build stop) | 15 lines | variable names *grid/shallow/deep*, `def gcd`, the search tree's book titles (`\\` inside `\foreignlanguage` stopped LuaTeX) |
| `\\` added in a node with no `align` (build stop) | 1 | "built by" label of the route planner |
| Two right-to-left runs split at a source line inside one node (read in the wrong order) | 3 | DBMS box, route-planner M5 note; one more in Economics Year 3 |
| LTR `\mbox` at the start of a legend entry (entry spilled out of the legend frame) | 2 | *Horspool، 4 أحرف* → *خوارزمية Horspool، 4 أحرف* |
| Overfull lines next to long `\code` spans | 11 | `\emergencystretch` 6em in every Arabic entry (2em was not enough: Naskh spaces barely stretch) |
| Paper and journal titles not marked as Latin | ~25 | added to the gate's credit list; two titles split over two `\babelsublr` groups merged |
| English left in prose | 5 | *modulo*, a stray *understands.* line, two web-app figure labels, a caption's *Python* |
| Rejected sections hand-finished | 2 | a recurrence identical to English, a CSV header |
| Term not as the glossary | 2 | *تأكيد الحلقة* → *invariant الحلقة* |

## Not done

- Not read in full; 20 sampled passages, the figure lint and the pdfsweep list.
