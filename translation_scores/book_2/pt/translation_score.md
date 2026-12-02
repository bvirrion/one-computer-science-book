# Translation score: One Computer Science Book 2, Portuguese, Brazilian (`pt`)

| Field | Value |
|-------|--------|
| **Book** | One Computer Science Book 2, grades 10–12 (`grade-10`, `grade-11`, `grade-12`) |
| **Language** | Portuguese, Brazilian (`pt`) |
| **Overall score** | **88 / 100**, sampled: 21 passages (7 from each year, seed 1), not read in full |
| **Ship status** | **Pilot tier**: gates green; not read sentence by sentence; figure lint on every captioned figure (574), 0 flags |
| **Date** | 2026-11-30 |
| **Model** | `claude-haiku-5-5` (Haiku 5.5), pilot method: one headless call per section, 360 calls (translation, retries and repairs); two sections left after five passes finished by hand with `fixsec.py`; glossary and coordinator `claude-opus-5-5` (Opus 5.5), one coordinator, no subagents |
| **Canon** | English "verified and read" (fresh Opus reader, 2026-11-21); not re-verified here. |
| **Tokens** | 360 calls, **$2.27 at list price**. Coordinator: shared, see `../one-economics-book/sources/TRANSLATION_BOOKS_1-5_ML.md` |
| **Scope** | 70 files (course + solutions); glossary `sources/GLOSSARY_BOOK_2_PT.md`; term config `tools/term_config/book2_pt.py` |
| **Code** | Listings, outputs and program values (the lift's `closed`/`up`/`down`, HTTP lines) stay English; prose, captions and figure labels are Dutch |

## Verdict

Correct, natural Brazilian Portuguese for readers aged 15 to 18 (*você* in exercises, *registrador*, *laço*, *arquivo*,
*notebook*). As in every edition of this series, Haiku's faults were concentrated in figures: label lists in `\foreach`
loops and a few nodes came back in English (a comprehension's three steps, a bit-mask note, a docstring's parts, a
quadrant arrow), all translated with the chapter's own words. The new `bilabel.py` sweep was itself caught here
cutting two shell pipes (`\code{a | b}`); they are restored and the sweep now touches only labels of the chart map.

## Build and gates

- `build/one_computer_science_book_2_high_school_pt.pdf`: 538 pp (English 523). Errors 0, undefined 0, overfull 0, missing characters 0. TeX Live 2026.
- `tools/check_translation.sh <year> pt`: PASSED for all three years (code twin included); `tools/gates.sh` green.
- Linker `--check`: every file matches. Links pt 3,273, en 3,289.
- Figure lint: 574 figures, 0 flags.

## Defects found and fixed, by class

| Class | Count | Example |
|---|---:|---|
| Figure labels left in English | 7 | *{3. coloque este\\valor}*; *bit 5 zerado*; *imagem original*; *quadrantes* |
| State names left plain | 1 line | the traffic-light states italicised as program values, as in `es` |
| Section left after five passes | 1 | the documentation-entry figure (ch. 9) |
| Damage by a coordinator sweep | 2 | `\code{a | b}`, `tail -n +2 books.csv \| wc -l`, restored |
| Doubled word | 1 | *instrução de movimento instrução* |
| Overflow, figure overlap | 5 | three solutions (`\sloppy`), a table label, *código de operação / desconhecido* on two lines |

## Not done

- Not read in full; 20 sampled passages and the figure lint; contact sheets made, not read.
