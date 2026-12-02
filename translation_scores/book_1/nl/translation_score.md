# Translation score: One Computer Science Book 1, Dutch (`nl`)

| Field | Value |
|-------|--------|
| **Book** | One Computer Science Book 1, grades 1–9 and the typing appendix (`grade-1` … `grade-9`, `typing`) |
| **Language** | Dutch (`nl`) |
| **Overall score** | **88 / 100**, sampled: 20 passages (2 from each of the ten years, seed 1), not read in full |
| **Ship status** | **Pilot tier**: gates green; not read sentence by sentence; figure lint on every captioned figure (425), contact sheets spot-read (about a quarter) |
| **Date** | 2026-11-29 |
| **Model** | `claude-haiku-5-5` (Haiku 5.5), pilot method: one headless call per section, 267 calls (translation, retries and repairs); glossary and coordinator `claude-opus-5-5` (Opus 5.5), one coordinator for the whole multi-language run of both series, no subagents |
| **Canon** | English "verified and read" (fresh Opus reader, 2026-11-21); not re-verified here. |
| **Tokens** | 267 calls, **$1.64 at list price**. Coordinator: shared, see `../one-economics-book/sources/TRANSLATION_BOOKS_1-5_ML.md` |
| **Scope** | 75 files (course + solutions, typing appendix without solutions); glossary `sources/GLOSSARY_BOOK_1_NL.md`; term config `tools/term_config/book1_nl.py` |
| **Code** | Listings, outputs, typing drills (`\ompassage`) and program data in figures (`tools/foreach_code_lists.txt`) are the English tested files and values, byte for byte; captions, prose, menus and window titles are Dutch |

## Verdict

Plain, friendly school Dutch for young readers. The sample held one stray comma (fixed); no sense error. Haiku's
recurring faults in this book were program data translated inside figures (the rendered HTML page, the `split`/`join`
strings, which French had translated too) and compounds split over a source line break (*Selectie sortering*).

## Build and gates

- `build/one_computer_science_book_1_primary_middle_school_nl.pdf`: 410 pp (English 398). Errors 0, undefined 0, overfull 0, missing characters 0. TeX Live 2026.
- `tools/check_translation.sh <year> nl`: PASSED for all ten years (code twin included); `tools/gates.sh` green.
- Linker `--check`: every file matches. Links nl 3,711, en 3,878.
- Figure lint: 2 flags in 425 figures: the *slepen* row (fixed) and a list showing `eggs` twice (as in English).

## Defects found and fixed, by class

| Class | Count | Example |
|---|---:|---|
| Program data translated in figures | 16 nodes | rendered HTML page (nl and fr), `split`/`join` strings (nl and fr) |
| Accent sweep turning code into Unicode | 1 | `\texttt{Caf\~{A}\textcopyright}` restored; `accents.py` skips code |
| Term links inside typing drills | fr only | `\ompassage` now protected by the linker |
| Labels too wide | 3 | *druk in / laat los*, *woorden-\\boeken*, *hoek voor het formaat* |
| Table and solution overflow | 3 | `p{}` columns, scoped `\sloppy` |
| Compound split over a line break | 2 | *Selectiesortering*, *Invoegsortering* |
| Stray comma | 1 | grade-6 solution |

## Not done

- Not read in full; 20 sampled passages, the figure lint and about a quarter of the contact sheets.
