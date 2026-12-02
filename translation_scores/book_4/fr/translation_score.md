# Translation score: One Computer Science Book 4, French (`fr`)

| Field | Value |
|-------|--------|
| **Book** | One Computer Science Book 4, University Year 2 (`bachelor-2`) |
| **Language** | French (`fr`) |
| **Overall score** | **88 / 100**, sampled: 20 passages (seed 1), not read in full |
| **Ship status** | **Pilot tier**: gates green; not read sentence by sentence; every captioned figure on a contact sheet, lint checked |
| **Date** | 2026-11-26 |
| **Model** | `claude-haiku-5-5` (Haiku 5.5, effort medium), pilot method: one headless call per section, 549 calls (translation, retries and repairs); glossary and coordinator `claude-opus-5-5` (Opus 5.5), one coordinator for the ten economics and computer-science books, no subagents |
| **Canon** | English "verified and read" (fresh Opus reader, 2026-11-21); not re-verified here. |
| **Tokens** | 549 calls, prompt 3,642K + cache read 3,033K, output 8,244K (thinking 6,220K): **$4.88 at list price**. Coordinator: shared, see `../one-economics-book/sources/TRANSLATION_BOOKS_1-5_FR.md` |
| **Scope** | 62 files (course + solutions); glossary `sources/GLOSSARY_BOOK_4_FR.md`; term config `tools/term_config/book4_fr.py` |
| **Code** | Every `\omcode` listing, `\omoutput` output and piece of program data in figures is the English tested file or value, byte for byte (user decision, 2026-11-26); captions, prose and figure labels are French |

## Verdict

Sound French for C++, Rust, architecture, operating systems, networks, languages and logic. The sample read cleanly; the town's place names stay English as the series card asks (*la Town Hall*), which reads oddly in French but matches the code's data. Five sections were refused four times and fixed by hand with `fixsec.py`.

## Build and gates

- `build/one_computer_science_book_4_university_year_2_fr.pdf`: 677 pp (English 646). Errors 0, undefined 0, overfull 0. TeX Live 2026.
- `tools/check_translation.sh <year> fr`: PASSED; English `tools/gates.sh` green (the measured-output check now accepts
  *portable* / *ordinateur* as well as *laptop*); `tools/test_code.sh`: no file under `code/` changed.
- Linker `--check`: every file matches. Links fr 4,828, en 4,153. *Mot*, *motif*, *objet*, *étiquette*, *référence*, *langage* linked two to fourteen times as often as English: STOP outside their chapters.
- Figure lint: 0 flags; short-orphan check 0.

## Defects found and fixed, by class

| Class | Count | Example |
|---|---:|---|
| Labels left in English (figures, box titles, a section heading) | ~25 | *produced/consumed* → *produits/consommés*, *worker* → *travailleur*, *Control* → *Contrôle* |
| Table and figure overflow | 5 | `\resizebox` for the STL comparison, bit-field labels, the SMTP table |
| Over-linked generic words | 14 words | to STOP |
| Sections refused four times | 5 | hand-fixed and saved with `fixsec.py` |
- **Post-close fix (2026-11-29):** thousands printed as `1,000` (math after `\,`, chart tick labels) now use a thin space (`sw/thousands_fr.py`, `sw/tickthou.py`). Rebuilt 0/0/0.

## Fixed after closing

- 2026-11-29 (pt run): University Year N volumes were named like school grades (*l'année~N*), which a reader takes for grade N; `draft/pilot-ml/sw/volyear.py` rewrote every line whose English says *Year N* (*le volume de deuxième année*); literal years of an example and real grade references were left. Rebuilt 0/0/0.
