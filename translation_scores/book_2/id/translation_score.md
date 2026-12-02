# Translation score: One Computer Science Book 2, Indonesian (`id`)

| Field | Value |
|-------|--------|
| **Book** | One Computer Science Book 2, grades 10–12 (`grade-10`, `grade-11`, `grade-12`) |
| **Language** | Indonesian (`id`) |
| **Overall score** | **88 / 100**, sampled: 20 passages (7/7/6 from the three years, seed 1), not read in full |
| **Ship status** | **Pilot tier**: gates green; not read sentence by sentence; figure lint on every captioned figure: 0 flags |
| **Date** | 2026-11-30 |
| **Model** | `claude-haiku-5-5` (Haiku 5.5), pilot method: one headless call per section, 368 calls (translation, retries and repairs); one section (grade 11 ch. 9, figure labels) finished by hand; glossary and coordinator `claude-opus-5-5` (Opus 5.5), one coordinator for the whole multi-language run of both series, no subagents |
| **Canon** | English "verified and read" (fresh Opus reader, 2026-11-21); not re-verified here. One math-space fix (grade 10 solutions ch. 4, `\sqrt{b^2 - 4} $`) made in every language, no visible change. |
| **Tokens** | 368 calls, **$2.63 at list price**. Coordinator: shared, see `../one-economics-book/sources/TRANSLATION_BOOKS_1-5_ML.md` |
| **Scope** | 69 files (course + solutions); glossary `sources/GLOSSARY_BOOK_2_ID.md`; term config `tools/term_config/book2_id.py` |
| **Code** | Listings, outputs and program data in figures are the English tested files and values, byte for byte |

## Verdict

Correct, readable Indonesian for readers aged 15 to 18, the usual Indonesian computing vocabulary (*keadaan*, *kelas*,
*eksepsi*, *simpul*, *sisi*, *perjalanan pulang-pergi*), with the loans the glossary keeps (*full adder*, *stop and wait*,
*linked list*, *merge sort*, *router*, *hop*). The faults were French lines (Haiku answered from the French twin in
grades 10 and 12, found with `sw/frsame.py`), *head*/*tail* of a queue left English, and English left in figure lists.

## Build and gates

- `build/one_computer_science_book_2_high_school_id.pdf`: 544 pp (English 523). Errors 0, undefined 0, overfull 0, missing characters 0. TeX Live 2026.
- `tools/check_translation.sh <year> id`: PASSED for all three years; `tools/gates.sh` green.
- Linker `--check`: every file matches; 3,851 links.
- Figure lint: 0 flags.

## Defects found and fixed, by class

| Class | Count | Example |
|---|---:|---|
| Lines copied from the French twin | ~12 | grade 12 ch. 1, 3, 7, 10, 11, 13 |
| Terms left English | ~20 | *head*/*tail* → *kepala antrean*/*ekor*; *Truth table*; *domain name system* |
| Figure labels left English | 3 | the documentation figure of grade 11 ch. 9 (hand-finished) |
| Overfull lines | 4 | `\sloppy` on solution paragraphs with long `\code` |

## Not done

- Not read in full; 20 sampled passages and the figure lint; contact sheets made, not read.
