# Pilot editions in seven languages — One Computer Science Book 1–5

The run of 2026-11-29 (`nl`, `es`, `pt`, `id`, `hi`, `ar`, `zh`, by the pilot method) is shared with One Economics Book.
Its run file, with the usage table, decisions and open defects, is
`../one-economics-book/sources/TRANSLATION_BOOKS_1-5_ML.md`. One `sources/TRANSLATION_BOOK_N_<LANG>.md` per book here.
- **Thousands left as `1,000`** in two places the French sweep missed: after a thin space (`\,3{,}600`, the regex
  refused a group preceded by `,`; fixed in `sw/thousands_fr.py`) and in printed tick labels (`xticklabels={1{,}000}`,
  skipped on purpose; new `sw/tickthou.py`, in `year.sh`). French Book 4 (2 lines) and Book 5 (9 tick lines in 6
  charts) fixed and rebuilt 2026-11-29; found by the nl bachelor-2 NUMDIFF.
