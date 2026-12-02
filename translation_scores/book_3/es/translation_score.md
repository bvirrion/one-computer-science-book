# Translation score: One Computer Science Book 3, Spanish (`es`)

| Field | Value |
|-------|--------|
| **Book** | One Computer Science Book 3, University Year 1 (`bachelor-1`) |
| **Language** | Spanish (`es`) |
| **Overall score** | **88 / 100**, sampled: 20 passages (seed 1), not read in full |
| **Ship status** | **Pilot tier**: gates green; not read sentence by sentence; figure lint on every captioned figure (632), flagged page read |
| **Date** | 2026-11-29 |
| **Model** | `claude-haiku-5-5` (Haiku 5.5), pilot method: one headless call per section, 365 calls (translation, retries and repairs); sections left after five passes finished by hand with `fixsec.py`; glossary and coordinator `claude-opus-5-5` (Opus 5.5), one coordinator, no subagents |
| **Canon** | English "verified and read" (fresh Opus reader, 2026-11-21); not re-verified here. |
| **Tokens** | 365 calls, **$2.47 at list price**. Coordinator: shared, see `../one-economics-book/sources/TRANSLATION_BOOKS_1-5_ML.md` |
| **Scope** | 60 files (course + solutions); glossary `sources/GLOSSARY_BOOK_3_ES.md`; term config `tools/term_config/book3_es.py` |
| **Code** | Listings, outputs and program values stay English (C, C++, Rust, Python, SQL, shell); prose, captions and figure labels are Dutch |

## Verdict

Correct, fluent university Spanish for C, data structures, algorithms and circuits; code and outputs stay English. Two
losses of content were caught by the number trace, not by any gate: an exercise stem that lost its first sentence (the
marks 12, 15, 9 and 14 and their mean 12.5, so the exercise had no data), and a proof step that lost the clause *the
number of inversions drops by exactly 1*. The sample held one *usted* form (*Aquí tiene una ejecución*); a scan of all
ten Spanish books found five more (*Fíjese en*, *compararía usted*), all rewritten, and `tuforms.py` now reports them.

## Build and gates

- `build/one_computer_science_book_3_university_year_1_es.pdf`: 543 pp (English 523). Errors 0, undefined 0, overfull 0, missing characters 0. TeX Live 2026.
- `tools/check_translation.sh bachelor-1 es`: PASSED (code twin included); `tools/gates.sh` green.
- Linker `--check`: every file matches. Links es 4,185, en 4,087.
- Figure lint: 632 figures; one flag (the search engine's module diagram, overlapping boxes), fixed and read.

## Defects found and fixed, by class

| Class | Count | Example |
|---|---:|---|
| Content dropped | 2 | exercise data restored; *el número de inversiones disminuye exactamente en 1* |
| Answer number dropped (section left after 5 passes) | 1 | `\textbf{24.}` restored by hand |
| Doubled word in a figure | 1 | *avanzan low y mid / avanzan* |
| *usted* forms | 3 here (6 in the language) | *He aquí una ejecución* |
| Masculine *computadores* for *computadoras* | 2 | |
| Figure overlap and overflow | 7 | module diagram re-spaced (*montículo de 10*, *resultados*); two-line labels; shorter row labels |
| English word | 2 | *bug* → *error*; *AND* → *Y* in a figure |

## Not done

- Not read in full; 20 sampled passages and the figure lint; contact sheets made, not read.
