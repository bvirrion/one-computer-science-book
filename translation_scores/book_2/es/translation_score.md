# Translation score: One Computer Science Book 2, Spanish (`es`)

| Field | Value |
|-------|--------|
| **Book** | One Computer Science Book 2, grades 10–12 (`grade-10`, `grade-11`, `grade-12`) |
| **Language** | Spanish (`es`) |
| **Overall score** | **88 / 100**, sampled: 21 passages (7 from each year, seed 1), not read in full |
| **Ship status** | **Pilot tier**: gates green; not read sentence by sentence; figure lint on every captioned figure (576), flagged page read |
| **Date** | 2026-11-29 |
| **Model** | `claude-haiku-5-5` (Haiku 5.5), pilot method: one headless call per section, 342 calls (translation, retries and repairs); two sections left after five passes finished by hand with `fixsec.py`; glossary and coordinator `claude-opus-5-5` (Opus 5.5), one coordinator, no subagents |
| **Canon** | English "verified and read" (fresh Opus reader, 2026-11-21); not re-verified here. |
| **Tokens** | 342 calls, **$2.14 at list price**. Coordinator: shared, see `../one-economics-book/sources/TRANSLATION_BOOKS_1-5_ML.md` |
| **Scope** | 70 files (course + solutions); glossary `sources/GLOSSARY_BOOK_2_ES.md`; term config `tools/term_config/book2_es.py` |
| **Code** | Listings, outputs and program values (the lift's `closed`/`up`/`down`, HTTP lines) stay English; prose, captions and figure labels are Dutch |

## Verdict

Clear, correct secondary-school Spanish; the sample held no defect, the register is impersonal throughout (*Escríbase*,
*Enúnciese*, *Demuéstrese*), and code, outputs and program states stay English. The coordinator's work was in the figures:
labels that Haiku had left in English, and one diagram whose longer Spanish labels ran into its boxes.

## Build and gates

- `build/one_computer_science_book_2_high_school_es.pdf`: 537 pp (English 523). Errors 0, undefined 0, overfull 0, missing characters 0. TeX Live 2026.
- `tools/check_translation.sh <year> es`: PASSED for grades 10–12 (code twin included); `tools/gates.sh` green.
- Linker `--check`: every file matches. Links es 3,429, en 3,289.
- Figure lint: 576 figures; one flag (the simulator loop, p. 245), fixed by spacing the boxes and a two-line label.

## Defects found and fixed, by class

| Class | Count | Example |
|---|---:|---|
| Figure labels left in English | 9 | URL parts (*esquema, puerto, ruta*), buses, a comprehension's steps, *Abierto todos los días* |
| Dropped cross-reference | 1 | *(libro~1, año~7)* restored |
| Program states unmarked in a solution | 1 | `\textit{green}`, as in the Dutch edition |
| Decades in words | 2 | *la década de 1980* |
| Section Haiku could not align after 5 passes | 1 | accepted by hand: it had translated a figure label list |
| Overflow and overlap | 8 | `\sloppy` in six solutions, a 3-bit header cell, the simulator-loop figure |

## Not done

- Not read in full; 21 sampled passages and the figure lint; contact sheets made, not read.
