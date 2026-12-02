# Translation score: One Computer Science Book 5, Arabic (`ar`)

| Field | Value |
|-------|--------|
| **Book** | One Computer Science Book 5, University Year 3 (`bachelor-3`) |
| **Language** | Arabic (`ar`), Modern Standard Arabic, right to left |
| **Overall score** | **88 / 100**, sampled: 20 passages (seed 1), not read in full |
| **Ship status** | **Pilot tier**: gates green; not read sentence by sentence; figure lint: 2 flags, both checked on the page (the SSA dominance-frontier note, the Sv32 address split) |
| **Date** | 2026-12-01 |
| **Model** | `claude-haiku-5-5` (Haiku 5.5), pilot method: one headless call per section, 486 calls (translation, retries, repairs); glossary and coordinator `claude-opus-5-5` (Opus 5.5), one coordinator for the whole multi-language run of both series, no subagents |
| **Canon** | English "verified and read" (fresh Opus reader, 2026-11-21); not re-verified here. The English build already warns four times "\textasciicircum invalid in math mode" (chapter 2 and its solutions); kept as in English. |
| **Tokens** | 486 calls, **$6.59 at list price**. Coordinator: shared, see `../one-economics-book/sources/TRANSLATION_BOOKS_1-5_ML.md` |
| **Scope** | course + solutions of University Year 3; glossary `sources/GLOSSARY_BOOK_5_AR.md` |

## Verdict

Clear Modern Standard Arabic for third-year university readers. Code stays English: listings, outputs, inline code
and program data in figures (the Moor syntax tree, three-address code and its control-flow graphs, the AES round
steps, TLS handshake messages, the UML classes of the loan service). Paper titles, journal names and tool names stay
Latin; the invented language Moor and the towns Kelsford and Wenmouth stay Latin.

## Build and gates

- `build/one_computer_science_book_5_university_year_3_ar.pdf`: 537 pp (English 583). Errors 0, undefined 0,
  overfull 0, missing characters 0. TeX Live 2026.
- `tools/check_translation.sh bachelor-3 ar`: PASSED (code twin 0 differ).
- `pdfsweep.py` (reference: `fr`): 2 English word types, both inside Latin paper titles and the term *bit-blaster*.

## Defects found and fixed, by class

| Class | Count | Example |
|---|---:|---|
| Bare `^` in Arabic prose | 3 | «علامة ^» stopped the build (Missing $): now `\textasciicircum{}` |
| Program data translated in figures | 38 lines | `goto L3` → «انتقل إلى L3», AES *SubBytes* → «سب بايتس», class *LoanService* → «لوان سيرفيس», *memtable* → «ممتابل» |
| Arabic in typewriter nodes (missing glyphs) | 200 glyphs | `\rmfamily` inside the Arabic run, or English restored where French keeps code |
| Units and terms left in English | 75 | *bytes*/*bits* (64), *الترتيب الtopological* (8), *modulo*, *laptop*, *page LSN*, *3-colouring* |
| Overfull | 2 | a join-cost chart with an outer Arabic legend; a long test name after a sum |
| Rejected sections hand-finished | 6 | phase names of the compiler left in English, a lost opening sentence, 27 stray braces in a parse tree, a doubled `\end{proof}` |

## Not done

- Not read in full; 20 sampled passages, the figure lint and the pdfsweep list.
