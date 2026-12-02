# Translation score: One Computer Science Book 3, Hindi (`hi`)

| Field | Value |
|-------|--------|
| **Book** | One Computer Science Book 3, University Year 1 (`bachelor-1`) |
| **Language** | Hindi (`hi`) |
| **Overall score** | **88 / 100**, sampled: 20 passages (seed 1), not read in full |
| **Ship status** | **Pilot tier**: gates green; not read sentence by sentence; figure lint: 3 flags, all false (rotated labels drawn so in English; math beside text) |
| **Date** | 2026-11-30 |
| **Model** | `claude-haiku-5-5` (Haiku 5.5), pilot method: one headless call per section, 600 calls (translation, retries, repairs, twin fixes); glossary and coordinator `claude-opus-5-5` (Opus 5.5), one coordinator for the whole multi-language run of both series, no subagents |
| **Canon** | English "verified and read" (fresh Opus reader, 2026-11-21); not re-verified here. |
| **Tokens** | 600 calls, **$6.30 at list price**. Coordinator: shared, see `../one-economics-book/sources/TRANSLATION_BOOKS_1-5_ML.md` |
| **Scope** | 60 files (course + solutions); glossary `sources/GLOSSARY_BOOK_3_HI.md`; term config `tools/term_config/book3_hi.py` |
| **Code** | Listings, outputs and program data in figures (symbol tables, file names, Makefile targets, commit hashes, file contents in a merge conflict, SQL schemas, hash keys, indexed words, C keywords and types) are the English tested values, byte for byte; captions, prose and labels are Hindi (labels in a monospace style are set in the normal font) |

## Verdict

Formal university Hindi with the loanwords a Hindi computing course uses (*पॉइंटर*, *ऐरे*, *कंपाइलर*, *हीप*, *जॉइन*),
Sanskrit-derived mathematics (*आगमन*, *क्रमचय*, *अचक्रीय*), and named algorithms transliterated (*बेलमैन--फ़ोर्ड*,
*डिज्क्स्ट्रा*). The 20 sampled passages carry the English sense with math and code in order. Haiku's faults were
again in figures: it translated program data inside monospace nodes (247 missing glyphs on the first build).

## Build and gates

- `build/one_computer_science_book_3_university_year_1_hi.pdf`: 519 pp (English 523). Errors 0, undefined 0, overfull 0, missing characters 0. TeX Live 2026.
- `tools/check_translation.sh bachelor-1 hi`: PASSED (code twin included).
- Linker `--check`: every file matches what the config generates.
- `pdfsweep.py` (reference: `fr`): 9 English-only word types, each once (index words and admitted names).

## Defects found and fixed, by class

| Class | Count | Example |
|---|---:|---|
| Program data translated in figures | 14 figures, 247 glyphs + 6 in the normal font | *वापस days;* for `return days;`, *डबल* for `double`, `ratio\_डेमो.c`, *9एफडीडी*, the conflict file's *सायलेंट कोड*, the SQL schema, hash keys *कैट, द, डॉग*: all back to English |
| Prose labels in a monospace style | 6 | *(खाली)*, *मूल*, Makefile annotations: kept Hindi, set `\normalfont` |
| Sections rejected after retry, finished by hand | 2 | ch. 4 (code order), ch. 29 (tabular openers, a false hit) |
| English words left in prose | ~15 | *bytes*, *laptop*, *min-heap*, *include/exclude*, *none*, *false*, *f-string* |
| A broken character (U+FFFD) inside a word | 1 | ch. 8 *क�ॉलम* (no other in any edition) |
| Duplicated line tail; Markdown backticks around math | 1; 2 | ch. 27; ch. 13 |

## Not done

- Not read in full; 20 sampled passages, the figure lint and the pdfsweep list.
