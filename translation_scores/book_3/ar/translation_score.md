# Translation score: One Computer Science Book 3, Arabic (`ar`)

| Field | Value |
|-------|--------|
| **Book** | One Computer Science Book 3, University Year 1 (`bachelor-1`) |
| **Language** | Arabic (`ar`), Modern Standard Arabic, right to left |
| **Overall score** | **88 / 100**, sampled: 20 passages (seed 1), not read in full |
| **Ship status** | **Pilot tier**: gates green; not read sentence by sentence; figure lint: 3 flags, all checked on the page (inline code touching an Arabic word, a sloped label on its arrow) |
| **Date** | 2026-12-01 |
| **Model** | `claude-haiku-5-5` (Haiku 5.5), pilot method: one headless call per section, 396 calls (translation, retries, repairs); glossary and coordinator `claude-opus-5-5` (Opus 5.5), one coordinator for the whole multi-language run of both series, no subagents |
| **Canon** | English "verified and read" (fresh Opus reader, 2026-11-21); not re-verified here. |
| **Tokens** | 396 calls, **$4.55 at list price**. Coordinator: shared, see `../one-economics-book/sources/TRANSLATION_BOOKS_1-5_ML.md` |
| **Scope** | course + solutions of University Year 1; glossary `sources/GLOSSARY_BOOK_3_AR.md` |

## Verdict

Clear Modern Standard Arabic for first-year university readers. Code stays English: listings, outputs, inline code
(compiler flags such as `-O0` print in the right order, checked glyph by glyph), and program data in figures (C type
names, file names, a commit hash, CSV rows and a merge conflict, hash-table keys, the sorted keys of the balanced
trees, a relational schema). Commit messages, paper titles and Git messages stay Latin. The glossary keeps *glob*,
*introsort*, *invariant* and *switch* in Latin script.

## Build and gates

- `build/one_computer_science_book_3_university_year_1_ar.pdf`: 498 pp (English 523). Errors 0, undefined 0,
  overfull 0, missing characters 0. TeX Live 2026.
- `tools/check_translation.sh bachelor-1 ar`: PASSED.
- `pdfsweep.py` (reference: `fr`): 1 English word type, *named*, from an included code file.

## Defects found and fixed, by class

| Class | Count | Example |
|---|---:|---|
| Program data translated in figures | ~45 lines | C types (*long* → *طويل*), file names (*ratio\_ديمو.c*), hash keys (*the* → *ال*), tree keys (*Mia* → *ميا*, which breaks the alphabetical order the tree shows), a commit hash, CSV rows |
| Arabic in typewriter nodes (missing glyphs) | 82 glyphs | `{\rmfamily …}` in 4 chapters |
| A term glued to the Arabic article | 3 | glossary's *الترتيب الtopological* → *الترتيب الطوبولوجي* (glossary fixed) |
| Python after a joined و, and in captions | 7 (114 more in Books 1–2) | `sw/arwaw.py` now catches *وPython* and `\omcode`/`\omoutput` captions |
| Units left in English | 13 | *16 bytes* → *16 بايت* |
| English left in prose | 3 | a stray English solution line, «7 in» → «7 مُدرَج», *capital letters* lost its noun |
| Rejected sections hand-finished | 2 | the word *loans* turned into code, two tabular headers identical to French |

## Not done

- Not read in full; 20 sampled passages, the figure lint and the pdfsweep list.
