# Translation score: One Computer Science Book 5, Spanish (`es`)

| Field | Value |
|-------|--------|
| **Book** | One Computer Science Book 5, University Year 3 (`bachelor-3`) |
| **Language** | Spanish (`es`) |
| **Overall score** | **88 / 100**, sampled: 20 passages (seed 1), not read in full |
| **Ship status** | **Pilot tier**: gates green; not read sentence by sentence; figure lint on every captioned figure (561), flagged page read |
| **Date** | 2026-11-29 |
| **Model** | `claude-haiku-5-5` (Haiku 5.5), pilot method: one headless call per section, 282 calls (translation, retries and repairs); sections left after five passes finished by hand with `fixsec.py`; glossary and coordinator `claude-opus-5-5` (Opus 5.5), one coordinator, no subagents |
| **Canon** | English "verified and read" (fresh Opus reader, 2026-11-21); not re-verified here. |
| **Tokens** | 282 calls, **$2.67 at list price**. Coordinator: shared, see `../one-economics-book/sources/TRANSLATION_BOOKS_1-5_ML.md` |
| **Scope** | 64 files (course + solutions); glossary `sources/GLOSSARY_BOOK_5_ES.md`; term config `tools/term_config/book5_es.py` |
| **Code** | Listings, outputs and program values stay English (C, C++, Rust, Python, SQL, shell); prose, captions and figure labels are Dutch |

## Verdict

Correct, dense university Spanish across compilers, operating systems, computability, databases, security and
graphics; code, outputs and token class names stay English, *front end* / *back end* as the glossary keeps them. One
sense error: *The Year 1 volume coloured graphs* (a verb) had become *the Year 1 volume about coloured graphs*. The
interrupt-and-trap diagram (ch. 10) overlapped in every edition, not only this one: its handler box ran into its
neighbours. It is re-laid out here, and in French and Dutch (both rebuilt 0/0/0).

## Build and gates

- `build/one_computer_science_book_5_university_year_3_es.pdf`: 619 pp (English 583). Errors 0, undefined 0, overfull 0, missing characters 0. TeX Live 2026.
- `tools/check_translation.sh bachelor-3 es`: PASSED (code twin included); `tools/gates.sh` green.
- Linker `--check`: every file matches. Links es 3,055, en 2,860.
- Figure lint: 561 figures, 0 flags after the fix.

## Defects found and fixed, by class

| Class | Count | Example |
|---|---:|---|
| Sense | 1 | *El volumen de primer año ya coloreó grafos* |
| Sweep damage (`srcvars.py` on a lambda term) | 1 (and 2 in Dutch CS index entries) | `(variables x, x)` → `(x, x)`; the sweep now skips code and the CS series |
| Added code span, added math (sections left after 5 passes) | 3 | *hasta un retorno*; *Cuán grande debe ser q* |
| Decimal comma | 1 | *0.5\,\%* |
| Decades in words | 4 | *la década de 1930* |
| *usted* form | 1 | *Obsérvese el número de recolecciones* |
| Figure overlap and overflow | 9 | trap diagram, XSS chain, join-cost legend, CI pipeline, `\sloppy` paragraphs |

## Not done

- Not read in full; 20 sampled passages and the figure lint; contact sheets made, not read.
