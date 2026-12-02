# Translation score: One Computer Science Book 1, Spanish (`es`)

| Field | Value |
|-------|--------|
| **Book** | One Computer Science Book 1, grades 1–9 and the typing appendix (`grade-1` … `grade-9`, `typing`) |
| **Language** | Spanish (`es`) |
| **Overall score** | **88 / 100**, sampled: 21 passages (3 from each of seven years, seed 1), not read in full |
| **Ship status** | **Pilot tier**: gates green; not read sentence by sentence; figure lint on every captioned figure (430), flagged pages read |
| **Date** | 2026-11-29 |
| **Model** | `claude-haiku-5-5` (Haiku 5.5), pilot method: one headless call per section, 307 calls (translation, retries and repairs); glossary and coordinator `claude-opus-5-5` (Opus 5.5), one coordinator for the whole multi-language run of both series, no subagents |
| **Canon** | English "verified and read" (fresh Opus reader, 2026-11-21); not re-verified here. |
| **Tokens** | 307 calls, **$1.33 at list price**. Coordinator: shared, see `../one-economics-book/sources/TRANSLATION_BOOKS_1-5_ML.md` |
| **Scope** | 75 files (course + solutions, typing appendix without solutions); glossary `sources/GLOSSARY_BOOK_1_ES.md`; term config `tools/term_config/book1_es.py` |
| **Code** | Listings, outputs, typing drills (`\ompassage`) and program data in figures (`tools/foreach_code_lists.txt`) are the English tested files and values, byte for byte; captions, prose, menus and window titles are Dutch |

## Verdict

Clear, correct Spanish for readers aged 6 to 15. Two things needed a coordinator's hand. **Register**: Haiku addressed
the youngest readers as *tú* (*Observa el dibujo*, *Nombra tres partes*, *Pon el dedo*, *Mira tu teclado*, *Piensa en
los índices*), which the Spanish pack forbids at every age; about a dozen stems are now impersonal (*Obsérvese*,
*Nómbrense*), and a new sweep (`tuforms.py`) reports any left. **Terminology**: *computadora* (the glossary's word) and
*ordenador* were mixed, 162 to 44; all are *computadora* now, with the feminine agreements fixed by hand (*enchufada*,
*apagada*, *ocupada*), and a sweep (`computadora.py`) runs on every Spanish CS year. Code stays English.

## Build and gates

- `build/one_computer_science_book_1_primary_middle_school_es.pdf`: 413 pp (English 398). Errors 0, undefined 0, overfull 0, missing characters 0. TeX Live 2026.
- `tools/check_translation.sh <year> es`: PASSED for all ten years (code twin included); `tools/gates.sh` green.
- Linker `--check`: every file matches. Links es 3,659, en 3,878.
- Figure lint: 430 figures; two flags, one fixed (*Pictures* drawn over *Imágenes*), one program data (*eggs*).

## Defects found and fixed, by class

| Class | Count | Example |
|---|---:|---|
| Second person (*tú*) | ~12 | *Observa el dibujo* → *Obsérvese el dibujo* |
| *ordenador* for the glossary's *computadora* | 44 | with agreement: *una computadora enchufada* |
| Figure label lists left in English | 9 | devices, folders, boot steps, sort traces, quiz versions |
| Sections Haiku left in English after 5 passes | 3 | finished by hand with `fixsec.py` |
| Wrong word | 1 | a loop's *giro* → *vuelta* |
| Overflow | 3 | *esquina de redimensionado*; a `\sloppy` paragraph |

## Not done

- Not read in full; 21 sampled passages and the figure lint; contact sheets made, not read.

## Fixed after closing

- 2026-11-29 (pt run): grade 5 ch. 3, the example passphrases (*purple-tractor-moonlight*, *giraffe kettle snowstorm*) were translated in the exercise but English in the solution; now translated in the text, the exercise and the solution alike.
