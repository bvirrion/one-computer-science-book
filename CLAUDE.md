# CLAUDE.md — one-computer-science-book

Five LaTeX books (grades 1–9, grades 10–12, University Years 1–3), 165 chapters, English first. Outline of
record: `OUTLINE.md` (approved 2026-11-19). Conventions: `CONTRIBUTING.md`; family style: `../book_style.md`.

- **State (2026-11-21):** all five English books written (2026-11-20, committed as PP-167) and then read by fresh
  readers and closed **"verified and read"** (2026-11-21): 165 chapters, 2,673 pp (398 / 523 / 523 / 646 / 583),
  each 0/0/0 with gates, code tests (C/C++ under ASan+UBSan) and term links green. The reading-run fixes are
  uncommitted.
- **Run of record:** `sources/BATCH_BOOKS_1-5.md` (one Opus 5.5 agent per book, all five at once,
  2026-11-20; "Sync decisions" and "Closed books" at its end). Traps found while writing are under
  "For the shared docs" in each `sources/book<N>/PROGRESS.md`. Per-book state: `sources/book<N>/PROGRESS.md`. Term ownership: `sources/SERIES_DEFINITIONS.md`.
- The writing run closed "verified, not read" (user, 2026-11-19); the reading run above then brought every book to
  "verified and read".
- **Fresh-reader run (2026-11-21, closed):** `sources/READ_BOOKS_1-5.md`. One Opus reader per book, all five at once,
  reported, then fixed the defects the main session confirmed: 346 found (12 major), 344 fixed, 1 rejected, 2 more found while fixing.
  Reports and Resolution tables: `sources/book<N>/READER_REPORT.md`.
- **French editions (2026-11-26), pilot method**: all five books in `fr` (`*_fr.tex`, `parts/<year>/fr/`), in one run with
  economics (run file of record `../one-economics-book/sources/TRANSLATION_BOOKS_1-5_FR.md`, this repo's
  `sources/TRANSLATION_BOOKS_1-5_FR.md`). Pilot tier, 88 each, 411/541/543/677/624 pp, 0/0/0 and gate-green
  (`tools/check_translation.sh <year> fr`, gate 12 = code twin); uncommitted, not in the HTML reader. **Code stays
  English** (user): listings, outputs, typing drills and program data in figures (`tools/foreach_code_lists.txt`) are
  byte-identical to English; Brenmoor's place names stay English.
- **Dutch editions (2026-11-29), pilot method**: all five books in `nl`, in the seven-language run with economics (run file
  of record `../one-economics-book/sources/TRANSLATION_BOOKS_1-5_ML.md`). Pilot tier, 88 each, 410/539/545/671/621 pp,
  0/0/0 and gate-green; 1,935 calls, about $15 of Haiku list price; uncommitted, not in the HTML reader. Dutch keeps
  the usual English computing terms (*commit*, *stack*, *deadlock*…), listed in the Dutch allow-list of
  `tools/check_latin_prose.py`; code stays English as in French.
- **Spanish editions (2026-11-29), pilot method**: all five books in `es`, same run. Pilot tier, 88 each,
  413/537/543/674/619 pp, 0/0/0 and gate-green; 1,773 calls, about $13 of Haiku list price; uncommitted, not in the HTML
  reader. *computadora* throughout (never *ordenador*), impersonal register even in grades 1–5 (*Obsérvese*), grade N is
  *año~N* and University Year volumes *volumen del segundo año*; *front end* / *back end* stay English as the glossary
  says. The ch. 10 trap diagram of Book 5 was re-laid out in `es`, `fr` and `nl` (it overlapped in all three).
- **Brazilian Portuguese editions (2026-11-29/30), pilot method**: all five books in `pt`, same run. Pilot tier, 88 each,
  407/538/541/673/617 pp, 0/0/0 and gate-green; 1,983 calls, about $13 of Haiku list price; uncommitted, not in the HTML
  reader. *notebook* (never *laptop*), *mouse*, *touchpad*; the glossary keeps *deadlock*, *front end* / *back end*,
  *tag*, *commit*, *log*, *one-time pad* (Portuguese allow-list in `tools/check_latin_prose.py`). Raw Unicode Greek in a
  title stops pdfTeX: write it as the English does (*função phi*).
- **Indonesian editions (2026-11-30), pilot method**: all five books in `id`, same run. Pilot tier, 88 each,
  414/544/552/684/632 pp, 0/0/0 and gate-green; 2,009 calls, about $16 of Haiku list price; uncommitted, not in the HTML
  reader. Decimal point and `\,` thousands (never *2,5* or *1.000*: `sw/deccomma.py`, `sw/dotthou.py`); the glossary
  keeps the usual loans (*round trip*, *commit*, *by value*, *hypervisor*), which `tools/check_indonesian_prose.py` reads.
  Book 4 had French carried from the French twin inside lines (`sw/frwords.py`, now clean) and needed the most hand work.
