# Translation score: One Computer Science Book 1, Simplified Chinese (`zh`)

| Field | Value |
|-------|--------|
| **Book** | One Computer Science Book 1, grades 1–9 (`grade-1` … `grade-9`, typing appendix) |
| **Language** | Simplified Chinese (`zh`), mainland textbook register |
| **Overall score** | **88 / 100**, sampled: 24 passages (seed 1; 3 in each of grades 1, 3, 5, 6, 7, 8, 9 and typing), not read in full |
| **Ship status** | **Pilot tier**: gates green; not read sentence by sentence; figure lint: one overlap fixed (鸡蛋 over *eggs*); the one left, eggs|eggs, is the highlight drawn over its own cell, as in English |
| **Date** | 2026-12-01 |
| **Model** | `claude-haiku-5-5` (Haiku 5.5), pilot method: one headless call per section, 339 calls (translation, retries, repairs); glossary and coordinator `claude-opus-5-5` (Opus 5.5), one coordinator for the whole multi-language run of both series, no subagents |
| **Canon** | English "verified and read" (fresh Opus reader, 2026-11-21); not re-verified here. |
| **Tokens** | 339 calls, **$1.97 at list price**. Coordinator: shared, see `../one-economics-book/sources/TRANSLATION_BOOKS_1-5_ML.md` |
| **Scope** | course + solutions of grades 1–9 and the typing appendix; glossary `sources/GLOSSARY_BOOK_1_ZH.md` |

## Verdict

Plain, correct Chinese for readers aged 6 to 15. Code stays English (user, 2026-11-26): listings, outputs, typing drills,
`\key`, file and folder names, list items in figures, example passwords. The characters keep their Latin names
(Tom 的弟弟 Leo); Python keywords name their constructs as Chinese textbooks do (for 循环, if 语句).

## Build and gates

- `build/one_computer_science_book_1_primary_middle_school_zh.pdf`: 387 pp (English 398). Errors 0, undefined 0,
  overfull 0, missing characters 0. XeLaTeX, TeX Live 2026, Fandol fonts, pinyin index.
- `tools/check_translation.sh <year> zh` for the ten years: PASSED; term links `--check` clean; `gates.sh` OK.
- `pdfsweep.py` (reference: `fr`): only kept literals are left (passwords, *kibibyte*, *integer*, ChromeOS, the 1947
  log-book quotation).

## Defects found and fixed

| Class | Count | Example |
|---|---:|---|
| Characters' names transliterated | 151 | 汤姆, 利奥, 萨米, 诺尔, 莉娜, 克洛伊 → Tom, Leo, Sami, Noor, Lina, Chloe (`sw/zhnames.py`; Kim and Ben are report-only, 金/本 being words) |
| Figure labels left in English | 6 | *Mia presses the key M*, the insertion-sort steps (*3 slides before 7*), the boot sequence, byte units, type names |
| Full-width comma before a forest/TikZ key | 2 | `[桌面，fill=black!8` printed the key; also `[开始，font=` (now fixed by `sw/zhcite.py`) |
| Program data translated | 2 | the folder *Desktop* in a tree, *eggs* in a list figure (overprinted the English cell) |
| Labels in a braced `\foreach` item | 1 | `{列表, 长度}` → `{列表、长度}` |
| Rejected sections finished by hand | 4 | sandwich steps, boot steps, typing drills (the language check now treats `\omdrill`/`\ompassage` as code) |

## Not done

- Not read in full; 24 sampled passages, the figure lint and the pdfsweep list.
