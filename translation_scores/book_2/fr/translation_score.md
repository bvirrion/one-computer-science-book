# Translation score: One Computer Science Book 2, French (`fr`)

| Field | Value |
|-------|--------|
| **Book** | One Computer Science Book 2, grades 10–12 (`grade-10`, `grade-11`, `grade-12`) |
| **Language** | French (`fr`) |
| **Overall score** | **88 / 100**, sampled: 21 passages (7 each from grades 10, 11, 12, seed 1), not read in full |
| **Ship status** | **Pilot tier**: gates green; not read sentence by sentence; every captioned figure on a contact sheet, lint checked |
| **Date** | 2026-11-26 |
| **Model** | `claude-haiku-5-5` (Haiku 5.5, effort medium), pilot method: one headless call per section, 614 calls (translation, retries and repairs); glossary and coordinator `claude-opus-5-5` (Opus 5.5), one coordinator for the ten economics and computer-science books, no subagents |
| **Canon** | English "verified and read" (fresh Opus reader, 2026-11-21); not re-verified here. |
| **Tokens** | 614 calls, prompt 3,190K + cache read 2,981K, output 6,647K (thinking 4,915K): **$4.00 at list price**. Coordinator: shared, see `../one-economics-book/sources/TRANSLATION_BOOKS_1-5_FR.md` |
| **Scope** | 69 files (course + solutions); glossary `sources/GLOSSARY_BOOK_2_FR.md`; term config `tools/term_config/book2_fr.py` |
| **Code** | Every `\omcode` listing, `\omoutput` output and piece of program data in figures is the English tested file or value, byte for byte (user decision, 2026-11-26); captions, prose and figure labels are French |

## Verdict

Clear high-school French for Python, data, networks and the toy machine. The sample showed the toy machine's memory cells called *maillons* in grade 11 (the glossary's *cases* elsewhere), fixed. No sense error in the sample.

## Build and gates

- `build/one_computer_science_book_2_high_school_fr.pdf`: 541 pp (English 523). Errors 0, undefined 0, overfull 0. TeX Live 2026.
- `tools/check_translation.sh <year> fr`: PASSED; English `tools/gates.sh` green (the measured-output check now accepts
  *portable* / *ordinateur* as well as *laptop*); `tools/test_code.sh`: no file under `code/` changed.
- Linker `--check`: every file matches. Links fr 3,908, en 3,289. *Distance*, *longueur* (linked to "path") and the town's *bibliothèque* (linked to "software library") went to STOP outside their chapters; *alignement* too.
- Figure lint: 0 flags; short-orphan check 0.

## Defects found and fixed, by class

| Class | Count | Example |
|---|---:|---|
| Program data in figures translated | 2 | the binary search tree of the town's book titles (the alphabetical order broke) and the weekday list that names TikZ nodes: both restored to English, French labels through `\foreach \x/\l` |
| `\foreach` and node labels left in English | ~30 | translated by hand |
| Wrong term in one chapter | 1 | *maillons* → *cases* (toy machine memory) |
| Over-linked or wrong-sense term links | 4 words | *distance*, *longueur*, *alignement*, *bibliothèque* to STOP |
