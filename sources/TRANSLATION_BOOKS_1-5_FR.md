# French pilot editions — One Computer Science Book 1–5

This run is shared with the economics series: one coordinator (the main session, `claude-opus-5-5`), Haiku 5.5 per
section (`claude-haiku-5-5`, effort medium), no subagents. **The run file of record, with the usage table, the pause rule
(+25 points, user 2026-11-26), the decisions and the sweeps, is
`../one-economics-book/sources/TRANSLATION_BOOKS_1-5_FR.md`.** The queue, the sweeps and the close script live in
`../one-economics-book/draft/pilot-fr/`.

Specific to this series:
- **Code stays English** (user, 2026-11-26): `\omcode`, `\omcodes`, `\omoutput`, `\texttt`, `\code`, and the typing
  drills (`\omdrill`, `\ompassage`, `\key`, `\omkeyboard*`) are locked by the `code` census in `tools/id_apply.py`
  and compared with the English twin by `tools/check_code_twin.py` (gate 12). `tools/test_code.sh` must stay green.
- `styles/onecs.sty` printed the word *characters* in the typing passages' header; it is now `\omnameCharacters`
  (`styles/lang/{en,fr}.tex`).
- Glossaries: `sources/GLOSSARY_BOOK_{1..5}_FR.md` (220, 353, 385, 564, 630 new lines; merged per book, 2,144 lines for
  Book 5). Year → book: grades 1–9 and `typing` → 1, grades 10–12 → 2, bachelor-1/2/3 → 3/4/5.
- Trial: grade 8 ch. 4 (see the economics run file, "Trial").

## Closed books (2026-11-26)

| Book | Years | Pages (en) | Score | Haiku calls | List price | Links fr (en) | Closed |
|---|---|---:|---:|---:|---:|---:|---|
| 1 | grade-1…9, typing | 411 (398) | 88 | 472 | $2.30 | 3,901 (3,878) | 19:55, 0/0/0 |
| 2 | grade-10…12 | 541 (523) | 88 | 614 | $4.00 | 3,908 (3,289) | 19:37, 0/0/0 |
| 3 | bachelor-1 | 543 (523) | 88 | 428 | $3.56 | 4,950 (4,087) | 19:59, 0/0/0 |
| 4 | bachelor-2 | 677 (646) | 88 | 549 | $4.88 | 4,828 (4,153) | 20:05, 0/0/0 |
| 5 | bachelor-3 | 624 (583) | 88 | 361 | $3.59 | 3,277 (2,860) | 19:51, 0/0/0 |
| **Five books** | | **2,796 (2,673)** | | **2,424** | **$18.33** | | |

Every book: `check_translation.sh` PASSED for every year, English `tools/gates.sh` green, linker `--check` clean,
short orphans 0, figure lint clean (Book 1: two flags, each a highlighted item drawn over itself as in English).
`code/` is unchanged, so `tools/test_code.sh` is the English state. Score files: `translation_scores/book_N/fr/`.
Not in the HTML reader. Uncommitted.

Repo changes besides the editions: `tools/check_outputs.py` accepts *portable* and *ordinateur* as naming the machine of
a measured output; `tools/foreach_code_lists.txt` (program data that stays English in figures); STOP lists in
`tools/term_config/book{1..5}_fr.py`.
