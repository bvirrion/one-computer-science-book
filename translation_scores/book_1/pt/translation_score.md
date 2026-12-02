# Translation score: One Computer Science Book 1, Portuguese, Brazilian (`pt`)

| Field | Value |
|-------|--------|
| **Book** | One Computer Science Book 1, grades 1–9 and the typing appendix (`grade-1` … `grade-9`, `typing`) |
| **Language** | Portuguese, Brazilian (`pt`) |
| **Overall score** | **88 / 100**, sampled: 21 passages (3 from each of seven years, seed 1), not read in full |
| **Ship status** | **Pilot tier**: gates green; not read sentence by sentence; figure lint on every captioned figure (424): 2 flags, both a word the figure repeats on purpose |
| **Date** | 2026-11-29 |
| **Model** | `claude-haiku-5-5` (Haiku 5.5), pilot method: one headless call per section, 335 calls (translation, retries and repairs); glossary and coordinator `claude-opus-5-5` (Opus 5.5), one coordinator for the whole multi-language run of both series, no subagents |
| **Canon** | English "verified and read" (fresh Opus reader, 2026-11-21); not re-verified here. |
| **Tokens** | 335 calls, **$1.35 at list price**. Coordinator: shared, see `../one-economics-book/sources/TRANSLATION_BOOKS_1-5_ML.md` |
| **Scope** | 75 files (course + solutions, typing appendix without solutions); glossary `sources/GLOSSARY_BOOK_1_PT.md`; term config `tools/term_config/book1_pt.py` |
| **Code** | Listings, outputs, typing drills (`\ompassage`) and program data in figures (`tools/foreach_code_lists.txt`) are the English tested files and values, byte for byte; captions, prose, menus and window titles are Dutch |

## Verdict

Clear, natural Brazilian Portuguese for readers aged 6 to 15, with *você* in the exercises as the card asks and the
Brazilian computing words (*mouse*, *touchpad*, *tablet*, *notebook*, *arquivo*, *tela*). Haiku's faults were nearly all
in figures: as in Dutch and Spanish, label lists inside `\foreach` loops came back in English (the computer's inputs and
outputs, the sandwich steps, the start-up steps, the sorting traces, the image filters, the grid-game versions), eleven
lists in all, translated by hand with the words each chapter's text already uses. The example passphrases of the
passwords chapter were left English; the same check found the Spanish solution and the whole French chapter still
quoting the English ones, now translated in all three. *laptop* and *notebook* were mixed (13 to 29); the book now says
*notebook*, and the card says so for the later books.

## Build and gates

- `build/one_computer_science_book_1_primary_middle_school_pt.pdf`: 407 pp (English 398). Errors 0, undefined 0, overfull 0, missing characters 0. TeX Live 2026.
- `tools/check_translation.sh <year> pt`: PASSED for all ten years (code twin included); `tools/gates.sh` green.
- Linker `--check`: every file matches. Links pt 3,697, en 3,878.
- Figure lint: 424 figures; 2 flags, both a repeated word (*Imagens* in a folder tree, *eggs* in a list diagram), as in `es` and `nl`.

## Defects found and fixed, by class

| Class | Count | Example |
|---|---:|---|
| `\foreach` label lists left in English | 11 | *{Take two slices of bread, …}* → *{Pegue duas fatias de pão, …}* |
| Example data left in English | 2 | the passphrases (*roxo-trator-luar*) in exercise and solution |
| *laptop* beside *notebook* | 11 lines | *notebook* throughout |
| Short English orphan | 1 | a stray *it.* after a translated sentence |
| Typo, gender | 2 | *ddia*; *4 vizinhas* (cells) |
| Figure overlap | 1 | *cabo para o exterior*, now on two lines |

## Not done

- Not read in full; 20 sampled passages and the figure lint; contact sheets made, not read.
