# Translation score: One Computer Science Book 4, Dutch (`nl`)

| Field | Value |
|-------|--------|
| **Book** | One Computer Science Book 4, University Year 2 (`bachelor-2`) |
| **Language** | Dutch (`nl`) |
| **Overall score** | **88 / 100**, sampled: 20 passages (seed 1), not read in full |
| **Ship status** | **Pilot tier**: gates green; not read sentence by sentence; figure lint on every captioned figure (826), contact sheets made, not read (lint only) |
| **Date** | 2026-11-29 |
| **Model** | `claude-haiku-5-5` (Haiku 5.5), pilot method: one headless call per section, 558 calls (translation, retries and repairs); sections left after five passes finished by hand with `fixsec.py`; glossary and coordinator `claude-opus-5-5` (Opus 5.5), one coordinator, no subagents |
| **Canon** | English "verified and read" (fresh Opus reader, 2026-11-21); not re-verified here. |
| **Tokens** | 558 calls, **$4.66 at list price**. Coordinator: shared, see `../one-economics-book/sources/TRANSLATION_BOOKS_1-5_ML.md` |
| **Scope** | 62 files (course + solutions); glossary `sources/GLOSSARY_BOOK_4_NL.md`; term config `tools/term_config/book4_nl.py` |
| **Code** | Listings, outputs and program values stay English (C, C++, Rust, Python, SQL, shell); prose, captions and figure labels are Dutch |

## Verdict

Correct, readable university Dutch (C++, Rust, networks, automata, logic, algorithms, databases). Dutch keeps the usual
English computing terms (*constructor*, *round trip*, *congestion window*, *lock striping*). The sample held no defect.
NUMDIFF found the run's one sense error: the RISC-V history lost *since 2020* and put present facts in the past tense
(*mocht*, *verklaarde … later*); rewritten.

## Build and gates

- `build/one_computer_science_book_4_university_year_2_nl.pdf`: 671 pp (English 646). Errors 0, undefined 0, overfull 0, missing characters 0. TeX Live 2026.
- `tools/check_translation.sh bachelor-2 nl`: PASSED (code twin included); `tools/gates.sh` green.
- Linker `--check`: every file matches. Links nl 3,766, en 4,153.
- Figure lint: 0 flags in 826 figures.

## Defects found and fixed, by class

| Class | Count | Example |
|---|---:|---|
| Sense error (tense and a lost date) | 1 | RISC-V maintained *since 2020*, *mag*, *verklaart* |
| Sections Haiku could not align in 5 passes | 2 | ch. 05 s2 finished by hand; ch. 24 s5 passed on a one-worker retry |
| Figure labels mixed English and Dutch | 1 tree, 3 labels | normalisation tree; *ns per laadoperatie*, *ontvangstvenster* |
| English line kept beside its translation | 3 | *object in Python.*, *stores added.*, *may borrow* |
| English title kept | 3 | *Constructor en destructor*, *Max-flow-min-cut* |
| Overflow | 4 | `\sloppy` in a caption, a course paragraph and a solution |

## Not done

- Not read in full; 20 sampled passages and the figure lint on every figure; contact sheets not read.

## Fixed after closing

- 2026-11-29 (pt run): University Year N volumes were named like school grades (*leerjaar~N*), which a reader takes for grade N; `draft/pilot-ml/sw/volyear.py` rewrote every line whose English says *Year N* (*jaar~N*); literal years of an example and real grade references were left. Rebuilt 0/0/0.
