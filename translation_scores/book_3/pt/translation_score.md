# Translation score: One Computer Science Book 3, Portuguese, Brazilian (`pt`)

| Field | Value |
|-------|--------|
| **Book** | One Computer Science Book 3, University Year 1 (`bachelor-1`) |
| **Language** | Portuguese, Brazilian (`pt`) |
| **Overall score** | **88 / 100**, sampled: 20 passages (seed 1), not read in full |
| **Ship status** | **Pilot tier**: gates green; not read sentence by sentence; figure lint on every captioned figure (632), flagged page read |
| **Date** | 2026-11-30 |
| **Model** | `claude-haiku-5-5` (Haiku 5.5), pilot method: one headless call per section, 449 calls (translation, retries and repairs); sections left after five passes finished by hand with `fixsec.py`; glossary and coordinator `claude-opus-5-5` (Opus 5.5), one coordinator, no subagents |
| **Canon** | English "verified and read" (fresh Opus reader, 2026-11-21); not re-verified here. |
| **Tokens** | 449 calls, **$2.60 at list price**. Coordinator: shared, see `../one-economics-book/sources/TRANSLATION_BOOKS_1-5_ML.md` |
| **Scope** | 60 files (course + solutions); glossary `sources/GLOSSARY_BOOK_3_PT.md`; term config `tools/term_config/book3_pt.py` |
| **Code** | Listings, outputs and program values stay English (C, C++, Rust, Python, SQL, shell); prose, captions and figure labels are Dutch |

## Verdict

Correct, natural Brazilian Portuguese for a first university year in C, Python, algorithms and circuits
(*vetor*, *ponteiro*, *árvore rubro-negra*, *buffer circular*, *tempo de propagação*). Seven sections were rejected
on the first two passes; a re-queued pass translated all seven. Code, shell commands, program data and the names in
figures stay English as in every edition.

## Build and gates

- `build/one_computer_science_book_3_university_year_1_pt.pdf`: 541 pp (English 523). Errors 0, undefined 0, overfull 0, missing characters 0. TeX Live 2026.
- `tools/check_translation.sh bachelor-1 pt`: PASSED (code twin included).
- Linker `--check`: every file matches. Links pt 4,074, en 4,087.
- Figure lint: 0 flags.

## Defects found and fixed, by class

| Class | Count | Example |
|---|---:|---|
| Leaked line-number prefix | 1 | `4| \chapter{…}` in ch. 27: no gate caught it; new sweep `sw/numprefix.py`, all editions scanned |
| Dangling article | 1 | *…para a impressão. O* / *O teste…* |
| Volume names (`volyear.py`) | 6 | *volume do segundo ano* |
| Figure overlap and overflow | 2 | the search-engine diagram (boxes moved as in `es`), the ring-buffer note on two lines |

## Not done

- Not read in full; 20 sampled passages and the figure lint.
