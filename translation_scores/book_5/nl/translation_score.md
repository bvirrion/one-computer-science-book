# Translation score: One Computer Science Book 5, Dutch (`nl`)

| Field | Value |
|-------|--------|
| **Book** | One Computer Science Book 5, University Year 3 (`bachelor-3`) |
| **Language** | Dutch (`nl`) |
| **Overall score** | **88 / 100**, sampled: 20 passages (seed 1), not read in full |
| **Ship status** | **Pilot tier**: gates green; not read sentence by sentence; figure lint on every captioned figure (557), contact sheets made, not read (lint only) |
| **Date** | 2026-11-29 |
| **Model** | `claude-haiku-5-5` (Haiku 5.5), pilot method: one headless call per section, 301 calls (translation, retries and repairs); sections left after five passes finished by hand with `fixsec.py`; glossary and coordinator `claude-opus-5-5` (Opus 5.5), one coordinator, no subagents |
| **Canon** | English "verified and read" (fresh Opus reader, 2026-11-21); not re-verified here. |
| **Tokens** | 301 calls, **$3.05 at list price**. Coordinator: shared, see `../one-economics-book/sources/TRANSLATION_BOOKS_1-5_ML.md` |
| **Scope** | 64 files (course + solutions); glossary `sources/GLOSSARY_BOOK_5_NL.md`; term config `tools/term_config/book5_nl.py` |
| **Code** | Listings, outputs and program values stay English (C, C++, Rust, Python, SQL, shell); prose, captions and figure labels are Dutch |

## Verdict

Correct, dense university Dutch (compilers, operating systems, databases, cryptography, graphics). The sample held no
sense error. Haiku's faults here were typographic, not linguistic: two bare `^` for *caret* and a raw Greek `φ` (fatal
under pdfTeX), Dutch-style thousands `3.072` (a decimal under this edition's convention), and one decimal comma.

## Build and gates

- `build/one_computer_science_book_5_university_year_3_nl.pdf`: 621 pp (English 583). Errors 0, undefined 0, overfull 0, missing characters 0. TeX Live 2026.
- `tools/check_translation.sh bachelor-3 nl`: PASSED (code twin included); `tools/gates.sh` green.
- Linker `--check`: every file matches. Links nl 3,012, en 2,860.
- Figure lint: 0 flags in 557 figures.

## Defects found and fixed, by class

| Class | Count | Example |
|---|---:|---|
| Fatal characters | 3 | bare `^` for *caret* → *dakje* (2); raw `φ` → *phi-functie* |
| Dutch thousands dot | 2 | `3.072` → `3\,072` (new sweep `dotthou.py`) |
| Decimal comma | 1 | `0,5\,\%` → `0.5\,\%` |
| Word inserted into code | 1 | `\texttt{\textbackslash{}x.\ (x, x)}` restored |
| Sections truncated by Haiku (5 passes) | 2 | ch. 04 s3 and ch. 05 s1 finished by hand |
| Figure labels left in English | 3 | *gewone build / met de stackbeschermer*, *binnen loop_a* |
| Overflow | 6 | first word of a table cell (`\hspace{0pt}`), French figure widths, `\sloppy` |

## Not done

- Not read in full; 20 sampled passages, the figure lint on every figure; contact sheets not read.

## Fixed after closing (2026-11-29, Spanish run)

- **Interrupt-and-trap diagram (ch. 10) overlapped**: the handler box ran into its neighbours and the arrow label into
  the program box (the longer French/Dutch labels). Re-laid out (three-line handler, wider spacing); rebuilt 0/0/0.

## Fixed after closing

- 2026-11-29 (pt run): University Year N volumes were named like school grades (*leerjaar~N*), which a reader takes for grade N; `draft/pilot-ml/sw/volyear.py` rewrote every line whose English says *Year N* (*jaar~N*); literal years of an example and real grade references were left. Rebuilt 0/0/0.
