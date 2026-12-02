# Translation score: One Computer Science Book 5, Hindi (`hi`)

| Field | Value |
|-------|--------|
| **Book** | One Computer Science Book 5, University Year 3 (`bachelor-3`) |
| **Language** | Hindi (`hi`) |
| **Overall score** | **88 / 100**, sampled: 20 passages (seed 1), not read in full |
| **Ship status** | **Pilot tier**: gates green; not read sentence by sentence; figure lint: 1 flag, false (a two-line label) |
| **Date** | 2026-11-30 |
| **Model** | `claude-haiku-5-5` (Haiku 5.5), pilot method: one headless call per section, 610 calls (translation, five retry passes, repairs, twin fixes); glossary and coordinator `claude-opus-5-5` (Opus 5.5), one coordinator for the whole multi-language run of both series, no subagents |
| **Canon** | English "verified and read" (fresh Opus reader, 2026-11-21); not re-verified here. |
| **Tokens** | 610 calls, **$7.69 at list price**. Coordinator: shared, see `../one-economics-book/sources/TRANSLATION_BOOKS_1-5_ML.md` |
| **Scope** | 64 files (course + solutions); glossary `sources/GLOSSARY_BOOK_5_HI.md`; term config `tools/term_config/book5_hi.py` |
| **Code** | Listings, outputs and program data in figures (RISC-V instructions, AST and three-address nodes, `fn even`, `n: int`, `return true`) are the English tested values, byte for byte; captions, prose and labels are Hindi (labels in a monospace style are set in the normal font) |

## Verdict

Formal university Hindi with the usual loanwords (*रिड्यूस*, *शिफ़्ट*, *कैनरी*, *इनोड* kept as `inode`), Sanskrit-derived
mathematics (*अनिर्णीय*, *आगमन*, *न्यूनीकरण*), Indian large numbers where the English gives a round figure (*8 करोड़* for
80 million). The 20 sampled passages carry the English sense with math and code; one exercise was reworded (ch. 17, the
reduction from independent set). Thirteen sections were still rejected after five passes, mostly because Hindi word order
moves math and code names inside a sentence; they were checked line by line and accepted.

## Build and gates

- `build/one_computer_science_book_5_university_year_3_hi.pdf`: 572 pp (English 583). Errors 0, undefined 0, overfull 0, missing characters 0. TeX Live 2026.
- `tools/check_translation.sh bachelor-3 hi`: PASSED. The code twin now compares `\texttt` and math spans as multisets
  per file (listings, outputs, dated boxes and drills stay ordered): 7 files have spans reordered only.
- `pdfsweep.py` (reference: `fr`): 3 English word types, each once (a museum credit, a grammar's ``unmatched`` statements, and the preface gloss, removed).

## Defects found and fixed, by class

| Class | Count | Example |
|---|---:|---|
| Program data translated in monospace figures | 4 figures, 178 glyphs | *ली t0, 60 मुल …* for `li t0, 60 mul …`, *फ़ंक्शन even*, *n: पूर्णांक*, *सत्य लौटाओ*, *कॉल fib*: back to English |
| Prose labels in a monospace style | 14 | stage names, scope labels, *सहेजा गया ra*: kept Hindi, set `\normalfont` |
| Math or code names added or dropped | 4 | a repeated `$m$` (ch. 28, twice), an added `$b$` (ch. 8), a dropped second `\code{odd}` (ch. 4) |
| `\item` markers dropped in an enumerate | 24 | ch. 24 weekend problem |
| English words left in prose | ~55 | *bytes* (31), *serialisable* (14), *laptop*, *flush*, *operand*, *trait*, *three-address*, *accepts rule 0* |
| Glyph missing in the Devanagari font | 3 | `\textvisiblespace` set in the monospace font |
| Stray `=` before a display; Markdown backticks | 1; 2 | solutions ch. 10; ch. 7, ch. 24 |
| Long lines | 7 | six `\sloppy` paragraphs, one `\newline` before a path in the image credits |

## Not done

- Not read in full; 20 sampled passages, the figure lint and the pdfsweep list.
