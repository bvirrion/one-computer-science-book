# Translation score: One Computer Science Book 4, Indonesian (`id`)

| Field | Value |
|-------|--------|
| **Book** | One Computer Science Book 4, University Year 2 (`bachelor-2`) |
| **Language** | Indonesian (`id`) |
| **Overall score** | **88 / 100**, sampled: 20 passages (seed 1, installed files), not read in full |
| **Ship status** | **Pilot tier**: gates green; not read sentence by sentence; figure lint on every captioned figure: 0 flags |
| **Date** | 2026-11-30 |
| **Model** | `claude-haiku-5-5` (Haiku 5.5), pilot method: one headless call per section, 451 calls (translation, retries and repairs); glossary and coordinator `claude-opus-5-5` (Opus 5.5), one coordinator for the whole multi-language run of both series, no subagents |
| **Canon** | English "verified and read" (fresh Opus reader, 2026-11-21); not re-verified here. No canon change. |
| **Tokens** | 451 calls, **$4.27 at list price**. Coordinator: shared, see `../one-economics-book/sources/TRANSLATION_BOOKS_1-5_ML.md` |
| **Scope** | 62 files (course + solutions); glossary `sources/GLOSSARY_BOOK_4_ID.md`; term config `tools/term_config/book4_id.py` |
| **Code** | Listings, outputs and program data in figures are the English tested files and values, byte for byte |

## Verdict

Correct, readable Indonesian for second-year university readers: *penunjuk*, *pemilik*, *automaton hingga*, *jaringan
aliran* with *sumber* and *tujuan*, *vektor jarak*, *pengelompokan*, and the networking and C++ loans the glossary keeps
(*round trip*, *slow start*, *congestion avoidance*, *by value*, *trivially copyable*, *use-after-free*). This book had
the most residue of the five: French lines carried from the French twin, and about sixty English words left in prose.

## Build and gates

- `build/one_computer_science_book_4_university_year_2_id.pdf`: 684 pp (English 646). Errors 0, undefined 0, overfull 0, missing characters 0. TeX Live 2026.
- `tools/check_translation.sh bachelor-2 id`: PASSED; `tools/gates.sh bachelor-2` green.
- Linker `--check`: every file matches; 4,631 links.
- Figure lint: 0 flags over 824 figures. NUMDIFF: 9 files, all explained (numbers written as words, *CRC-16* named).

## Defects found and fixed, by class

| Class | Count | Example |
|---|---:|---|
| French carried from the twin | 14 | *d'après le*, *Partie I --- Le modèle*, *comportement indéfini*, *défaut de cache*, *vecteur de distances*, *Sélection rapide*, a French `\foreach` label list, *préfixe* (grade 12 too) |
| English left in prose | ~60 | *exception* → *eksepsi*; *sink* → *tujuan* (as ch. 26 defines); *ground* → *lapangan*; *distance vector* → *vektor jarak*; *lemma* → *lema*; *successor* → *penerus* |
| Invented text | 1 | a Haiku meta line, *(line 230 is part of 229 above; see below)*, in place of a sentence (ch. 7) |
| Code changed | 1 | `\code{station count 3}` translated by a sweep, restored |
| Terms against the glossary | 5 | *8-way* → *8-jalur*; theorem *Max-flow min-cut* → *Aliran maksimum, potongan minimum* |
| Overfull | 2 | a TikZ node broken once more (ch. 15); `\sloppy` on one solution |

## Not done

- Not read in full; 20 sampled passages and the figure lint; three contact sheets looked at.