- **Hindi editions (2026-11-30), pilot method**: all five books in `hi`, same run. Pilot tier, 88 each,
  400/518/519/635/572 pp, 0/0/0 and gate-green; 3,417 calls, about $33 of Haiku list price; uncommitted, not in the HTML
  reader. C++/Rust/network terms Hindi courses keep in Latin (*lvalue*, *vtable*, *enum*, *cwnd*) are on the allow-list
  of `tools/check_hindi_prose.py`; Devanagari inside a typewriter figure goes in `{\normalfont …}` (lmmono has no
  Devanagari), and program data in figures stays English as in French. Under XeLaTeX, ε and ∅ are mapped with
  `\newunicodechar` in `onecs.sty` (Hindi and Arabic branches); the code-twin gate accepts inline spans in another
  order (Hindi word order), never added or lost ones.
- **Arabic editions (2026-11-30/12-01), pilot method**: all five books in `ar`, same run. Pilot tier, 88 each,
  389/500/498/605/537 pp, 0/0/0 and gate-green; 2,234 calls, about $25 of Haiku list price; uncommitted, not in the HTML
  reader. LuaLaTeX with babel `bidi=basic` and the bundled Noto Naskh; inline code is a left-to-right island
  (`\code` wraps itself in `\babelsublr`), Python in prose is *بايثون*, invented names (Brenmoor, Moor, Ada) stay Latin.
  Program data in figures stays English (the gate blanks a figure line identical in en/fr/ar), Arabic inside a
  typewriter node goes in `{\rmfamily …}`, and two `\foreignlanguage{arabic}` runs split across a source line inside
  one node print in the wrong order (merge them). `\code{ε}` maps to `$\varepsilon$` under LuaTeX and XeTeX (lmtt has no ε), a
  bare `^` in Arabic prose stops the build, and U+2423 has no glyph in Naskh. The CS ar entries set
  `\emergencystretch` to 6em. `tools/check_arabic_prose.py` is shared byte-for-byte with the economics repo.
- **Simplified Chinese editions (2026-12-01/02), pilot method**: all five books in `zh`, last language of the same run.
  Pilot tier, 88 each, 387/497/494/609/542 pp, 0/0/0 and gate-green; 3,225 calls, about $32 of Haiku list price (Years 2
  and 3 the dearest books of the run: Chinese word order moves formulas, so `fixsec.py --accept math-order`);
  uncommitted, not in the HTML reader. XeLaTeX + xeCJK with Fandol, pinyin index; Brenmoor names and program data stay
  Latin, code punctuation stays ASCII (never `\code{（}`); `tools/check_chinese_prose.py` is shared byte-for-byte with
  the economics repo. Two-sense words in the term-link STOP lists (溢出, 复制, 满足, 释放, 位置, …).
- **Build** with TeX Live 2026 only: `PATH=~/texlive/2026/bin/x86_64-linux:$PATH latexmk <entry>.tex`.
- **Code:** every printed listing is a file under `code/<year>/NN-slug/listings/`, every printed output is
  written by `tools/capture_output.py` and reruns byte for byte; `tools/test_code.sh <year>` runs ruff, pytest,
  C/C++ tests under ASan+UBSan, Rust tests, listing ranges and the outputs. A `# capture:` directive may sit in a
  file's first or last five lines (put it last when the printed program must start at line 1). `code/shared/` (toy machine, town, sqlrun, rv) is frozen.
- **Gates:** `tools/gates.sh <year>` (prose, structure, calibration, ledger, code references) and
  `tools/gates.sh --log <N>`.
- **CI and releases:** `.github/workflows/release.yml` (added 2026-11-21) runs on a `v*` tag and on a manual run. One
  `code` job per directory of `code/` runs `OCS_TESTS=fast tools/test_code.sh <year>` with Python 3.12, gcc/g++ 11 and
  Rust 1.97.1 (outputs are not rerun there); one `build` job per edition builds with texlive-full and checks the log
  0/0/0. On a tag, when all are green, the `release` job publishes the PDFs, each versioned and under its plain name.
  A manual run never releases. A new edition is registered in `matrix.edition` only.
- **Weekly limit:** `sources/PAUSE` stops the writers (created at 90 % of the week by default; a run may set another threshold).
- No commits; no dataset download without the user's approval; nothing personal in print (capture prints the
  account as `ada`, the machine as `laptop`); no curriculum or university names in printed text.
