# Translation score: One Computer Science Book 5, French (`fr`)

| Field | Value |
|-------|--------|
| **Book** | One Computer Science Book 5, University Year 3 (`bachelor-3`) |
| **Language** | French (`fr`) |
| **Overall score** | **88 / 100**, sampled: 20 passages (seed 1), not read in full |
| **Ship status** | **Pilot tier**: gates green; not read sentence by sentence; every captioned figure on a contact sheet, lint checked |
| **Date** | 2026-11-26 |
| **Model** | `claude-haiku-5-5` (Haiku 5.5, effort medium), pilot method: one headless call per section, 361 calls (translation, retries and repairs); glossary and coordinator `claude-opus-5-5` (Opus 5.5), one coordinator for the ten economics and computer-science books, no subagents |
| **Canon** | English "verified and read" (fresh Opus reader, 2026-11-21); not re-verified here. |
| **Tokens** | 361 calls, prompt 3,290K + cache read 2,121K, output 5,812K (thinking 3,815K): **$3.59 at list price**. Coordinator: shared, see `../one-economics-book/sources/TRANSLATION_BOOKS_1-5_FR.md` |
| **Scope** | 64 files (course + solutions); glossary `sources/GLOSSARY_BOOK_5_FR.md`; term config `tools/term_config/book5_fr.py` |
| **Code** | Every `\omcode` listing, `\omoutput` output and piece of program data in figures is the English tested file or value, byte for byte (user decision, 2026-11-26); captions, prose and figure labels are French |

## Verdict

Dense but correct French for compilers, operating systems, databases, distributed systems and security. The sample showed one definition without its article (*La règle du \emph{plus long préfixe}*), fixed. No sense error in the sample.

## Build and gates

- `build/one_computer_science_book_5_university_year_3_fr.pdf`: 624 pp (English 583). Errors 0, undefined 0, overfull 0. TeX Live 2026.
- `tools/check_translation.sh <year> fr`: PASSED; English `tools/gates.sh` green (the measured-output check now accepts
  *portable* / *ordinateur* as well as *laptop*); `tools/test_code.sh`: no file under `code/` changed.
- Linker `--check`: every file matches. Links fr 3,277, en 2,860. Disk *pages* linked to virtual-memory paging (wrong sense), and *ordre*, *tête*, *temporaire*, *entrelacement* far beyond English: STOP outside their chapters.
- Figure lint: 0 flags; short-orphan check 0.

## Defects found and fixed, by class

| Class | Count | Example |
|---|---:|---|
| Table and figure overflow | 8 | `\sloppy`, smaller fonts, a narrower chart, shorter parser labels (*lire id*), a tighter XSS flow |
| Wrong-sense or over-linked terms | ~14 words | to STOP |
| Definition without an article | 1 | *La règle du plus long préfixe* |
- **Post-close fix (2026-11-29):** thousands printed as `1,000` (math after `\,`, chart tick labels) now use a thin space (`sw/thousands_fr.py`, `sw/tickthou.py`). Rebuilt 0/0/0.

## Fixed after closing (2026-11-29, Spanish run)

- **Interrupt-and-trap diagram (ch. 10) overlapped**: the handler box ran into its neighbours and the arrow label into
  the program box (the longer French/Dutch labels). Re-laid out (three-line handler, wider spacing); rebuilt 0/0/0.

## Fixed after closing

- 2026-11-29 (pt run): University Year N volumes were named like school grades (*l'année~N*), which a reader takes for grade N; `draft/pilot-ml/sw/volyear.py` rewrote every line whose English says *Year N* (*le volume de deuxième année*); literal years of an example and real grade references were left. Rebuilt 0/0/0.
