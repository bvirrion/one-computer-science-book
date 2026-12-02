# Translation score: One Computer Science Book 3, French (`fr`)

| Field | Value |
|-------|--------|
| **Book** | One Computer Science Book 3, University Year 1 (`bachelor-1`) |
| **Language** | French (`fr`) |
| **Overall score** | **88 / 100**, sampled: 20 passages (seed 1), not read in full |
| **Ship status** | **Pilot tier**: gates green; not read sentence by sentence; every captioned figure on a contact sheet, lint checked |
| **Date** | 2026-11-26 |
| **Model** | `claude-haiku-5-5` (Haiku 5.5, effort medium), pilot method: one headless call per section, 428 calls (translation, retries and repairs); glossary and coordinator `claude-opus-5-5` (Opus 5.5), one coordinator for the ten economics and computer-science books, no subagents |
| **Canon** | English "verified and read" (fresh Opus reader, 2026-11-21); not re-verified here. |
| **Tokens** | 428 calls, prompt 2,685K + cache read 2,075K, output 5,751K (thinking 4,255K): **$3.56 at list price**. Coordinator: shared, see `../one-economics-book/sources/TRANSLATION_BOOKS_1-5_FR.md` |
| **Scope** | 60 files (course + solutions); glossary `sources/GLOSSARY_BOOK_3_FR.md`; term config `tools/term_config/book3_fr.py` |
| **Code** | Every `\omcode` listing, `\omoutput` output and piece of program data in figures is the English tested file or value, byte for byte (user decision, 2026-11-26); captions, prose and figure labels are French |

## Verdict

Accurate university French for C, data structures, sorting and graphs; code, outputs and identifiers untouched. No sense error in the sample.

## Build and gates

- `build/one_computer_science_book_3_university_year_1_fr.pdf`: 543 pp (English 523). Errors 0, undefined 0, overfull 0. TeX Live 2026.
- `tools/check_translation.sh <year> fr`: PASSED; English `tools/gates.sh` green (the measured-output check now accepts
  *portable* / *ordinateur* as well as *laptop*); `tools/test_code.sh`: no file under `code/` changed.
- Linker `--check`: every file matches. Links fr 4,950, en 4,087. Generic words linked far beyond English (*clés* 186 against 62, *profondeur*, *champs*, *largeur*, *distance*): STOP outside their chapters.
- Figure lint: 0 flags; short-orphan check 0.

## Defects found and fixed, by class

| Class | Count | Example |
|---|---:|---|
| Thousands sweep inside a figure list | 1 | the radix-sort keys `{720,329,…}` became `720\,329\,…`, one key instead of seven: the build died on `No shape named n2-4`; restored, and `thousands_fr.py` now skips such lines |
| Table and figure overflow | 5 | `\resizebox` for the list comparison table, shorter labels, a narrower right scope |
| Over-linked generic words | 10 words | to STOP |

## Fixed after closing

- 2026-11-29 (pt run): University Year N volumes were named like school grades (*l'année~N*), which a reader takes for grade N; `draft/pilot-ml/sw/volyear.py` rewrote every line whose English says *Year N* (*le volume de deuxième année*); literal years of an example and real grade references were left. Rebuilt 0/0/0.
