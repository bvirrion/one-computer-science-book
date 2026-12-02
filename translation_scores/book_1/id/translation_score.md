# Translation score: One Computer Science Book 1, Indonesian (`id`)

| Field | Value |
|-------|--------|
| **Book** | One Computer Science Book 1, grades 1–9 and the typing appendix (`grade-1` … `grade-9`, `typing`) |
| **Language** | Indonesian (`id`) |
| **Overall score** | **88 / 100**, sampled: 20 passages (2 from each of the ten years, seed 1), not read in full |
| **Ship status** | **Pilot tier**: gates green; not read sentence by sentence; figure lint on every captioned figure: 2 flags, both a highlighted cell drawn twice on purpose |
| **Date** | 2026-11-30 |
| **Model** | `claude-haiku-5-5` (Haiku 5.5), pilot method: one headless call per section, 503 calls (translation, retries, repairs, and the grades 8–9 rerun after the glossary was nativised); glossary and coordinator `claude-opus-5-5` (Opus 5.5), one coordinator for the whole multi-language run of both series, no subagents |
| **Canon** | English "verified and read" (fresh Opus reader, 2026-11-21); not re-verified here. |
| **Tokens** | 503 calls, **$2.49 at list price**. Coordinator: shared, see `../one-economics-book/sources/TRANSLATION_BOOKS_1-5_ML.md` |
| **Scope** | 75 files (course + solutions, typing appendix without solutions); glossary `sources/GLOSSARY_BOOK_1_ID.md`; term config `tools/term_config/book1_id.py` |
| **Code** | Listings, outputs, typing drills (`\ompassage`) and program data in figures (`tools/foreach_code_lists.txt`) are the English tested files and values, byte for byte; captions, prose, menus and window titles are Indonesian |

## Verdict

Clear, plain Indonesian for readers aged 6 to 15, *kamu* in the text and exercises, and the computing words an
Indonesian school uses (*berkas*, *folder*, *mouse*, *laptop*, *tabel kebenaran*, *kisi*, *sandi*). The first glossary
kept too many English terms (45 entries such as *truth table*, *grid*, *cipher*, *state*); they were nativised and
grades 8–9, already translated, were run again. Loans an Indonesian programmer really uses stay English: *half adder*,
*formula* (also Indonesian), *plain pgm file*, *string*, *dictionary*. Haiku's faults were again mostly in figures:
`\foreach` label lists left English (grades 4–9), translated by hand with the words of each chapter's text.

## Build and gates

- `build/one_computer_science_book_1_primary_middle_school_id.pdf`: 414 pp (English 398). Errors 0, undefined 0, overfull 0, missing characters 0. TeX Live 2026.
- `tools/check_translation.sh <year> id`: PASSED for all ten years (code twin included); `tools/gates.sh` green.
- Linker `--check`: every file matches; 4,230 links.
- Figure lint: 2 flags (*Gambar* in the Save-as list, *eggs* in a list diagram), both a highlighted cell drawn over its own label, as in the English.

## Defects found and fixed, by class

| Class | Count | Example |
|---|---:|---|
| Glossary terms left English (first glossary) | 45 entries | *truth table* → *tabel kebenaran*; *grid* → *kisi*; grades 8–9 rerun |
| `\foreach` label lists left in English | ~15 | the boot list, the image filters, the cipher wheel's columns |
| *file teks* / *file CSV* beside *berkas* | 28 | *berkas teks* throughout |
| English words in prose | 14 | *speaker* → *pengeras suara*; *programmer* → *pemrogram* |
| Definition titles left English | 3 | *Grid* → *Kisi*; *class* → *kelas* |
| Overfull lines | 3 | `\sloppy` on paragraphs with long `\code` |
| Figure overlap | 2 | the Save-as dialog's *Folder:* label; the cipher arrow's caption, now *teks sandi, terbuka* |

## Not done

- Not read in full; 20 sampled passages and the figure lint; contact sheets made, not read.
