# Translation score: One Computer Science Book 5, Portuguese, Brazilian (`pt`)

| Field | Value |
|-------|--------|
| **Book** | One Computer Science Book 5, University Year 3 (`bachelor-3`) |
| **Language** | Portuguese, Brazilian (`pt`) |
| **Overall score** | **88 / 100**, sampled: 20 passages (seed 1), not read in full |
| **Ship status** | **Pilot tier**: gates green; not read sentence by sentence; figure lint on every captioned figure (561), flagged page read |
| **Date** | 2026-11-30 |
| **Model** | `claude-haiku-5-5` (Haiku 5.5), pilot method: one headless call per section, 273 calls (translation, retries and repairs); sections left after five passes finished by hand with `fixsec.py`; glossary and coordinator `claude-opus-5-5` (Opus 5.5), one coordinator, no subagents |
| **Canon** | English "verified and read" (fresh Opus reader, 2026-11-21); not re-verified here. |
| **Tokens** | 273 calls, **$2.24 at list price**. Coordinator: shared, see `../one-economics-book/sources/TRANSLATION_BOOKS_1-5_ML.md` |
| **Scope** | 64 files (course + solutions); glossary `sources/GLOSSARY_BOOK_5_PT.md`; term config `tools/term_config/book5_pt.py` |
| **Code** | Listings, outputs and program values stay English (C, C++, Rust, Python, SQL, shell); prose, captions and figure labels are Dutch |

## Verdict

Correct, natural Brazilian Portuguese for a third university year (*registrador*, *laço*, *coletor de lixo*,
*forma SSA*). The glossary keeps the terms Brazilian computer science keeps in English: *deadlock*, *front end* /
*back end*, *one-time pad* (its definition title reads *Cifra de uso único (one-time pad)*), *tag*, *commit*, *log*.
Haiku's faults were again concentrated in figures and titles.

## Build and gates

- `build/one_computer_science_book_5_university_year_3_pt.pdf`: 617 pp (English 583). Errors 0, undefined 0, overfull 0, missing characters 0. TeX Live 2026.
- `tools/check_translation.sh bachelor-3 pt`: PASSED (code twin included).
- Linker `--check`: every file matches. Links pt 2,758, en 2,860.
- Figure lint: 0 flags.

## Defects found and fixed, by class

| Class | Count | Example |
|---|---:|---|
| Figure labels left in English | 6 | the journaling strip (*journal 12*, *confirmação 11*, *no lugar 1*, *apagar 11*); *compilação simples* / *com o protetor de pilha*; *nova tag*; *escrita indisponível* |
| Section title left in English | 1 | *Captura e emulação* |
| Raw Unicode φ in two titles (fatal under pdfTeX) | 2 | written *função phi* as the English titles write *phi-function* |
| Term drift | 9 | the login desk was *mesa* and *balcão*; now *o balcão de login* throughout |
| Contraction | 1 | *por o dobro* → *pelo dobro* |
| Volume names (`volyear.py`) | 37 | *volume do segundo ano* |
| Overflow | 6 | a legend shortened as in `es` (*laços aninhados indexados*), five `\sloppy` paragraphs |

## Not done

- Not read in full; 20 sampled passages and the figure lint.
