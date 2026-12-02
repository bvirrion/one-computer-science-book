# Translation score: One Computer Science Book 1, French (`fr`)

| Field | Value |
|-------|--------|
| **Book** | One Computer Science Book 1, grades 1–9 and the typing appendix (`grade-1` … `grade-9`, `typing`) |
| **Language** | French (`fr`) |
| **Overall score** | **88 / 100**, sampled: 20 passages (4 each from grades 2, 4, 6, 8, 9, seed 1), not read in full |
| **Ship status** | **Pilot tier**: gates green; not read sentence by sentence; every captioned figure on a contact sheet, lint checked |
| **Date** | 2026-11-26 |
| **Model** | `claude-haiku-5-5` (Haiku 5.5, effort medium), pilot method: one headless call per section, 472 calls (translation, retries and repairs); glossary and coordinator `claude-opus-5-5` (Opus 5.5), one coordinator for the ten economics and computer-science books, no subagents |
| **Canon** | English "verified and read" (fresh Opus reader, 2026-11-21); not re-verified here. |
| **Tokens** | 472 calls, prompt 2,173K + cache read 1,895K, output 3,493K (thinking 2,372K): **$2.30 at list price**. Coordinator: shared, see `../one-economics-book/sources/TRANSLATION_BOOKS_1-5_FR.md` |
| **Scope** | 75 files (course + solutions, typing appendix without solutions); glossary `sources/GLOSSARY_BOOK_1_FR.md`; term config `tools/term_config/book1_fr.py` |
| **Code** | Every `\omcode` listing, `\omoutput` output, program data in figures (CSV rows, file names, the town's book titles) is the English tested file or value, byte for byte (user decision, 2026-11-26); captions, prose, menus and window titles are French |

## Verdict

Plain, warm school French for young readers (the machine, typing, files, then Python from grade 6). The sample showed
one ungrammatical definition (*Pour \emph{cliquer}, c'est…*) and infinitive instructions with the pronoun hung on like
an imperative (*Vérifier-le*, *Corriger-la*; 18 in the CS books, 8 in economics), all fixed by a new sweep. No sense
error in the sample.

## Build and gates

- `build/one_computer_science_book_1_primary_middle_school_fr.pdf`: 411 pp (English 398). Errors 0, undefined 0, overfull 0. TeX Live 2026.
- `tools/check_translation.sh <year> fr`: PASSED for all ten years; English `tools/gates.sh` green; `tools/test_code.sh` green (no file under `code/` changed).
- Linker `--check`: every file matches. Links fr 3,901, en 3,878. *Déplacer* went to STOP outside its chapter (it linked
  a disk head's movement and a die's frequency to "copy and move files").
- Figure lint: 2 flags in 430 figures, both a highlighted list item drawn over itself (as in English).

## Defects found and fixed, by class

| Class | Count | Example |
|---|---:|---|
| `\foreach` and node labels left in English | ~40 | robot commands kept English as in turtle; *propriétaire / groupe / autres*; *4 voisins* |
| `~;` written after TikZ statements in circuit pictures | 35 lines | `tikz_semicolon.py` |
| French dialog too wide for its drawing | 1 | *Emplacement* → *Dossier*, wider *Enregistrer* button |
| Table, solution and figure overflow | 4 | `p{}` columns, `\sloppy` |
| English orphan after a complete sentence | 1 | *place back.* (the orphan gate needs more words; `short_orphans.py` now runs at every close) |
| A wrong-sense term link | 1 | *la tête doit se déplacer* linked to copy/move |

## Fixed after closing

- 2026-11-29 (pt run): grade 5 ch. 3, the example passphrases (*purple-tractor-moonlight*, *giraffe kettle snowstorm*) were English throughout; now translated in the text, the exercise and the solution alike.
