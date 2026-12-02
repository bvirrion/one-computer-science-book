# Translation score: One Computer Science Book 5, Simplified Chinese (`zh`)

| Field | Value |
|-------|--------|
| **Book** | One Computer Science Book 5, University Year 3 (`bachelor-3`) |
| **Language** | Simplified Chinese (`zh`), mainland textbook register |
| **Overall score** | **88 / 100**, sampled: 20 passages (seed 1), not read in full |
| **Ship status** | **Pilot tier**: gates green; not read sentence by sentence; figure lint clean (538 figures) |
| **Date** | 2026-12-02 |
| **Model** | `claude-haiku-5-5` (Haiku 5.5), pilot method: one headless call per section, 869 calls (translation, retries, three more `run.py` rounds, redos, repairs); glossary and coordinator `claude-opus-5-5` (Opus 5.5), one coordinator for the whole multi-language run of both series, no subagents |
| **Canon** | English "verified and read" (fresh Opus reader, 2026-11-21); not re-verified here. |
| **Tokens** | 869 calls, **$10.77 at list price**, the most of the run: compilers, computability and cryptography move formulas in Chinese word order, so many sections failed the ordered math census. Coordinator: shared, see `../one-economics-book/sources/TRANSLATION_BOOKS_1-5_ML.md` |
| **Scope** | course + solutions of University Year 3; glossary `sources/GLOSSARY_BOOK_5_ZH.md` |

## Verdict

Plain, correct university Chinese (闭包, 支配边界, 原始递归函数, 可线性化). Paper and journal titles, fault messages and
program names stay English; Brenmoor names stay Latin, as the programs print them.

## Build and gates

- `build/one_computer_science_book_5_university_year_3_zh.pdf`: 542 pp (English 583). Errors 0, undefined 0, overfull 0,
  missing characters 0. XeLaTeX, TeX Live 2026, Fandol fonts, pinyin index. The 4 `\textasciicircum invalid in math`
  warnings of ch. 2 are in the English and French builds too.
- `tools/check_translation.sh bachelor-3 zh`: PASSED; term links `--check` clean (3,689 links); `gates.sh` OK.
- `pdfsweep.py` (reference: `fr`): only paper titles and figure identifiers.

## Defects found and fixed

| Class | Count | Example |
|---|---:|---|
| Sections out of line | 15 | formulas reordered or repeated ("返回 $t$" twice), two lines shifted in ch. 8, an English chapter title in ch. 13 |
| Paper titles damaged | 2 | *Reevaluating 阿姆达尔's law*, *Smashing the Stack for Fun 与 Profit*: restored |
| Wrong-sense term links | 2 words | 溢出 (*overflow* as well as *spill*), 复制 (*copy* as well as *replication*) |
| Code punctuation | 3 | `\code{（}` for the parenthesis token in the LR solutions |
| English left | 3 | *laptop* (×2), a credits line too wide |

## Not done

- Not read in full; 20 sampled passages, the figure lint and the pdfsweep list.
