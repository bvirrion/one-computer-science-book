# Translation score: One Computer Science Book 4, Simplified Chinese (`zh`)

| Field | Value |
|-------|--------|
| **Book** | One Computer Science Book 4, University Year 2 (`bachelor-2`) |
| **Language** | Simplified Chinese (`zh`), mainland textbook register |
| **Overall score** | **88 / 100**, sampled: 20 passages (seed 1), not read in full |
| **Ship status** | **Pilot tier**: gates green; not read sentence by sentence; figure lint clean (773 figures) |
| **Date** | 2026-12-02 |
| **Model** | `claude-haiku-5-5` (Haiku 5.5), pilot method: one headless call per section, 830 calls (translation, retries over five passes plus three more `run.py` rounds, redos, repairs); glossary and coordinator `claude-opus-5-5` (Opus 5.5), one coordinator for the whole multi-language run of both series, no subagents |
| **Canon** | English "verified and read" (fresh Opus reader, 2026-11-21); not re-verified here. |
| **Tokens** | 830 calls, **$9.03 at list price**: the most rejected sections of the run (Chinese word order moves formulas). Coordinator: shared, see `../one-economics-book/sources/TRANSLATION_BOOKS_1-5_ML.md` |
| **Scope** | course + solutions of University Year 2; glossary `sources/GLOSSARY_BOOK_4_ZH.md` |

## Verdict

Plain, correct university Chinese (移动构造函数, 持久树, 吸引集, 下推自动机). C++, Rust and SQL names stay English (lambda,
newtype, `std::move`, the isolation levels *read committed* …); Brenmoor's places (Bus Depot, Museum) stay English, as the
programs print them.

## Build and gates

- `build/one_computer_science_book_4_university_year_2_zh.pdf`: 609 pp (English 646). Errors 0, undefined 0, overfull 0,
  missing characters 0. XeLaTeX, TeX Live 2026, Fandol fonts, pinyin index.
- `tools/check_translation.sh bachelor-2 zh`: PASSED; term links `--check` clean (4,763 links); `gates.sh` OK.
- `pdfsweep.py` (reference: `fr`): only Dijkstra's note titles and a relation's attribute names.

## Defects found and fixed

| Class | Count | Example |
|---|---:|---|
| Sections out of line | 11 | formulas reordered by Chinese word order, a wrapped caption merged (ch. 8's problem: 7 lines shifted, rebuilt by hand) |
| Wrong-sense term links | 5 words | 满足 (*satisfies*) linked 106 times to *structure*, 释放 (*frees*) 101 times to Rust's *drop*, 位置 to *game* |
| Garbled sentence | 1 | ch. 8: "只为某个实参生成副本，被某个调用使用的实参" rewritten |
| English left | ~20 | *bytes*, *laptop*, a figure of iterator categories, *32-byte*, *grandchild*ren |
| Code reworded | 6 | `\code{vector}` added where English writes "the vector" |

## Not done

- Not read in full; 20 sampled passages, the figure lint and the pdfsweep list.
