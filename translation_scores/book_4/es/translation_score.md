# Translation score: One Computer Science Book 4, Spanish (`es`)

| Field | Value |
|-------|--------|
| **Book** | One Computer Science Book 4, University Year 2 (`bachelor-2`) |
| **Language** | Spanish (`es`) |
| **Overall score** | **88 / 100**, sampled: 20 passages (seed 1), not read in full |
| **Ship status** | **Pilot tier**: gates green; not read sentence by sentence; figure lint on every captioned figure (815), 0 flags |
| **Date** | 2026-11-29 |
| **Model** | `claude-haiku-5-5` (Haiku 5.5), pilot method: one headless call per section, 477 calls (translation, retries and repairs); sections left after five passes finished by hand with `fixsec.py`; glossary and coordinator `claude-opus-5-5` (Opus 5.5), one coordinator, no subagents |
| **Canon** | English "verified and read" (fresh Opus reader, 2026-11-21); not re-verified here. |
| **Tokens** | 477 calls, **$3.91 at list price**. Coordinator: shared, see `../one-economics-book/sources/TRANSLATION_BOOKS_1-5_ML.md` |
| **Scope** | 62 files (course + solutions); glossary `sources/GLOSSARY_BOOK_4_ES.md`; term config `tools/term_config/book4_es.py` |
| **Code** | Listings, outputs and program values stay English (C, C++, Rust, Python, SQL, shell); prose, captions and figure labels are Dutch |

## Verdict

Correct, fluent university Spanish for C++, Rust, systems, networks, databases and theory; code, outputs and SQL
isolation level names stay English. Two run-wide defects came to light here. **Volumes named as school grades**: the
Spanish edition writes grade N as *año~N*, and Haiku had written the University Year volumes the same way (*volumen del
año~2*), 79 times across the five books; every one was checked against its English line and rewritten with an ordinal
(*volumen del segundo año*). **French residue**: the French reference in the prompt leaked as French spaced punctuation
(*compilados~:*, *produce~?*) and, in four Dutch and Portuguese economics lines, as the literal text *|| French version:
…*; all removed, and a new sweep (`frleak.py`) now fixes the first and reports the second in every year.

## Build and gates

- `build/one_computer_science_book_4_university_year_2_es.pdf`: 674 pp (English 646). Errors 0, undefined 0, overfull 0, missing characters 0. TeX Live 2026.
- `tools/check_translation.sh bachelor-2 es`: PASSED (code twin included); `tools/gates.sh` green.
- Linker `--check`: every file matches. Links es 4,170, en 4,153.
- Figure lint: 815 figures, 0 flags.

## Defects found and fixed, by class

| Class | Count | Example |
|---|---:|---|
| Figure labels left in English | 7 | the ER tree's attributes (*libro, título, autor*), the iterator categories (*de avance, bidireccional*) |
| Added code spans (sections left after 5 passes) | 3 | `\code{try}` moved back to its line; *nunca se transforma* |
| *Year N* volume written as a grade | 79 (all five books) | *volumen del segundo año* |
| French spaced punctuation | 6 (es) | *compilados:* |
| Dangling article | 1 | *\code{b.readings}, ya movido,* |
| Overflow | 8 | bit-field cells, a legend, a three-copy figure label |

## Not done

- Not read in full; 20 sampled passages and the figure lint; contact sheets made, not read.
