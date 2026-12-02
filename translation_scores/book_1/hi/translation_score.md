# Translation score: One Computer Science Book 1, Hindi (`hi`)

| Field | Value |
|-------|--------|
| **Book** | One Computer Science Book 1, grades 1–9 and the typing appendix (`grade-1` … `grade-9`, `typing`) |
| **Language** | Hindi (`hi`) |
| **Overall score** | **88 / 100**, sampled: 20 passages (seed 1), not read in full |
| **Ship status** | **Pilot tier**: gates green; not read sentence by sentence; figure lint: 2 flags, both drawn that way in the English (the Save-as list, a highlighted list cell) |
| **Date** | 2026-11-30 |
| **Model** | `claude-haiku-5-5` (Haiku 5.5), pilot method: one headless call per section, 523 calls (translation, retries, repairs); glossary and coordinator `claude-opus-5-5` (Opus 5.5), one coordinator for the whole multi-language run of both series, no subagents |
| **Canon** | English "verified and read" (fresh Opus reader, 2026-11-21); not re-verified here. |
| **Tokens** | 523 calls, **$2.85 at list price**. Coordinator: shared, see `../one-economics-book/sources/TRANSLATION_BOOKS_1-5_ML.md` |
| **Scope** | 75 files (course + solutions, typing appendix without solutions); glossary `sources/GLOSSARY_BOOK_1_HI.md`; term config `tools/term_config/book1_hi.py` |
| **Code** | Listings, outputs, typing drills and program data in figures (truth tables, the hello output, `ZeroDivisionError`, file names, list items, function names, the grid game's status line) are the English tested values, byte for byte; captions, prose, menus and window titles are Hindi |

## Verdict

Plain, formal Hindi for readers aged 6 to 15 (*कीजिए* in instructions), with the computing words a Hindi school uses
(*फ़ाइल*, *फ़ोल्डर*, *मेमोरी*, *स्टोरेज*, *प्रोग्राम*, *लूप*). Children's names are written in Devanagari in prose
(*मिया*, *सामी*, *टॉम*, *नूर*) and stay Latin inside program data. Haiku's faults were mostly in monospace: it
translated program data inside `\ttfamily` nodes, which lmmono cannot print (208 missing glyphs), and in figures.

## Build and gates

- `build/one_computer_science_book_1_primary_middle_school_hi.pdf`: 400 pp (English 398). Errors 0, undefined 0, overfull 0, missing characters 0. TeX Live 2026.
- `tools/check_translation.sh <year> hi`: PASSED for all ten years (code twin included); `tools/gates.sh` green.
- Linker `--check`: every file matches; 3,993 links.
- Figure lint: 2 flags, both present in every edition (drawn so in the English).

## Defects found and fixed, by class

| Class | Count | Example |
|---|---:|---|
| Devanagari inside monospace (program data translated) | 10 spans, 208 glyphs | *नमस्ते! मैं एक प्रोग्राम हूँ* back to the program's English output; Mia's party invitation (document text) moved to the normal font |
| Stray `=` glued to a line end | 37 | grade 9 ch. 2; `\begin{enumerate}=` stopped the build (`sw/eqtail.py`) |
| Truth-table headers `\|` translated in tt | 2 | restored to the English |
| `\foreach` label lists left English | ~10 | the sandwich steps, the boot steps, the type labels of grade 6 |
| Typing appendix prose left English | 23 lines | *होम रो*, *ऊपरी पंक्ति*, the AZERTY and QWERTZ captions |
| Names in Latin script in prose | 13 | *Sami* → *सामी* |
| Duplicated line / lost table cell | 2 | grade 5 ch. 1; grade 6 solutions ch. 3 |
| A French word carried into a line | 1 | grade 1 ch. 1 |

## Not done

- Not read in full; 20 sampled passages and the figure lint; contact sheets made, not read.
- Example passwords (*kettle-giraffe-snowstorm*) and the file name *untitled* stay English, as literal strings.
