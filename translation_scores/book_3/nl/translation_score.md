# Translation score: One Computer Science Book 3, Dutch (`nl`)

| Field | Value |
|-------|--------|
| **Book** | One Computer Science Book 3, University Year 1 (`bachelor-1`) |
| **Language** | Dutch (`nl`) |
| **Overall score** | **88 / 100**, sampled: 20 passages (seed 1), not read in full |
| **Ship status** | **Pilot tier**: gates green; not read sentence by sentence; figure lint on every captioned figure (631), contact sheets made, not read (lint only) |
| **Date** | 2026-11-29 |
| **Model** | `claude-haiku-5-5` (Haiku 5.5), pilot method: one headless call per section, 477 calls (translation, retries and repairs); sections left after five passes finished by hand with `fixsec.py`; glossary and coordinator `claude-opus-5-5` (Opus 5.5), one coordinator, no subagents |
| **Canon** | English "verified and read" (fresh Opus reader, 2026-11-21); not re-verified here. |
| **Tokens** | 477 calls, **$3.23 at list price**. Coordinator: shared, see `../one-economics-book/sources/TRANSLATION_BOOKS_1-5_ML.md` |
| **Scope** | 60 files (course + solutions); glossary `sources/GLOSSARY_BOOK_3_NL.md`; term config `tools/term_config/book3_nl.py` |
| **Code** | Listings, outputs and program values stay English (C, C++, Rust, Python, SQL, shell); prose, captions and figure labels are Dutch |

## Verdict

Correct university Dutch. Dutch keeps many English computing terms (*commit*, *merge conflict*, *quicksort*, *fall-through*,
*null-terminated string*), and the prose gate's Dutch allow-list now lists them. The sample showed one wrong term, and it came
from the coordinator's glossary, not from Haiku: *superzoeksleutel* for *superkey*, now *supersleutel* everywhere.

## Build and gates

- `build/one_computer_science_book_3_university_year_1_nl.pdf`: 545 pp (English 523). Errors 0, undefined 0, overfull 0, missing characters 0. TeX Live 2026.
- `tools/check_translation.sh bachelor-1 nl`: PASSED (code twin included); `tools/gates.sh` green.
- Linker `--check`: every file matches. Links nl 4,105, en 4,087.
- Figure lint: 0 flags in 631 figures.

## Defects found and fixed, by class

| Class | Count | Example |
|---|---:|---|
| Figure labels left in English | ~15 | call/return timeline, shapes, permissions, heap extractions, radix passes |
| English line kept beside its translation | 2 | shell opening; *20-digit number?* |
| Section truncated by Haiku (5 passes) | 1 | ch. 24 s4 finished by hand (merged proof lines realigned) |
| Glossary error (coordinator) | 7 | *superzoeksleutel* → *supersleutel* |
| Overflow | 5 | ring-buffer figure, *bestandsnaam-\expansie*, a grouped `\sloppy` paragraph |

## Not done

- Not read in full; 20 sampled passages, the figure lint on every figure; contact sheets not read.

## Fixed after closing

- 2026-11-29 (pt run): University Year N volumes were named like school grades (*leerjaar~N*), which a reader takes for grade N; `draft/pilot-ml/sw/volyear.py` rewrote every line whose English says *Year N* (*jaar~N*); literal years of an example and real grade references were left. Rebuilt 0/0/0.
