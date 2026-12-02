# Translation score: One Computer Science Book 3, Indonesian (`id`)

| Field | Value |
|-------|--------|
| **Book** | One Computer Science Book 3, University Year 1 (`bachelor-1`) |
| **Language** | Indonesian (`id`) |
| **Overall score** | **88 / 100**, sampled: 20 passages (seed 1), not read in full |
| **Ship status** | **Pilot tier**: gates green; not read sentence by sentence; figure lint on every captioned figure: 0 flags |
| **Date** | 2026-11-30 |
| **Model** | `claude-haiku-5-5` (Haiku 5.5), pilot method: one headless call per section, 382 calls (translation, retries and repairs); glossary and coordinator `claude-opus-5-5` (Opus 5.5), one coordinator for the whole multi-language run of both series, no subagents |
| **Canon** | English "verified and read" (fresh Opus reader, 2026-11-21). One canon fix made here: ch. 19 linked *merge* in *merge insertion* (Ford–Johnson) to merge sort, five times; `EXTRA_PROTECT` in `tools/term_config/book3_en.py`, English relinked and rebuilt (523 pp, 0/0/0). |
| **Tokens** | 382 calls, **$3.03 at list price**. Coordinator: shared, see `../one-economics-book/sources/TRANSLATION_BOOKS_1-5_ML.md` |
| **Scope** | 60 files (course + solutions); glossary `sources/GLOSSARY_BOOK_3_ID.md`; term config `tools/term_config/book3_id.py` |
| **Code** | Listings, outputs and program data in figures are the English tested files and values, byte for byte |

## Verdict

Correct, readable Indonesian for first-year university readers, with the usual Indonesian computing vocabulary
(*larik*, *penunjuk*, *tumpukan*, *antrean*, *simpul*, *graf*, *rekurensi*) and the loans the glossary keeps
(*header*, *linker*, *stream*, *heap*, *repository*, *commit*, *push*/*pull*, *finite-state machine*). The faults were
untranslated figure labels (a debugger step, the interpreter loop), a few terms left English (*subset*, *floating
point*, *tail call*), and figures made wider than the page by longer labels.

## Build and gates

- `build/one_computer_science_book_3_university_year_1_id.pdf`: 552 pp (English 523). Errors 0, undefined 0, overfull 0, missing characters 0. TeX Live 2026.
- `tools/check_translation.sh bachelor-1 id`: PASSED; `tools/gates.sh bachelor-1` green.
- Linker `--check`: every file matches; 4641 links.
- Figure lint: 0 flags. NUMDIFF: 10 files, all explained (numbers in words, *Buku~2* for "the second book", `1\,000`).

## Defects found and fixed, by class

| Class | Count | Example |
|---|---:|---|
| Terms left English | ~8 | *subset* → *himpunan bagian*; *floating point* → *titik mengambang*; *tail call* → *pemanggilan ekor*; *lemma* → *lema* |
| Figure labels left English | 3 | debugger step *stop* → *berhenti* (ch. 7); *fetch* → *ambil* (ch. 1); a case label (ch. 2) |
| Figures wider than the page | 3 | labels shortened in ch. 14, 21, 22 |
| Overfull paragraph | 1 | `\sloppy` (ch. 15) |
| Gate false positives (program data) | many | text-search documents, recipe tasks, control-unit states, file names, git verbs: attributions in `tools/check_indonesian_prose.py` |

## Not done

- Not read in full; 20 sampled passages and the figure lint; contact sheets made, not read.
