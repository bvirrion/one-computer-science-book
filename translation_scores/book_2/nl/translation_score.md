# Translation score: One Computer Science Book 2, Dutch (`nl`)

| Field | Value |
|-------|--------|
| **Book** | One Computer Science Book 2, grades 10–12 (`grade-10`, `grade-11`, `grade-12`) |
| **Language** | Dutch (`nl`) |
| **Overall score** | **88 / 100**, sampled: 21 passages (7 from each year, seed 1), not read in full |
| **Ship status** | **Pilot tier**: gates green; not read sentence by sentence; figure lint on every captioned figure (573), contact sheets spot-read (about a quarter) |
| **Date** | 2026-11-29 |
| **Model** | `claude-haiku-5-5` (Haiku 5.5), pilot method: one headless call per section, 332 calls (translation, retries and repairs); two sections left after five passes finished by hand with `fixsec.py`; glossary and coordinator `claude-opus-5-5` (Opus 5.5), one coordinator, no subagents |
| **Canon** | English "verified and read" (fresh Opus reader, 2026-11-21); not re-verified here. |
| **Tokens** | 332 calls, **$2.48 at list price**. Coordinator: shared, see `../one-economics-book/sources/TRANSLATION_BOOKS_1-5_ML.md` |
| **Scope** | 69 files (course + solutions); glossary `sources/GLOSSARY_BOOK_2_NL.md`; term config `tools/term_config/book2_nl.py` |
| **Code** | Listings, outputs and program values (the lift's `closed`/`up`/`down`, HTTP lines) stay English; prose, captions and figure labels are Dutch |

## Verdict

Correct, readable Dutch at upper-secondary level. Dutch keeps many English computing words (*stack*, *push*, *query*,
*deadlock*, *scheduler*), and the prose gate's Dutch allow-list now says so. The sample held one ungrammatical
sentence (scheduling solution), fixed. Haiku left about twenty figure labels in English (URL parts, bus names,
network layers, the halting-problem diagonal), all translated.

## Build and gates

- `build/one_computer_science_book_2_high_school_nl.pdf`: 539 pp (English 523). Errors 0, undefined 0, overfull 0, missing characters 0. TeX Live 2026.
- `tools/check_translation.sh <year> nl`: PASSED for the three years (code twin included); `tools/gates.sh` green.
- Linker `--check`: every file matches. Links nl 3,005, en 3,289.
- Figure lint: 0 flags in 573 figures.

## Defects found and fixed, by class

| Class | Count | Example |
|---|---:|---|
| Figure labels left in English | ~20 | *adresbus/databus/besturingsbus*, *toepassing/transport/netwerk/link*, *stopt/lus* |
| Program values translated | 9 | lift states `closed`/`up`/`down` restored (nl solutions) |
| Section truncated by Haiku (5 passes) | 2 | finished by hand: an added `$1$` (ch. 11.01), docstring annotations (ch. 11.09) |
| Cross-reference dropped | 1 | *(Boek 1, leerjaar 5)* restored |
| Solution overflow | 7 | scoped `\sloppy`, as in French |
| Mistranslated label | 1 | knapsack *A left* → *A weggelaten* |
| Ungrammatical sentence | 1 | scheduling solution |

## Not done

- Not read in full; 21 sampled passages, the figure lint and about a quarter of the contact sheets.

## Fixed after closing (2026-11-29, Spanish run)

- Two index entries had gained a stray *variabelen* from `srcvars.py` (*procestoestand (variabelen gereed, …)*,
  *anomalie (variabelen invoeging, …)*); restored, and the sweep now skips the CS series.
