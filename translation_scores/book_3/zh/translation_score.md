# Translation score: One Computer Science Book 3, Simplified Chinese (`zh`)

| Field | Value |
|-------|--------|
| **Book** | One Computer Science Book 3, University Year 1 (`bachelor-1`) |
| **Language** | Simplified Chinese (`zh`), mainland textbook register |
| **Overall score** | **88 / 100**, sampled: 20 passages (seed 1), not read in full |
| **Ship status** | **Pilot tier**: gates green; not read sentence by sentence; figure lint clean (191 figures) |
| **Date** | 2026-12-02 |
| **Model** | `claude-haiku-5-5` (Haiku 5.5), pilot method: one headless call per section, 619 calls (translation, retries over five passes, a redo, repairs); glossary and coordinator `claude-opus-5-5` (Opus 5.5), one coordinator for the whole multi-language run of both series, no subagents |
| **Canon** | English "verified and read" (fresh Opus reader, 2026-11-21); not re-verified here. |
| **Tokens** | 619 calls, **$5.60 at list price**. Coordinator: shared, see `../one-economics-book/sources/TRANSLATION_BOOKS_1-5_ML.md` |
| **Scope** | course + solutions of University Year 1; glossary `sources/GLOSSARY_BOOK_3_ZH.md` |

## Verdict

Plain, correct university Chinese (栈帧, 数据块, 拓扑序, 退化树, 毛刺). Code stays English; the two colleagues of
ch. 2's checksum exercise are 甲 and 乙, the Chinese convention for A and B.

## Build and gates

- `build/one_computer_science_book_3_university_year_1_zh.pdf`: 494 pp (English 523). Errors 0, undefined 0, overfull 0,
  missing characters 0. XeLaTeX, TeX Live 2026, Fandol fonts, pinyin index.
- `tools/check_translation.sh bachelor-1 zh`: PASSED; term links `--check` clean (5,188 links); `gates.sh` OK.
- `pdfsweep.py` (reference: `fr`): only a quoted error message, stemming examples and program output.

## Defects found and fixed

| Class | Count | Example |
|---|---:|---|
| Wrong-sense term links | 10 words | 无符号 ("unsigned") linked to the *compiler/symbol* definition 123 times; 合并, 索引, 分支, 状态, 实现, 终止, 规模, 深度, 转移 now linked only in their own chapter (`book3_zh.py` STOP): 5,592 links down to 5,188 |
| Invented figure text | 6 | ch. 9's commit graph nodes `{3e49}` became `{提交 \\3e49}`, which broke the build |
| Labels changed | 3 | (ii), (iii) became ②, ③, which Latin Modern cannot print |
| Sections out of line | 5 | four realigned by hand (a missing *neighbours* clause in ch. 24's definition of degree), one redone |
| Full-width punctuation inside code | 3 | `SELECT $A_1$，...` |
| English left | ~20 | *bytes*, *bits*, *laptop*, an English index entry, ch. 24's dinner tasks (*boil*, *chop*, …) in a solution |

## Not done

- Not read in full; 20 sampled passages, the figure lint and the pdfsweep list.
