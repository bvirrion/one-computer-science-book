# Translation score: One Computer Science Book 4, Portuguese, Brazilian (`pt`)

| Field | Value |
|-------|--------|
| **Book** | One Computer Science Book 4, University Year 2 (`bachelor-2`) |
| **Language** | Portuguese, Brazilian (`pt`) |
| **Overall score** | **88 / 100**, sampled: 20 passages (seed 1), not read in full |
| **Ship status** | **Pilot tier**: gates green; not read sentence by sentence; figure lint on every captioned figure (815), 0 flags |
| **Date** | 2026-11-30 |
| **Model** | `claude-haiku-5-5` (Haiku 5.5), pilot method: one headless call per section, 566 calls (translation, retries and repairs); sections left after five passes finished by hand with `fixsec.py`; glossary and coordinator `claude-opus-5-5` (Opus 5.5), one coordinator, no subagents |
| **Canon** | English "verified and read" (fresh Opus reader, 2026-11-21); not re-verified here. |
| **Tokens** | 566 calls, **$4.46 at list price**. Coordinator: shared, see `../one-economics-book/sources/TRANSLATION_BOOKS_1-5_ML.md` |
| **Scope** | 62 files (course + solutions); glossary `sources/GLOSSARY_BOOK_4_PT.md`; term config `tools/term_config/book4_pt.py` |
| **Code** | Listings, outputs and program values stay English (C, C++, Rust, Python, SQL, shell); prose, captions and figure labels are Dutch |

## Verdict

Correct, natural Brazilian Portuguese for a second university year in C++, Rust, systems, networks, theory and
databases (*construtor de movimentação*, *filtro de Bloom*, *erro unilateral*, *forma normal de Boyce-Codd*). Three
sections were left after five passes: two finished by hand, one re-queued and translated. Code stays English.

## Build and gates

- `build/one_computer_science_book_4_university_year_2_pt.pdf`: 673 pp (English 646). Errors 0, undefined 0, overfull 0, missing characters 0. TeX Live 2026.
- `tools/check_translation.sh bachelor-2 pt`: PASSED (code twin and weekend-problem numbering included).
- Linker `--check`: every file matches. Links pt 4,283, en 4,153.
- Figure lint: 0 flags.

## Defects found and fixed, by class

| Class | Count | Example |
|---|---:|---|
| Figure half in English | 1 | the BCNF decomposition tree (*loan*, *member, first, last*) rewritten |
| Figure label list in English | 1 | the iterator categories (*entrada*, *de avanço*, *bidirecional*…) |
| Lost `\item` | 1 | ch. 18 weekend problem: 23 questions for 24 answers |
| Extra code token | 1 | an added \code{last} in the iterator-range definition |
| Thousands dot in math | 1 | `$2.713$` → `$2\,713$` |
| Contraction across a line break | 3 | *em / a* → *na*, *de / o* → *do* |
| Volume names (`volyear.py`) | 21 | *volume do terceiro ano* |
| Overflow | 3 | a bit-field label `\tiny` (as in `es`), two `\sloppy` solutions |

## Not done

- Not read in full; 20 sampled passages and the figure lint.
