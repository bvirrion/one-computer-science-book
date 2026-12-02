# Translation score: One Computer Science Book 4, Hindi (`hi`)

| Field | Value |
|-------|--------|
| **Book** | One Computer Science Book 4, University Year 2 (`bachelor-2`) |
| **Language** | Hindi (`hi`), Devanagari, formal register (*कीजिए*) |
| **Overall score** | **88 / 100**, sampled: 20 passages (seed 1), not read in full |
| **Ship status** | **Pilot tier**: gates green; not read sentence by sentence; figure lint: 1 flag, a formula on p. 301, checked on the page |
| **Date** | 2026-11-30 |
| **Model** | `claude-haiku-5-5` (Haiku 5.5), pilot method: one headless call per section, 778 calls (translation, retries, repairs); glossary and coordinator `claude-opus-5-5` (Opus 5.5), one coordinator for the whole multi-language run of both series, no subagents |
| **Canon** | English "verified and read" (fresh Opus reader, 2026-11-21); not re-verified here. |
| **Tokens** | 778 calls, **$8.95 at list price**. Coordinator: shared, see `../one-economics-book/sources/TRANSLATION_BOOKS_1-5_ML.md` |
| **Scope** | course + solutions, 31 chapters; glossary `sources/GLOSSARY_BOOK_4_HI.md` |

## Verdict

Clear formal Hindi for university readers; C++, Rust, RISC-V and network terms stay in Latin script where Hindi courses
keep them (*lvalue*, *vtable*, *enum*, *cwnd*), and the rest are transliterated (*पॉइंटर*, *स्टैक*, *टाइम-टू-लिव*). Code
stays English: listings, outputs, and program data in figures (Rust fields `ptr`/`len`/`cap`, the street strings, the
attribute `loan`).

## Build and gates

- `build/one_computer_science_book_4_university_year_2_hi.pdf`: 635 pp (English 646). Errors 0, undefined 0, overfull 0.
  One missing-character line: ε in a listings measuring pass of ch. 23's output; both ε print on the page (checked).
- `tools/check_translation.sh bachelor-2 hi`: PASSED (code twin: 0 differ).
- `pdfsweep.py` (reference: `fr`): 5 English word types, all Dijkstra paper titles, a TLS message name and a relation attribute.

## Defects found and fixed, by class

| Class | Count | Example |
|---|---:|---|
| ε and ∅ missing in the typewriter font under XeLaTeX | ~45 | grammar outputs of ch. 22–23; `\newunicodechar` added to `onecs.sty` (Hindi and Arabic branches) |
| Code data translated in figures | 18 | *पॉइंटर / लंबाई / कैपेसिटी* for Rust's `ptr`/`len`/`cap`; *हार्बर रोड\0*; *ऋण* for `loan` |
| Prose in typewriter figures | 14 | `{\normalfont उपयोग करता है}`, `{\normalfont टेबल पॉइंटर}` |
| English words left in prose | ~120 | *laptop*, *vector*, *flush*, *release*, *solution*, *ground*, *display(s)*, *in practice*, *first committer wins* |
| Transliterated English function words | 17 | *टाइम टू लिव* → *टाइम-टू-लिव*; *… विद कॉलिज़न डिटेक्शन* → *कॉलिज़न डिटेक्शन के साथ …* |
| Numbers | 6 | *चारों सौ पंक्तियाँ* for "the 400 lines"; bit values spelled as words |
| Overfull solution paragraphs | 3 | `\sloppy` |

## Not done

- Not read in full; 20 sampled passages, the figure lint and the pdfsweep list.
