# Translation score: One Computer Science Book 5, Indonesian (`id`)

| Field | Value |
|-------|--------|
| **Book** | One Computer Science Book 5, University Year 3 (`bachelor-3`) |
| **Language** | Indonesian (`id`) |
| **Overall score** | **88 / 100**, sampled: 20 passages (seed 1), not read in full |
| **Ship status** | **Pilot tier**: gates green; not read sentence by sentence; figure lint on every captioned figure: 0 flags after one fix |
| **Date** | 2026-11-30 |
| **Model** | `claude-haiku-5-5` (Haiku 5.5), pilot method: one headless call per section, 305 calls (translation, retries and repairs); glossary and coordinator `claude-opus-5-5` (Opus 5.5), one coordinator for the whole multi-language run of both series, no subagents |
| **Canon** | English "verified and read" (fresh Opus reader, 2026-11-21); not re-verified here. No canon change. |
| **Tokens** | 305 calls, **$3.31 at list price**. Coordinator: shared, see `../one-economics-book/sources/TRANSLATION_BOOKS_1-5_ML.md` |
| **Scope** | 64 files (course + solutions); glossary `sources/GLOSSARY_BOOK_5_ID.md`; term config `tools/term_config/book5_id.py` |
| **Code** | Listings, outputs and program data in figures (record fields, UML members, grammar keywords) are the English tested files and values, byte for byte |

## Verdict

Correct, readable Indonesian for third-year university readers, with the usual Indonesian vocabulary (*penguraian*,
*pemindai leksikal*, *pengumpulan sampah*, *memori virtual*, *himpunan bagian*, *kurva eliptik*) and the many loans the
glossary keeps (*NP-complete*, *working set*, *write-ahead log*, *trap and emulate*, *hypervisor*, *commit*, *coupling*).
The faults were terms left English against the glossary (*compaction*, *subset sum*, *mutation testing*, *branch*,
*leaf*, *property test*), *komit* beside the glossary's *commit*, dot thousands in one chapter, and a bogus *Bab 3:* in a
section title.

## Build and gates

- `build/one_computer_science_book_5_university_year_3_id.pdf`: 632 pp (English 583). Errors 0, undefined 0, overfull 0, missing characters 0. TeX Live 2026.
- `tools/check_translation.sh bachelor-3 id`: PASSED; `tools/gates.sh bachelor-3` green.
- Linker `--check`: every file matches; 3,192 links.
- Figure lint: 1 flag (ch. 14, *sistem operasi guest* overflowing its box), fixed. NUMDIFF: 15 files, all explained or fixed.

## Defects found and fixed, by class

| Class | Count | Example |
|---|---:|---|
| Terms left English against the glossary | ~15 | *compaction* → *pemadatan*; *subset sum* → *jumlah himpunan bagian*; *branch* → *cabang*; *elliptic* → *eliptik* |
| Inconsistent loan spelling | 11 | *komit*/*dikomit*/*komitmen* → *commit*/*di-commit*; *hipervisor* → *hypervisor* |
| Numbers | 7 | dot thousands in ch. 15 (*181.385.789*) and ch. 13 (*1136*) → `\,` |
| Invented text | 1 | `\section{Bab 3: Ray tracing}` → `\section{Ray tracing}` |
| Figure labels | 3 | *(ch.~1)* → *(bab~1)*; *OS guest*; a legend shortened (ch. 22) |
| Overfull | 2 | `\sloppy` on two solutions with long test names |

## Not done

- Not read in full; 20 sampled passages and the figure lint; contact sheets made, not read.
