# Translation score: One Computer Science Book 1, Arabic (`ar`)

| Field | Value |
|-------|--------|
| **Book** | One Computer Science Book 1, grades 1–9 (`grade-1` … `grade-9`, typing appendix) |
| **Language** | Arabic (`ar`), Modern Standard Arabic, right to left |
| **Overall score** | **88 / 100**, sampled: 20 passages (seed 1; 4 in each of grades 1, 3, 5, 7, 9), not read in full |
| **Ship status** | **Pilot tier**: gates green; not read sentence by sentence; figure lint: 4 flags, all checked on the page (a deliberate double label, Arabic diacritics touching) |
| **Date** | 2026-11-30 |
| **Model** | `claude-haiku-5-5` (Haiku 5.5), pilot method: one headless call per section, 374 calls (translation, retries, repairs); glossary and coordinator `claude-opus-5-5` (Opus 5.5), one coordinator for the whole multi-language run of both series, no subagents |
| **Canon** | English "verified and read" (fresh Opus reader, 2026-11-21); not re-verified here. |
| **Tokens** | 374 calls, **$2.42 at list price**. Coordinator: shared, see `../one-economics-book/sources/TRANSLATION_BOOKS_1-5_ML.md` |
| **Scope** | course + solutions of nine school years and the typing appendix; glossary `sources/GLOSSARY_BOOK_1_AR.md` |

## Verdict

Clear Modern Standard Arabic for readers aged 6 to 15, Western digits, children's names in Arabic script (ميا، توم،
سامي، نور), Brenmoor's place names in Latin script. Code stays English: listings, outputs, typing drills, program data
in figures (list items, strings, function names, an error message, the rendered library web page), and the example
passwords, which a reader types in Latin letters.

## Build and gates

- `build/one_computer_science_book_1_primary_middle_school_ar.pdf`: 389 pp (English 398). Errors 0, undefined 0,
  overfull 0, missing characters 0. TeX Live 2026.
- `tools/check_translation.sh <year> ar`: PASSED for grades 1–9 and the typing appendix.
- `pdfsweep.py` (reference: `fr`): 8 English word types, all example passwords, *integer* (explaining `int`) and *ChromeOS*.

## Defects found and fixed, by class

| Class | Count | Example |
|---|---:|---|
| Arabic comma inside a `\foreach` list (items merged; build stopped on `No shape named s5`) | 2 | grade 4 boot steps, grade 1 sandwich steps; `sw/foreachcount.py` added |
| `\\` inside an extra brace group in a node (LuaTeX stopped) | 3 | `{{\foreignlanguage{arabic}{…}\\\foreignlanguage{arabic}{…}}}` |
| Arabic in typewriter figures (missing glyphs) | 216 glyphs | program data restored to English where French kept it; prose in `{\rmfamily …}` |
| Figure lists, window titles and labels left in English | ~30 | `\omwindow{…}{Save as}`, device lists, filter titles, project versions |
| Untranslated sections hand-finished | 4 | grade 1 inputs/outputs figure, grade 4 boot steps |
| Wrong number | 1 | "1.5 points" translated as *نقطتين ونصف* (2.5) |
| Duplicated line tails | 2 | `sw/duptail.py` |
| Latin `?` / `;` after Arabic, small grammar | 6 | *أمّا … فهو* |

## Not done

- Not read in full; 20 sampled passages, the figure lint and the pdfsweep list.
