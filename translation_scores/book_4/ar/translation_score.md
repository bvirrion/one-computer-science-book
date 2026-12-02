# Translation score: One Computer Science Book 4, Arabic (`ar`)

| Field | Value |
|-------|--------|
| **Book** | One Computer Science Book 4, University Year 2 (`bachelor-2`) |
| **Language** | Arabic (`ar`), Modern Standard Arabic, right to left |
| **Overall score** | **88 / 100**, sampled: 20 passages (seed 1), not read in full |
| **Ship status** | **Pilot tier**: gates green; not read sentence by sentence; figure lint: 3 flags, all checked on the page (two arrow labels of the system-call figure cross the dashed user/kernel line, inline code touching an Arabic word, the RTT update rules in a method box) |
| **Date** | 2026-12-01 |
| **Model** | `claude-haiku-5-5` (Haiku 5.5), pilot method: one headless call per section, 519 calls (translation, retries, repairs); glossary and coordinator `claude-opus-5-5` (Opus 5.5), one coordinator for the whole multi-language run of both series, no subagents |
| **Canon** | English "verified and read" (fresh Opus reader, 2026-11-21); not re-verified here. |
| **Tokens** | 519 calls, **$6.94 at list price**. Coordinator: shared, see `../one-economics-book/sources/TRANSLATION_BOOKS_1-5_ML.md` |
| **Scope** | course + solutions of University Year 2; glossary `sources/GLOSSARY_BOOK_4_AR.md` |

## Verdict

Clear Modern Standard Arabic for second-year university readers. Code stays English: listings, outputs, inline code
and program data in figures (string buffers holding Brenmoor street names, the keys of the red-black tree, C++ class
names, Rust's `ptr`/`len`/`cap`, `vtable`/`vptr`, `Nil`, control signals, TCP state names, the names in the
quicksort and Bloom-filter figures). The glossary keeps *lvalue*, *rvalue*, *trait*, *inode*, *newtype*, *vtable* and
*concept* in Latin script; *arity* is *الأريّة*. Paper titles (Dijkstra's EWD notes) and tool names stay Latin.

## Build and gates

- `build/one_computer_science_book_4_university_year_2_ar.pdf`: 605 pp (English 646). Errors 0, undefined 0,
  overfull 0, missing characters 0. TeX Live 2026.
- `tools/check_translation.sh bachelor-2 ar`: PASSED (code twin 0 differ).
- `pdfsweep.py` (reference: `fr`): 4 English word types, all from the two Dijkstra titles and the TLS message
  *CertificateVerify*.

## Defects found and fixed, by class

| Class | Count | Example |
|---|---:|---|
| Program data translated in figures | 51 lines | street names in a C++ string buffer (*Mill Lane* → *ميل لين*), Rust's *len 11* → *الطول 11*, TCP states (*LISTEN* → *الاستماع*), *Ada/Ben/Cy* → *آدا/بن/سي* |
| Arabic in typewriter nodes (missing glyphs) | 146 glyphs | `{\rmfamily …}` in 4 chapters; the forest of names restored to English |
| `\code{ε}` printed nothing (lmtt has no ε) | 4 | `\code` maps ε to `$\varepsilon$` under LuaTeX (`styles/onecs.sty`), which also fixes Hindi |
| Broken group | 2 | `\babelsublr{Lighthouse Café` lost its closing brace |
| English left in prose | 33 | *laptop* (12), *bytes* (6), *الترتيب الtopological*, *modulo 5*, *grandchild}ren*, a stray `...` line |
| Latin punctuation after Arabic | 6 | `\code{f(arg)};` → `؛` |
| Overfull figure | 1 | the eight-puzzle chart with an outer Arabic legend, 5 pt too wide |
| Rejected sections hand-finished | 2 | an iterator-category `\foreach` list left in English; a frame label |

## Not done

- Not read in full; 20 sampled passages, the figure lint and the pdfsweep list.
