# Translation score: One Computer Science Book 2, Simplified Chinese (`zh`)

| Field | Value |
|-------|--------|
| **Book** | One Computer Science Book 2, grades 10–12 (`grade-10`, `grade-11`, `grade-12`) |
| **Language** | Simplified Chinese (`zh`), mainland textbook register |
| **Overall score** | **88 / 100**, sampled: 21 passages (7 per year, seed 1), not read in full |
| **Ship status** | **Pilot tier**: gates green; not read sentence by sentence; figure lint clean (546 figures) |
| **Date** | 2026-12-01 |
| **Model** | `claude-haiku-5-5` (Haiku 5.5), pilot method: one headless call per section, 568 calls (translation, retries over five passes, repairs); glossary and coordinator `claude-opus-5-5` (Opus 5.5), one coordinator for the whole multi-language run of both series, no subagents |
| **Canon** | English "verified and read" (fresh Opus reader, 2026-11-21); not re-verified here. |
| **Tokens** | 568 calls, **$4.39 at list price** (grade 10 $1.36, grade 11 $1.31, grade 12 $1.72). Coordinator: shared, see `../one-economics-book/sources/TRANSLATION_BOOKS_1-5_ML.md` |
| **Scope** | course + solutions of grades 10–12; glossaries `sources/GLOSSARY_BOOK_2_ZH.md` |

## Verdict

Plain, correct school Chinese (规约, 推导式, 嵌入式系统, 停机问题). Code stays English: listings, outputs, `\code`, file
names, SQL columns, class labels of program data (“packet”), and the characters' names, which the programs print.

## Build and gates

- `build/one_computer_science_book_2_high_school_zh.pdf`: 497 pp (English 523). Errors 0, undefined 0, overfull 0,
  missing characters 0. XeLaTeX, TeX Live 2026, Fandol fonts, pinyin index.
- `tools/check_translation.sh grade-1{0,1,2} zh`: PASSED; term links `--check` clean; `gates.sh` OK.
- `pdfsweep.py` (reference: `fr`): nothing left once the photo credit was translated.

## Defects found and fixed

| Class | Count | Example |
|---|---:|---|
| Dash sweep inside code | 4 | `\code{-rw-r-----}` printed `-rw-r——--`; `zh_sweeps.py` now skips `\code`/`\texttt` |
| Full-width punctuation inside code | 3 | `\code{\{[（}`, `books_between(conn，1950, 1951)`; `PROTECT` now handles escaped braces |
| Math function name translated | 1 | `\mathrm{最优}` printed nothing in Latin Modern; back to `\mathrm{best}` |
| English left | 5 | figure labels of the documentation-page figure (g11 ch. 9); *bits*; a photo credit |
| Ambiguous term | 1 | 对数 ("logarithm") for "number of pairs" → 数对的个数 |
| Untranslated solution title | 1 | g11 solutions ch. 2 |

## Not done

- Not read in full; 21 sampled passages, the figure lint and the pdfsweep list.
