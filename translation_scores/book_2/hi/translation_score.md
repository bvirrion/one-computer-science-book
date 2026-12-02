# Translation score: One Computer Science Book 2, Hindi (`hi`)

| Field | Value |
|-------|--------|
| **Book** | One Computer Science Book 2, grades 10–12 (`grade-10`, `grade-11`, `grade-12`) |
| **Language** | Hindi (`hi`) |
| **Overall score** | **88 / 100**, sampled: 20 passages (seed 1; 7/7/6 by year), not read in full |
| **Ship status** | **Pilot tier**: gates green; not read sentence by sentence; figure lint: 0 overlapping words in 543 figures |
| **Date** | 2026-11-30 |
| **Model** | `claude-haiku-5-5` (Haiku 5.5), pilot method: one headless call per section, 906 calls (translation, retries, repairs, twin fixes); glossary and coordinator `claude-opus-5-5` (Opus 5.5), one coordinator for the whole multi-language run of both series, no subagents |
| **Canon** | English "verified and read" (fresh Opus reader, 2026-11-21); not re-verified here. |
| **Tokens** | 906 calls, **$6.96 at list price**. Coordinator: shared, see `../one-economics-book/sources/TRANSLATION_BOOKS_1-5_ML.md` |
| **Scope** | course + solutions of three years; glossary `sources/GLOSSARY_BOOK_2_HI.md`; term config `tools/term_config/book2_hi.py` |
| **Code** | Listings, outputs and program data in figures (URL parts, DB column names, module and variable names, file names, Python code in the halting-problem figure) are the English tested values, byte for byte; captions, prose and figure labels are Hindi |

## Verdict

Formal Hindi (*कीजिए*) with the computing words a Hindi classroom uses (*फ़ंक्शन*, *डिक्शनरी*, *लूप*, *स्टैक*,
*इन्सर्शन सॉर्ट*), Sanskrit-derived mathematics (*महत्तम समापवर्तक*, *ऋणात्मक*, *समुच्चय*). The sampled passages carry
the English sense and the code spans in order. Haiku's faults were again in monospace and in figures, plus a new one:
when shown the French line as a hint, it sometimes handed the French back.

## Build and gates

- `build/one_computer_science_book_2_high_school_hi.pdf`: 518 pp (English 523). Errors 0, undefined 0, overfull 0, missing characters 0. TeX Live 2026.
- `tools/check_translation.sh <year> hi`: PASSED for grade-10, 11, 12 (code twin included).
- Linker `--check`: every file matches what the config generates.
- `pdfsweep.py` (reference: `fr`): 3 English-only word types, all admitted (program data).

## Defects found and fixed, by class

| Class | Count | Example |
|---|---:|---|
| Devanagari inside monospace (program data translated) | 8 figures, 172 glyphs | `n in नंबर्स`, `डेटसेट टेस्ट` (module names), `ऋण.csv`, *डेफ़ gcd … वाइल … रिटर्न* in the halting-problem figure: all back to the English |
| French returned by the twin-fix step | 9 lines | *Partie II --- La borne.*, `{arrêt,boucle}`, `{autre}`, *A laissé, B pris* (tool fixed: such replies are now refused) |
| Sections rejected after retry, finished by hand | 7 | grade 11 ch. 1, 5, 9 and solutions 1, 2; grade 12 ch. 9 and 14 (a scrambled reply rebuilt line by line) |
| Overfull lines in solutions | 7 | long `\code` runs wrapped in `\sloppy` paragraphs |
| English words left in prose | ~25 | *laptop* → *लैपटॉप*, *bit/s* → *बिट/सेकंड*, URL-part labels translated in ch. 8 |
| Duplicated line | 1 | grade 12 ch. 5 |

## Not done

- Not read in full; 20 sampled passages, the figure lint and the pdfsweep list.
- Literal data (*pets* rows *Rex, dog*; *P load, Q add*; *Station--Library*) stays English, as in every edition.
