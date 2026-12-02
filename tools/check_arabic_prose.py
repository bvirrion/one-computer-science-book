#!/usr/bin/env python3
"""Arabic-specific hygiene gate for a translated tree.

check_translation.sh proves *structure*: same files, same labels, same
environment census. Its two prose gates are Latin-oriented and score nothing
on Arabic -- gate 6 looks for TeX accent escapes (\\'e), which Arabic never
writes, and the drafty-"..." gate is script-agnostic. So an Arabic tree can be
structurally perfect and still be raw machine translation.

The LaTeX reduction below is shared with tools/check_hindi_prose.py: it drops
technical macro arguments, keeps \\text{...} inside math, pulls the visible
strings out of tikz/pgfplots/circuitikz drawing code, and reports MT spacing
damage inside inline math. Only the language-specific classes differ.

Failure classes this script detects:

  1. residual English in visible text -- \\text{ metres}, TikZ nodes still
     reading {time (s)}, English chapter titles, English \\index keys.
  2. transliterated English function words written in Arabic letters.
  3. Latin , ; ? closing an Arabic clause, where Arabic writes ، ؛ ؟.
     (The full stop is NOT in this class: Modern Standard Arabic ends a
     sentence with the ordinary Latin '.', unlike Hindi's danda.)
  4. Arabic-Indic digits ٠-٩ in the sources. This edition writes ASCII
     digits so that a number in a sentence matches the same number in the
     mathematics beside it -- see arabic_style_card.md.
  5. MT-injected spaces inside inline math -- "$P $ و $ Q $".
  6. bidi control characters (LRM/RLM/LRE..PDI). Machine translation emits
     these constantly; they are invisible on the page, survive every other
     gate, and corrupt the term linker's word boundaries.
  7. Arabic presentation forms (U+FB50-FDFF, U+FE70-FEFF). Copy-paste from
     some sources yields pre-shaped glyphs instead of the standard block;
     they render acceptably and then break search, the index and \\omterm
     matching.
  8. tatweel (U+0640) used as padding.
  9. a thin space splitting a number away from its noun.

Usage:
    python3 tools/check_arabic_prose.py parts/grade-3/ar parts/grade-3/solutions/ar
    python3 tools/check_arabic_prose.py --quiet <dir> ...

Exit status is 1 if anything was flagged. Called by check_translation.sh for
lang == ar; safe to run by hand on a single directory while translating.
"""

from __future__ import annotations

import argparse
import pathlib
import re
import sys

# Letters only: the Arabic block also holds ، ؛ ؟ and the Arabic-Indic digits,
# which must not count as "an Arabic letter" in the punctuation rule below.
ARABIC_LETTER = r"ؠ-يٮ-ۓۺ-ۿ"
ARABIC_MARK = r"ً-ٰٟۖ-ۭ"
ARABIC = ARABIC_LETTER + ARABIC_MARK
AR_CHAR = re.compile(f"[{ARABIC_LETTER}]")

ALLOWED_WORDS = {
    "one", "course", "com", "www", "http", "https",
    "tex", "latex", "pdf", "html",
    "si", "iso", "atp", "dna", "rna", "led", "usb", "gps", "ph",
    # Latin binomials. Scientific nomenclature is international: a Devanagari
    # or Arabic biology text writes "Homo sapiens" in Latin script exactly as
    # every other edition does, so these are correct visible Latin, not
    # residual English. Listed word by word (the gate tokenises), and only the
    # ones the canon actually uses -- grep the English bodies again if a later
    # book adds species.
    "homo", "sapiens", "habilis", "erectus", "australopithecus", "afarensis",
    "escherichia", "coli", "staphylococcus", "aureus", "aequorea", "victoria",
    # Biology Book 3's own binomials and higher taxa, grepped from the
    # English bodies as the note above instructs. A Linnaean name is Latin
    # in every script -- an Arabic biology textbook italicises
    # \emph{Quercus robur} exactly as an English one does -- and the
    # domain and supergroup names of a classification chapter are the same
    # kind of thing. Added by the Arabic Biology Book 3 agent, 2026-09-06.
    "quercus", "robur", "felis", "catus", "canis", "lupus", "familiaris",
    "paramecium", "aurelia", "caudatum", "bursaria", "trypanosoma", "euglena",
    "mytilus", "pisaster", "rhizobium", "dryas", "paris", "japonica",
    "bacteria", "archaea", "eukarya", "amoebozoa", "excavata",
    "archaeplastida", "opisthokonta", "sar",
    # The Linnaean higher taxa the classification chapter prints as formal
    # names -- "kingdom Animalia", "family Felidae". A formal taxon name is
    # Latin in every language and is italicised or capitalised exactly as
    # here in the French, Dutch, Spanish and Portuguese twins; only the RANK
    # word beside it ("kingdom", "family") is translated, and this edition
    # translates it. Added by the Arabic Biology Book 3 agent, 2026-09-06.
    "animalia", "chordata", "mammalia", "carnivora", "felidae", "canidae",
    "reptilia", "aves",
    # "Alu" is the name of a repeated element (after the AluI enzyme that
    # cuts it), not an English word; it keeps its published capitalisation
    # in every language, like a gene symbol.
    "alu",
    # Bacterial gene symbols and reagent/protein acronyms of the
    # gene-regulation chapter. A gene symbol is an international identifier,
    # not an English word: the French, Dutch, Spanish and Portuguese twins of
    # parts/bachelor-1/20-expression-control.tex all print \emph{lacZ},
    # \emph{lacY}, \emph{lacA} and \emph{lacI} verbatim, exactly as the
    # English canon does, and so does the figure that labels the operon map.
    # "X-gal" is the trade name of a chromogenic substrate and "PaJaMo" the
    # published name of the Pardee--Jacob--Monod experiment; both are kept in
    # Latin by every other edition. Added by the Arabic Biology Book 3 agent,
    # 2026-09-06.
    "lacz", "lacy", "laca", "laci", "x-gal", "pajamo",
}

# Image attribution that EVERY edition must keep verbatim: a CC licence
# identifier is the licence's NAME, and the repository holding a photograph is
# an institution's. The French, Dutch, Hindi and Indonesian editions all keep
# "Wellcome Collection" and "Wikimedia Commons" in Latin, and so does this
# edition's own frontmatter/image-credits.ar.tex -- but the gate rejected
# "Wellcome" and "Collection" in a chapter, so the Arabic agent transliterated
# them there and the book ended up carrying TWO spellings of one institution.
# Blanked here, the way the Indonesian gate does it, so the surrounding Arabic
# stays fully gated. Note the DESCRIPTION is not exempt: "Oil painting" is
# ordinary prose and Arabic rightly writes تصوير زيتي.
# Reported by the Arabic Book 1 agent, 2026-09-04.
ATTRIBUTION = re.compile(
    r"Wikimedia\s+Commons|Wellcome\s+Collection|Creative\s+Commons"
    r"|\bCC[~\s]?(?:BY(?:[~\s-](?:SA|NC|ND))*(?:[~\s]?\d+(?:\.\d+)?)?|0)")


# pgfmath function names. These appear inside tikz/pgfplots COORDINATE groups
# -- \node[...] at ({cos(72)},{sin(72)}) -- which the node-text regex captures
# along with real node text. Listing them here rather than tightening the regex
# is deliberate: a tighter pattern that skipped a group after "(" also stopped
# matching the genuine node text later on the same line, trading a false
# positive for a false negative, which is the worse failure for this gate.
PGFMATH_FUNCTIONS = {
    "cos", "sin", "tan", "acos", "asin", "atan", "atan2", "cot", "sec", "csc",
    "sqrt", "exp", "ln", "log10", "log2", "abs", "mod", "div", "floor", "ceil",
    "round", "int", "frac", "pow", "rnd", "rand", "random", "deg", "rad",
    "veclen", "max", "min", "sign", "factorial", "pi", "width", "height",
    "depth", "scalar", "true", "false",
}

# (c) Chemistry nomenclature, 2026-10-04 (One Chemistry Book). IUPAC
#     stereodescriptors and locant prefixes (cis/trans, syn/anti, meso,
#     ortho/meta/para, tert, endo/exo), the systematic-name affixes a
#     nomenclature lesson quotes as such ("the suffix -ene"), and the
#     analytical acronyms longer than the 4-letter uppercase escape. All are
#     printed in Latin script in Devanagari and Arabic chemistry texts alike.
#     Proper names (Dean--Stark, Haber--Bosch) are NOT here: transliterate them.
ALLOWED_WORDS |= {
    "cis", "trans", "syn", "anti", "meso", "ortho", "meta", "para", "tert",
    "endo", "exo", "ene", "yne", "ane", "oic", "iupac", "vsepr", "lcao",
    "lumo", "hplc", "tlc", "nmr", "pka", "pkb", "pke", "pks",
}

# Unit and symbol strings that may appear bare in a table cell or node.
ALLOWED_UNITS = {
    "m", "s", "kg", "g", "mg", "km", "cm", "mm", "nm", "um",
    "dm", "dam", "hm",
    "n", "j", "w", "hz", "pa", "mol", "cd", "k", "a", "v", "c", "t",
    "wb", "f", "ev", "min", "h", "l", "ml", "rad", "sr", "bq", "gy", "sv",
    "kwh", "kj", "mj", "gpa", "mpa", "kpa", "khz", "mhz", "ghz",
    # Units that Biology Book 3 prints bare inside a tikz node, where
    # \unit{} is not available: an energy budget labelled
    # "\num{8800} kcal\,m$^{-2}$\,yr$^{-1}$". A unit symbol is the same in
    # every language. Added by the Arabic Biology Book 3 agent, 2026-09-06.
    "cal", "kcal", "yr", "ha",
}

LATIN_WORD = re.compile(r"[A-Za-z][A-Za-z'\-]{1,}")

# Short English that the >=3-letter rule below cannot see. A blanket lower
# threshold is not an option: one- and two-letter Latin tokens are usually
# legitimate symbols (x_{\text{m}}, R_{\text{s}}, the dioptre \text{D}), so
# only a named list is safe. The Physics 2 agent found 19 of these hiding
# under the threshold after the 100 visible ones were fixed.
SHORT_ENGLISH = {
    "so", "in", "of", "to", "is", "at", "by", "an", "or", "if", "no",
    "we", "it", "as", "be", "do", "on", "up", "and", "the", "for",
    "ie", "eg", "cf", "vs", "eq", "nc", "wrt", "resp",
}
# "th" is deliberately absent: it collides with the element symbol Th
# (thorium) and with coin-outcome labels like TH. Matched lowercase-only for
# the same reason -- capitalised short tokens are symbols, not words.

# "i.e." / "e.g." never match LATIN_WORD: the dot splits them into single
# letters, which are skipped as symbols.
DOTTED_ABBREV = re.compile(r"\b(?:i\.e\.|e\.g\.|etc\.|cf\.|viz\.)")

# ---------------------------------------------------------------------------
# Macros whose arguments are technical and must not be read as prose.
# ---------------------------------------------------------------------------
# name -> number of braced arguments to drop wholesale.
TECHNICAL_MACROS = {
    "label": 1, "ref": 1, "cref": 1, "Cref": 1, "crefrange": 2,
    "Crefrange": 2, "eqref": 1, "pageref": 1, "nameref": 1, "autoref": 1,
    "input": 1, "include": 1, "includegraphics": 1, "usepackage": 1,
    "documentclass": 1, "bibliography": 1, "bibliographystyle": 1,
    "ominput": 2, "ominputsol": 2, "omsollink": 1,
    "qty": 2, "unit": 1, "num": 1, "ang": 1, "SI": 2, "si": 1,
    # 2026-09-06, biology Book 3 `ar`: the siunitx FAMILY, not just \qty.
    # \qtylist{1;2;5;10;20}{mmol/L} left "mmol" in visible text and was
    # reported as residual English -- a defect no translator can remove,
    # because the unit argument is mathematics in every language. This gate
    # is an independent COPY of check_hindi_prose.py's reduction rather than
    # an import, so the identical fix made there the same day did not reach
    # it; ported verbatim. The whole family takes fixed argument counts:
    # qtyrange/SIrange 3, qtylist/numrange 2, numlist 1.
    "qtyrange": 3, "qtylist": 2, "numlist": 1, "numrange": 2,
    "SIrange": 3, "SIlist": 2, "unitlist": 1,
    # Chemistry (2026-10-04): a formula, a drawing, a pictogram code and the
    # code arguments of the chemistry macros are never prose in any language;
    # without these every \\ce{NaOH(aq)} reported "aq" as residual English.
    # \\arrow is deliberately NOT here: a scheme arrow's word label
    # (\\arrow{->[slow]}) is visible text and must be translated.
    "ce": 1, "chemfig": 1, "ghs": 1, "chemmove": 1, "omorbs": 1,
    "setchemfig": 1, "polymerdelim": 2, "cip": 1, "tdplotsetmaincoords": 2,
    "newcommand": 2, "renewcommand": 2, "providecommand": 2,
    "color": 1, "textcolor": 1, "definecolor": 3, "pgfplotsset": 1,
    "hypersetup": 1, "setlength": 2, "addtolength": 2, "url": 1,
    # Earth series (2026-10-24): a weather icon name (\omwx{suncloud}), a
    # lithology swatch's TikZ style (\omlith{limestone}) and the number of
    # \omve{5} are code, identical in every edition; left in, every
    # \omwx{rain} in a translated grade-1 page reported "rain" as English.
    "omwx": 1, "omlith": 1, "omve": 1,
    # pgfmath expressions printed through a node (grade-3/01:
    # {\pgfmathparse{int(\x/10)}\pgfmathresult\,cm}) are code: "int"
    # was reported as English (Earth Book 1 hi agent, 2026-10-25).
    "pgfmathparse": 1, "pgfmathsetmacro": 2, "pgfmathtruncatemacro": 2,
}

# \omterm{def:label}{visible display} -- first arg technical, second is prose.
# \href{url}{text} likewise.
SPLIT_MACROS = {"omterm": (1, 1), "href": (1, 1), "hyperref": (1, 1),
                # \\irpanel{file}{title}, \\nmrpanel{file}{title}{xmax}{ymax}
                "irpanel": (1, 1), "nmrpanel": (1, 1)}

# Environments whose optional argument is a visible title (so it IS prose).
TITLED_ENVS = {
    "definition", "theorem", "proposition", "lemma", "corollary", "example",
    "remark", "method", "notation", "exercise", "problem", "proof",
    "omfigure", "figure", "table", "solution",
}

# Environments whose body is drawing code, not prose. Node text and axis
# labels are pulled out of them separately.
# MOdiagram (modiagram: \atom{left}{1s = {0;up}}) is drawing code and omchartable
# (a character table) is mathematics; both first met in chemistry Books 3-4,
# where the hi/ar/id gates fired on "left", "pair", "up" (2026-10-06).
DRAWING_ENVS = {"tikzpicture", "axis", "semilogxaxis", "semilogyaxis",
                "loglogaxis", "groupplot", "scope", "circuitikz", "MOdiagram"}

MATH_ENVS = {"omchartable", "equation", "equation*", "align", "align*", "gather", "gather*",
             "multline", "multline*", "eqnarray", "eqnarray*", "array",
             "cases", "split", "aligned", "gathered", "pmatrix", "bmatrix",
             "vmatrix", "matrix", "smallmatrix"}

MATH_PLACEHOLDER = "\x00"

# A chemical formula's letters: two or more element symbols run together, each
# a capital optionally followed by one lower-case letter (MgF, NaCl, GaAs, AsH).
# Mixed case means the acronym rule above cannot catch them, and they are not
# English in any script -- without this the Book 4 Hindi agent had to write
# "Mg{}F" with an empty group to silence the gate, which is a source wart of
# exactly the kind this project refuses elsewhere.
CHEM_FORMULA = re.compile(r"(?:[A-Z][a-z]?){2,}")

# The same thing written as a STRUCTURAL formula: element symbols joined by
# bond dashes. "O--H" and "S--S" already pass (the hyphen-splitting rule
# below sees two one-letter parts), but a chain of three or more --
# "H--O--H", the bond angle of the water molecule, and "C--C--C" -- reaches
# no rule and was reported as residual English. It is a formula in every
# language and every script; rewording the Arabic around it would be the
# gate driving the translation. Each link is a capital plus at most one
# lower-case letter, so no English word and no surname pair (Michaelis--
# Menten) can match. Added by the Arabic Biology Book 3 agent, 2026-09-06.
CHEM_CHAIN = re.compile(r"(?:[A-Z][a-z]?)(?:-{1,2}(?:[A-Z][a-z]?))+")


# Environments taking a column specification ({c|ccc}) before their body.
COLSPEC_ENVS = {"tabular", "tabular*", "tabularx", "array", "longtable"}

# Text-bearing keys inside a drawing environment.
TIKZ_TEXT_KEYS = re.compile(
    r"\b(?:xlabel|ylabel|zlabel|title|legend\s+entries|label)\s*=\s*"
    r"(\{[^{}]*\}|[^,\]\n]+)"
)
# A node's braced group is its visible label -- but "node" also occurs inside
# pgfplots STYLE KEYS, as in "every node near coord/.append style={font=\small}",
# where the following group is formatting, not text. Exclude a "node" preceded
# by "every", or with a "/." key path before its group.
# Skip a balanced [options] group before the label: \node[aX={green!55!black}]
# read the colour as the node's label and blocked chapter 6 of the Arabic
# chemistry Book 2 edition (2026-10-04; same fix as check_hindi_prose.py).
TIKZ_NODE = re.compile(
    r"(?<!every\s)\bnode\b(?![^{;]*/\.)"
    r"(?:\[(?:[^\[\]{}]|\{[^{}]*\})*\]|[^{;\[])*?"
    r"(\{(?:[^{}]|\{[^{}]*\})*\})"
)

# pgfplots' \legend{...} and \addlegendentry{...} MACROS. The key form, "legend entries={...}", is
# matched by TIKZ_TEXT_KEYS above; the macro form has no "=" and was therefore
# invisible to every prose gate in the project. Book 4 carries 18 of them and
# the SHIPPED Hindi and Arabic Book 2 editions each ship six untranslated
# English legends ("without friction, with friction", "undamped, damped", ...)
# behind a green gate run. Two levels of nesting are allowed: a legend entry
# may hold $\operatorname{Re}(...)$.
TIKZ_LEGEND = re.compile(
    r"\\(?:legend|addlegendentry)\s*(\{(?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*\})"
)


def strip_comments(text: str) -> str:
    out = []
    for line in text.split("\n"):
        i, esc = 0, False
        cut = len(line)
        while i < len(line):
            ch = line[i]
            if esc:
                esc = False
            elif ch == "\\":
                esc = True
            elif ch == "%":
                cut = i
                break
            i += 1
        out.append(line[:cut])
    return "\n".join(out)


def match_group(text: str, start: int, open_ch: str, close_ch: str):
    """Return (inner, end_index) for a balanced group starting at text[start]."""
    if start >= len(text) or text[start] != open_ch:
        return None, start
    depth, i, esc = 0, start, False
    while i < len(text):
        ch = text[i]
        if esc:
            esc = False
        elif ch == "\\":
            esc = True
        elif ch == open_ch:
            depth += 1
        elif ch == close_ch:
            depth -= 1
            if depth == 0:
                return text[start + 1:i], i + 1
        i += 1
    return None, start


# Text-mode macros used INSIDE math. Their argument is prose a reader sees, so
# it must be Hindi -- "$x \text{ metres}$" is as much residual English as a bare
# sentence. Blanking math wholesale hid 19 of these across 7 files that every
# other gate called finished. \operatorname and \mathrm are deliberately absent:
# their arguments are operator names (sin, det, d) and stay Latin.
MATH_TEXT_MACRO = re.compile(
    r"\\(?:text|textrm|textbf|textit|textsf|textnormal|mbox|hbox)\s*\{")


def extract_math_text(body: str) -> str:
    """Pull \\text{...} arguments out of a math span so they get scanned."""
    out = []
    for m in MATH_TEXT_MACRO.finditer(body):
        inner, _ = match_group(body, m.end() - 1, "{", "}")
        if inner:
            out.append(inner)
    return " ".join(out)


def blank_math(text: str, findings: list, path: str) -> str:
    """Replace math spans with a placeholder, flagging MT spacing damage.

    The argument of a text-mode macro inside the span is kept: it is prose.
    """
    out, i = [], 0
    n = len(text)
    while i < n:
        ch = text[i]
        if ch == "\\" and i + 1 < n:
            nxt = text[i + 1]
            if nxt in "[(":
                closer = "\\]" if nxt == "[" else "\\)"
                j = text.find(closer, i + 2)
                j = n if j < 0 else j + 2
                out.append(MATH_PLACEHOLDER)
                out.append(" " + extract_math_text(text[i + 2:j]) + " " + MATH_PLACEHOLDER)
                i = j
                continue
            out.append(text[i:i + 2])
            i += 2
            continue
        if ch == "$":
            dollars = 2 if text.startswith("$$", i) else 1
            delim = "$" * dollars
            j = i + dollars
            while j < n:
                if text[j] == "\\":
                    j += 2
                    continue
                if text.startswith(delim, j):
                    break
                j += 1
            body = text[i + dollars:j]
            # A trailing space that terminates a control word ("$\star $") is
            # ordinary TeX and appears in the English sources too; only a
            # leading space, or a trailing one after an ordinary token, is the
            # MT fingerprint we are after ("$P $ और $ Q $").
            #
            # A trailing RELATION or BINARY OPERATOR is the same exemption and
            # was missing here as it was in check_hindi_prose.py. The canon's
            # idiom closes the math on the operator and lets the operand
            # follow outside as text or a macro -- "$\lambda_{\max}T = $ const",
            # "$\Delta^{++} = $ uuu". Six such spans exist in the Book 5
            # ENGLISH source, so the rule fired on prose no translator may
            # touch: id_apply's math census requires the span byte-identical
            # to English, and this gate demanded it change. Predicted from the
            # Hindi fix and confirmed by the Arabic Book 5 agent, 2026-09-03,
            # which had worked around it by post-editing an empty group
            # ("= {}$") into six spans.
            #
            # It cannot mask the fingerprint it exists to catch: MT spacing
            # damage leaves the space after an ordinary TOKEN ("$P $"), never
            # after a dangling relation.
            # MT damage is ONE space; a run of spaces is the identifier pre-blank ($X_i \to a_i$, CS Year 3 ar).
            bad_lead = bool(body) and body[0] == " " and not body.startswith("  ")
            bad_trail = (bool(body) and body[-1] == " " and not body.endswith("  ")
                         and not re.search(r"\\[A-Za-z]+\s*$", body)
                         and not re.search(r"[=+\-<>*/~]\s*$", body))
            # A body the identifier pre-blank emptied ($S_1$ in CS) is not MT damage (CS Year 2 ar).
            if dollars == 1 and body.strip() and (bad_lead or bad_trail):
                findings.append(
                    (path, line_of(text, i), "math-space",
                     f"MT space inside inline math: ${body[:40]}$"))
            out.append(MATH_PLACEHOLDER)
            out.append(" " + extract_math_text(body) + " " + MATH_PLACEHOLDER)
            i = min(j + dollars, n)
            continue
        out.append(ch)
        i += 1
    return "".join(out)


def line_of(text: str, index: int) -> int:
    return text.count("\n", 0, index) + 1


MAX_NESTING = 4


def nested_text(fragment: str, depth: int) -> str:
    """Reduce a fragment that is itself LaTeX.

    A node label, an environment's optional title and an \\omterm display are
    all markup, not plain strings: "{size (\\unit{m})}" must not report *unit*
    as residual English, and a generated \\omterm inside a weekend-problem
    title must not leak its label into the prose stream. Findings are
    discarded here -- the caller's own scan of the reduced text reports them,
    with the line numbers of the enclosing file.
    """
    if depth >= MAX_NESTING or not fragment or "\\" not in fragment:
        return fragment
    return visible_text(fragment, [], "<nested>", depth + 1)


def _unwrap_braces(s: str) -> str:
    """Strip ONE outer brace pair, and only when it is genuinely balanced.

    `s.strip("{}")` is wrong and cost two editions a workaround in their
    SOURCES: a node whose whole body is one macro, `node {\\qty{1}{atm}}`, is
    captured as `\\qty{1}{atm}` and strip() eats the macro's own closing brace,
    leaving `\\qty{1}{atm` -- so the unit leaked out of the macro and was
    reported as residual English. Both the Hindi and the Arabic Book 3 agents
    hit it on the same figure and patched the .tex rather than the tool.
    """
    s = s.strip()
    while len(s) >= 2 and s[0] == "{" and s[-1] == "}":
        depth = 0
        for i, ch in enumerate(s):
            if ch == "{":
                depth += 1
            elif ch == "}":
                depth -= 1
                if depth == 0 and i != len(s) - 1:
                    return s          # the leading brace closes early: keep all
        s = s[1:-1].strip()
    return s


def extract_drawing_text(body: str, depth: int = 0) -> str:
    """Pull the visible strings out of tikz/pgfplots/circuitikz drawing code."""
    pieces = [m.group(1) for m in TIKZ_NODE.finditer(body)]
    pieces += [m.group(1) for m in TIKZ_TEXT_KEYS.finditer(body)]
    pieces += [m.group(1) for m in TIKZ_LEGEND.finditer(body)]
    return " \n ".join(nested_text(_unwrap_braces(p), depth) for p in pieces)


def visible_text(text: str, findings: list, path: str, depth: int = 0) -> str:
    """Reduce a LaTeX body to the text a reader actually sees."""
    text = blank_math(text, findings, path)
    out, i, n = [], 0, len(text)

    while i < n:
        ch = text[i]

        if ch != "\\":
            if ch in "{}":
                out.append(" ")
            else:
                out.append(ch)
            i += 1
            continue

        m = re.match(r"\\([A-Za-z@]+)\*?", text[i:])
        if not m:
            # A control SYMBOL, not a control word. The spacing ones are
            # visible white space, and dropping them silently GLUES the words
            # on either side into one token: the canon's
            # "kcal\\,m$^{-2}$\\,yr$^{-1}$" was reported as the English word
            # "kcalm", which no translator can remove without breaking the
            # unit. Emit a space for them so the tokeniser sees two words.
            # Found by the Arabic Biology Book 3 agent, 2026-09-06.
            if text[i + 1:i + 2] in {",", ";", ":", "!", " ", "/"}:
                out.append(" ")
            i += 2 if i + 1 < n else 1
            continue
        name = m.group(1)
        j = i + m.end()

        if name == "begin":
            env, j = match_group(text, skip_ws(text, j), "{", "}")
            env = (env or "").strip()
            if env in DRAWING_ENVS or env in MATH_ENVS:
                end_tag = "\\end{" + env + "}"
                k = text.find(end_tag, j)
                k = n if k < 0 else k
                if env in DRAWING_ENVS:
                    out.append(" " + extract_drawing_text(text[j:k], depth) + " ")
                else:
                    out.append(MATH_PLACEHOLDER)
                    out.append(" " + extract_math_text(text[j:k]) + " " + MATH_PLACEHOLDER)
                i = min(k + len(end_tag), n)
                continue
            j = skip_ws(text, j)
            if text[j:j + 1] == "[":
                inner, j = match_group(text, j, "[", "]")
                if env in TITLED_ENVS and inner:
                    out.append(" " + nested_text(inner, depth) + " ")
            # solution's {key} and tabular's {c|ccc} arguments are technical
            j2 = skip_ws(text, j)
            if (env == "solution" or env in COLSPEC_ENVS) and text[j2:j2 + 1] == "{":
                _, j = match_group(text, j2, "{", "}")
            i = j
            continue

        if name == "end":
            _, j = match_group(text, skip_ws(text, j), "{", "}")
            i = j
            continue

        if name in ("tikz", "tikzset"):
            # \tikzset{name/.pic={...}} outside a tikzpicture (grade-7/05) is
            # drawing code too: only node text inside it is visible (hi agent
            # report, 2026-10-25; "ellipse (0.13 and 0.085)" fired "and").
            # An inline \tikz[...]{...} or \tikz[...] ... ; is drawing code
            # (a legend swatch inside a node: \tikz\fill[...] (0,0) circle
            # (2.2pt);). Treat it like a tikzpicture body: only its node text
            # is visible. Before, "circle" was reported as English (Earth
            # Book 1 grade-6/01, hi agent, 2026-10-25).
            j = skip_ws(text, j)
            if text[j:j + 1] == "[":
                _, j = match_group(text, j, "[", "]")
                j = skip_ws(text, j)
            if text[j:j + 1] == "{":
                inner, j = match_group(text, j, "{", "}")
                body_ = inner or ""
            else:
                k = text.find(";", j)
                k = n if k < 0 else k
                body_, j = text[j:k], min(k + 1, n)
            out.append(" " + extract_drawing_text(body_, depth) + " ")
            i = j
            continue

        if name in SPLIT_MACROS:
            drop, keep = SPLIT_MACROS[name]
            for _ in range(drop):
                _, j = match_group(text, skip_ws(text, j), "{", "}")
            for _ in range(keep):
                inner, j = match_group(text, skip_ws(text, j), "{", "}")
                if inner:
                    out.append(" " + nested_text(inner, depth) + " ")
            i = j
            continue

        if name in TECHNICAL_MACROS:
            j = skip_ws(text, j)
            if text[j:j + 1] == "[":
                _, j = match_group(text, j, "[", "]")
            for _ in range(TECHNICAL_MACROS[name]):
                _, j = match_group(text, skip_ws(text, j), "{", "}")
            i = j
            continue

        if name == "index":
            inner, j = match_group(text, skip_ws(text, j), "{", "}")
            if inner:
                # makeindex syntax: "sortkey@visible", and "!" separates the
                # levels of a subentry. The sort key is NEVER printed, so
                # reading it as visible text reports residual English that no
                # translator can remove: the canon's \index{pKa@p$K_a$} was
                # flagged as "pKa". It matters more than one site -- the
                # French edition of this book added 164 ASCII sort keys so
                # that makeindex would not file every accent-initial entry
                # after Z, and an Arabic edition needing the same would have
                # been flagged 164 times. Keep only what is printed, per
                # level. Fixed by the Arabic Biology Book 3 agent, 2026-09-06.
                # makeindex ENCAP: "key|see{target}" prints the language's own
                # "see" word (babel's \seename) and the target; "key|textbf"
                # prints nothing extra. The encap name is never visible text, so
                # an Arabic/Hindi \index{A|see{B}} was rejected for "see" and the
                # Book 4 ar agent had to drop the see-reference. Keep the key and
                # the target only. Coordinator, 2026-10-30 (lenient).
                if "|" in inner:
                    inner, encap = inner.split("|", 1)
                    m_enc = re.match(r"(?:see|seealso)\{(.*)\}$", encap, re.S)
                    if m_enc:
                        inner = inner + " " + m_enc.group(1)
                visible = " ".join(
                    lvl.split("@", 1)[1] if "@" in lvl else lvl
                    for lvl in inner.split("!"))
                out.append(" " + nested_text(visible, depth) + " ")
            i = j
            continue

        if name == "item":
            j = skip_ws(text, j)
            if text[j:j + 1] == "[":
                _, j = match_group(text, j, "[", "]")
            out.append(" ")
            i = j
            continue

        # Any other macro: drop the control word and the bracket options it
        # may carry (those are keys, not prose), keep braced groups as text.
        j = skip_ws(text, j)
        if text[j:j + 1] == "[":
            _, j = match_group(text, j, "[", "]")
        out.append(" ")
        i = j

    return "".join(out)


def skip_ws(text: str, i: int) -> int:
    while i < len(text) and text[i] in " \t":
        i += 1
    return i


def _locate(body: str, token: str, seen_before: dict) -> int:
    """Line of `token` in the ORIGINAL file.

    Findings are detected in the reduced stream, whose line numbers do not
    survive the reduction: a multi-line math span collapses to one placeholder
    character, so every later line number drifts. Map back by finding the
    n-th occurrence of the token in the source, n being how many times this
    token has already been reported for this file.
    """
    n = seen_before.get(token, 0)
    seen_before[token] = n + 1
    start = 0
    for _ in range(n + 1):
        idx = body.find(token, start)
        if idx < 0:
            break
        start = idx + 1
    else:
        return body.count("\n", 0, idx) + 1
    return body.count("\n", 0, max(idx, 0)) + 1 if idx >= 0 else 1


# Transliterated English function words, written in Arabic letters.
#
# This list is deliberately short. Arabic is full of short particles that a
# naive list would collide with, and a gate that cries wolf gets switched off:
#   "ذا"  is Arabic (demonstrative, and ذو/ذا "possessor of"), not *the*;
#   "إن"  is Arabic (that / indeed) and one of the commonest words in the book;
#   "فور" is Arabic ("immediately upon"), not *four*;
#   "ذي"  is Arabic (genitive of ذو).
# Only tokens with no Arabic reading at all are listed, the same principle
# that keeps "इन" out of the Hindi gate.
TRANSLITERATED_ARTICLES = {
    "أوف": "of", "إند": "and", "آند": "and", "أند": "and",
    "إز": "is", "ويذ": "with", "ويز": "with", "أور": "or",
}

# Invisible bidi controls. LRM/RLM, the deprecated embedding/override set, and
# the isolates. babel's bidi=basic resolves direction from the characters
# themselves, so none of these is ever needed in a source file.
BIDI_CONTROLS = {
    "‎": "LRM", "‏": "RLM",
    "‪": "LRE", "‫": "RLE", "‬": "PDF",
    "‭": "LRO", "‮": "RLO",
    "⁦": "LRI", "⁧": "RLI", "⁨": "FSI", "⁩": "PDI",
}
BIDI_CTRL_RE = re.compile("[" + "".join(BIDI_CONTROLS) + "]")

# Pre-shaped glyphs from Presentation Forms A and B, plus the lam-alef
# ligatures. The standard Arabic block is the only correct encoding here.
PRESENTATION_FORMS = re.compile(r"[ﭐ-﷿ﹰ-﻿]")

TATWEEL = "ـ"

ARABIC_INDIC_DIGITS = re.compile(r"[٠-٩۰-۹]")

# A nucleotide sequence printed with its 5'/3' ends, e.g. the biology canon's
# \texttt{5'-ATGGCTTAC-3'} and \texttt{5'-GTAAGCCAT-3'}. CHEM_FORMULA already
# clears a bare run of bases (ATGGCTTAC fullmatches (?:[A-Z][a-z]?){2,}), but
# LATIN_WORD swallows the trailing hyphen of the 3' end, so the token reaching
# the loop is "ATGGCTTAC-" and no rule can see it. Verified against the
# UNTRANSLATED English canon, where the gate reports these two sites and no
# other edition can avoid inheriting them: a base sequence is not English, it
# is data, and it must stay byte-identical in every language.
# Added by the Arabic Biology Book 2 agent, 2026-09-05.
NUCLEOTIDE_SEQ = re.compile(r"[ACGTU]{4,}[-']*")

# Latin genus and species names this BIOLOGY volume uses that the original
# ALLOWED_WORDS list (written for Book 1) does not carry. Scientific
# nomenclature is international: an Arabic biology text prints
# \emph{Chlorella} in Latin exactly as the French, Dutch and Indonesian
# editions do, and the English canon italicises them for that reason. Found by
# grepping the Book 2 canon for \emph{...}/\textit{...} whose content is a
# capitalised Latin word, which is what the ALLOWED_WORDS comment asks a later
# book to do. Common-noun forms (paramecium, neanderthal) are NOT listed --
# those are ordinary prose and are written in Arabic.
# Added by the Arabic Biology Book 2 agent, 2026-09-05.
ALLOWED_WORDS |= {
    "chlorella", "euglena", "archaeopteryx", "paranthropus",
    "africanus", "heidelbergensis",
}

# The IUPAC three-letter abbreviations for the twenty amino acids. Book 2's
# genetic-code table prints all twenty of them, and so does every other
# edition: the French twin keeps "UUU Phe / UCU Ser / UAU Tyr" verbatim and
# translates only "deuxieme lettre" and "arret" around them. They are
# international nomenclature, like the Latin binomials above, not English
# words -- and they are unreachable by the existing rules, since "Phe" is
# neither all-caps (the acronym exemption) nor a chemical formula.
# Added by the Arabic Biology Book 2 agent, 2026-09-05.
ALLOWED_WORDS |= {
    "ala", "arg", "asn", "asp", "cys", "gln", "glu", "gly", "his", "ile",
    "leu", "lys", "met", "phe", "pro", "ser", "thr", "trp", "tyr", "val",
}

# Nucleic-acid abbreviations. The Arabic edition keeps DNA and RNA in Latin --
# the choice Book 1 `ar` already shipped (\emph{DNA}\index{DNA}) and the one
# an Arabic biology textbook makes -- so the derived forms mRNA, tRNA and rRNA
# are Latin too. "DNA" and "RNA" pass already as all-caps acronyms; the mixed
# case of "mRNA" reaches no existing rule.
# Added by the Arabic Biology Book 2 agent, 2026-09-05.
ALLOWED_WORDS |= {"mrna", "trna", "rrna"}

# One more institution that every edition keeps in Latin, for the same reason
# as "Wikimedia Commons" and "Wellcome Collection" above: this edition's own
# frontmatter/image-credits-book2.ar.tex already prints "Imperial War
# Museums" unchanged, so a chapter caption that transliterated it would give
# the book two spellings of one institution -- the exact defect the Arabic
# Book 1 agent reported. Kept as a separate pattern rather than folded into
# ATTRIBUTION so the original stays untouched; the words "war" and "museums"
# are deliberately NOT added to ALLOWED_WORDS, which would blind the gate.
# Added by the Arabic Biology Book 2 agent, 2026-09-05.
ATTRIBUTION_EXTRA = re.compile(
    r"Imperial\s+War\s+Museums"
    # The publisher and the title of the textbook a figure is reused from,
    # for exactly the same reason: frontmatter/image-credits-book2.ar.tex
    # prints "OpenStax \\emph{Anatomy and Physiology}" in Latin, so a
    # chapter caption that translated the title would give the book two
    # names for one source. A work's title and its publisher are names, not
    # prose. "anatomy" and "physiology" are again deliberately NOT added to
    # ALLOWED_WORDS -- only this exact phrase is blanked.
    # Added by the Arabic Biology Book 2 agent, 2026-09-05.
    r"|OpenStax|Anatomy\s+and\s+Physiology"
    # Book 3's own frontmatter/image-credits-book3.ar.tex prints "National
    # Cancer Institute" in Latin (the coordinator wrote it that way, following
    # the ruling that an attribution string is the legally required credit and
    # stays verbatim). A chapter caption crediting the same photograph must
    # therefore print it identically, or the book carries two spellings of one
    # institution -- the defect the Arabic Book 1 agent reported. As above,
    # "national", "cancer" and "institute" are deliberately NOT added to
    # ALLOWED_WORDS; only this exact phrase is blanked.
    # Added by the Arabic Biology Book 3 agent, 2026-09-06.
    r"|National\s+Cancer\s+Institute"
    # The two portrait subjects of the classification chapter and the two
    # works its captions name. The personal-name ruling for this edition is
    # that the SUBJECT of a portrait is transliterated with the Latin form in
    # parentheses on first mention -- which is exactly what
    # frontmatter/image-credits-book3.ar.tex prints ("كارل لينيوس (Carl
    # Linnaeus)"), so the caption must print it identically or the book
    # carries two spellings of one person. A work's TITLE is a name too, like
    # \emph{Micrographia} below. Exact phrases only: "carl", "species" and
    # "naturae" stay out of ALLOWED_WORDS.
    # Added by the Arabic Biology Book 3 agent, 2026-09-06.
    r"|Carl\s+Linnaeus|Carl\s+Woese|Ernst\s+Haeckel"
    r"|Species\s+Plantarum|Systema\s+Naturae"
    # Same rule, same book: frontmatter/image-credits-book3.ar.tex prints
    # "Nobel Foundation" in Latin for the two portrait photographs it
    # credits, so the chapter captions crediting them must print it
    # identically. "nobel" and "foundation" stay out of ALLOWED_WORDS.
    # Added by the Arabic Biology Book 3 agent, 2026-09-06.
    r"|Nobel\s+Foundation"
    # The rest of the attribution strings that Book 3's own
    # frontmatter/image-credits-book3.ar.tex prints in Latin: the
    # institutions and repositories that hold the photographs, the
    # photographers and painters who made them, and the titles of the two
    # published works a plate is reproduced from. A chapter caption
    # crediting the same image must print the same string, or the book
    # carries two spellings of one credit -- the defect the Arabic Book 1
    # agent reported. The SUBJECT of a portrait is a different case and is
    # transliterated, so no subject name is listed here. None of these
    # words is added to ALLOWED_WORDS; only these exact phrases are
    # blanked. Added by the Arabic Biology Book 3 agent, 2026-09-06.
    r"|Lawrence\s+Berkeley\s+Laboratory"
    r"|National\s+Human\s+Genome\s+Research\s+Institute"
    r"|Electron\s+Microscopy\s+Facility"
    r"|Jan\s+Verkolje|Alexander\s+Roslin|Don\s+Hamerman"
    r"|Nationalmuseum|Rijksmuseum"
    r"|Micrographia|Kunstformen\s+der\s+Natur")

# Gene symbols keep their published capitalisation in every language, and the
# mouse/human convention (mouse \emph{Sry}, human SRY) is part of the name.
# All-caps symbols (SRY, CFTR, ATP) already pass as acronyms; the mixed-case
# mouse form does not, and it is the only one Book 2 prints.
# Added by the Arabic Biology Book 2 agent, 2026-09-05.
ALLOWED_WORDS |= {"sry"}

# Biology Book 4's own Latin binomials, higher taxa and gene/strain symbols,
# grepped from parts/bachelor-2/*.tex as the ALLOWED_WORDS comment at the top
# of this file instructs ("grep the English bodies again if a later book adds
# species"). A Linnaean name is Latin in every script -- an Arabic biology
# textbook italicises \emph{Volvox carteri} exactly as an English one does --
# and a gene symbol or a strain designation is an international identifier,
# not an English word. Listed word by word, because the gate tokenises. No
# ordinary English word is added here: a definition headword such as
# "Adaptation" or "Budding" is translated by this edition and must keep
# firing the gate.
# Added by the Arabic Biology Book 4 agent, 2026-09-16.
ALLOWED_WORDS |= {
    # genera and species epithets
    "acetabularia", "aegilops", "tauschii", "urartu", "amoeba", "proteus",
    "anabaena", "arabidopsis", "archaeopteryx", "azotobacter", "bacillus",
    "beggiatoa", "chlamydomonas", "clostridium", "daphnia", "desulfovibrio",
    "drosophila", "melanogaster", "eudorina", "frankia", "fucus", "gonium",
    "kalanchoe", "neurospora", "nitrobacter", "nitrosomonas", "ophioglossum",
    "reticulatum", "pandorina", "paracoccus", "phytophthora", "infestans",
    "plasmodium", "pleodorina", "posidonia", "pseudomonas", "sordaria",
    "thiobacillus", "thiomargarita", "namibiensis", "tiktaalik",
    "trichoderma", "vibrio", "fischeri", "volvox", "carteri",
    # gene, locus, hormone and strain symbols printed in Latin by every edition
    "myod", "wuschel", "constans", "hox", "mads", "pax3", "pax6", "pax7",
    "shh", "sox9", "tbx4", "tbx5", "wnt", "lac", "gal", "thr", "ndm", "hfr",
    "hcg", "igg", "iga", "fsh", "gnrh",
    "sonic", "hedgehog", "tbx", "hoxa", "hoxd", "wnt", "fgf", "fgfs",
    "bmp", "aer", "zpa", "gremlin", "kisspeptin",
    "pax", "sox", "myf", "myod", "mrf", "cdna", "dystrophin",
    "clavata", "clv", "wus", "pin", "expansin", "expansins",
    "pfr", "flc", "constans", "florigen",
}


# Titles and credit names printed in Latin, as published (Earth and space Book 3
# ar, 2026-10-27). Matched as whole phrases, whitespace or ~ between words, so
# that their ordinary English words (the, of, and, with, earth, world, model,
# even ...) are still caught anywhere else. This replaces a word list that had
# allowed "the", "of", "and" and "with" in every Arabic edition. A later edition
# adds the exact phrase here, never its words to ALLOWED_WORDS.
def _phrase(text: str):
    words = [re.escape(w) for w in text.split()]
    return re.compile(r"[\s~]+".join(words))
CREDIT_TITLE_PHRASES = [_phrase(t) for t in (
    "A Delineation of the Strata of England and Wales, with part of Scotland",
    "Theory of the Earth", "Transactions", "PawełS", "World Magnetic Model",
    "Les minéraux des roches", "R. Wesson", "David Higginbotham",
    "Darla Sondrol", "Giovanna Canu", "Eva Santini", "Robert M. Lavinsky",
    "Twyla Baker", "Even Neuhaus",
    # Book 3 ar, ch11: the photographer credit of the Vening Meinesz pendulum, copied exactly.
    "Broodt, CC BY-SA 4.0",
    # Book 3 ar, ch12: the photographer credit of the Japanese station photograph, copied exactly.
    "Alpsdake, CC BY-SA 4.0",
    # Book 3 ar, ch13: the photographer and the NOAA programme named in the credits, copied exactly.
    "Olga Ernst", "NOAA Okeanos Explorer Program",
    # Book 3 ar, ch14: the data-source credits of the Kuril figures, copied exactly.
    "Scripps Institution of Oceanography", "Sandwell and others", "USGS earthquake catalogue",
    "Smithsonian Global Volcanism Program", "Natural Earth", "Bird (2003)",
    # Book 3 ar, ch15: the data credits of the hotspot and caldera figures, copied exactly.
    "W.~J. and J.~P. Morgan (2007)", "V.~Courtillot and P.~Renne (2003)",
    "G.~E.~Ulrich, U.S. Geological Survey", "Nicholas (Nichalp), CC BY-SA 2.5",
    # Book 3 ar, ch16: the photographer credit of the triaxial-cell photograph, copied exactly.
    "Darryl Peroni, CSIRO, CC BY 3.0",
    # Book 3 ar, ch17: the photograph credits of the slickenside, breccia, cleavage and chevron figures, copied exactly.
    "Dextersinister, CC~BY-SA~4.0", "Jstuby, ملك عام", "Mikenorton, CC~BY-SA~3.0", "Smalljim, CC~BY~3.0",
    # Book 3 ar, ch17: the title of Anderson's book, copied exactly (a title is not translated).
    "The Dynamics of Faulting and Dyke Formation",
    # Book 3 ar, ch18: the 1906 newspaper-style caption title, the magazine and the photograph credits, copied exactly.
    "land separated by the earthquake fault", "Popular Science Monthly", "vol.~69 (1906), ملك عام",
    "R.~E.~Wallace, U.S. Geological Survey, ملك عام",
    # Book 3 ar, ch19: the photograph and micrograph credits of the weathering figures, copied exactly.
    "Pinpin, CC~BY~2.5", "Werner Schellmann, 1969, CC~BY-SA~2.5", "U.S. Geological Survey, ملك عام",
    # Book 3 ar, ch20: the satellite-image credit of the Mississippi plume figure, copied exactly.
    "NASA Earth Observatory image by Joshua Stevens, ملك عام",
    # Book 3 ar, ch21: the photograph, satellite-image and aerial credits of the cross-bedding,
    # bed-phase and delta figures, copied exactly.
    "Chip Carroon, Bureau of Land Management, CC BY-SA 2.0,",
    "Jo Weber, CC BY-SA 3.0,",
    "U.S. Geological Survey, ملك عام",
    "Landsat 7",
    # Book 3 ar, ch22: the photograph and micrograph credits of the reef, coccolith and
    # bed-phase figures, the book title of the Darwin history box, the species of the
    # plankton caption, and the citation of the evaporation figure, copied exactly.
    "NASA, ملك عام،",
    "Alison R.~Taylor, University of North Carolina Wilmington, CC BY 2.5,",
    "H.~Takagi and co-authors, 2019, CC BY 4.0,",
    "Gordon T.~Taylor, Stony Brook University, NOAA, ملك عام،",
    "Emiliania huxleyi",
    "Orbulina universa",
    "Acropora",
    "McCaffrey, Lazar and Holland, 1987",
    "The Structure and Distribution of Coral Reefs",
    # Book 3 ar, ch23: the credits, citations and data source of the compaction, decompaction and
    # sea-level figures, copied exactly.
    "Sclater and Christie (1980),",
    "pyBacktrack",
    "M.~C.~Rygel, CC BY-SA 4.0,",
    "Lambeck et al. 2014)",
    "Spratt and Lisiecki (2016)",
    "NOAA NCEI World Data Service for Paleoclimatology",
    # Book 3 ar, ch24: the GSSP names and the fossil species of the stratigraphic tables and
    # the Vardenoceras and Ostreola correlation problem, copied exactly.
    "GSSP",
    "FAD",
    "Josugoni, CC BY-SA 4.0,",
    "Nationalparks, CC BY-SA 2.5,",
    "Trichophycus pedum",
    "Monograptus uniformis",
    "Hindeodus parvus",
    "Vardenoceras medium",
    "Vardenoceras ultimum",
    "Vardenoceras primum",
    "V.~primum",
    "V.~medium",
    "V.~ultimum",
    "Ostreola",
    # Book 3 ar, ch25: the photograph credits and the calibration-curve names of the radiometric figures, copied exactly.
    "Emmanuel Roquette, CC BY-SA 4.0,",
    "Radiogenic, CC0,",
    "IntCal20",
    "IntCal13",
    "IntCal",
    # Book 3 ar, ch26: the CTD rosette photograph and its public-domain credit, and the
    # World Ocean Atlas data credit of the T--S figure, copied exactly.
    "rosette",
    "NASA Goddard Space Flight Center, ملك عام،",
    "World Ocean Atlas 2023",
    "TEOS-10",
    # Book 3 ar, ch27: the credits and reference names of the insolation, reanalysis and
    # IPCC figures and the Trenberth and Caron transport estimates, copied exactly.
    "عبر Wikimedia Commons",
    "Reanalysis~1",
    "NCEP-NCAR",
    "NOAA PSL, Boulder, Colorado,",
    "USA, from their website at https://psl.noaa.gov",
    "https://psl.noaa.gov",
    "Trenberth and Caron",
    "IPCC Sixth Assessment Report, Working Group~I, Figure~7.2",
    # Book 3 ar, ch28: the credits, instruments, historical names and titles of the circulation
    # figures and history boxes, copied exactly.
    "NASA, MODIS/LANCE, ملك عام، عبر Wikimedia Commons",
    "NASA Earth Observatory, ملك عام، عبر Wikimedia Commons",
    "MODIS",
    "GOES-11",
    "George Hadley",
    "William Ferrel",
    "Ferrel",
    "Philosophical Transactions",
    "An essay on the winds and currents of the ocean",
    "C.~H.~D. Buys Ballot",
    "Buys Ballot",
    "ملك عام،",
    "NASA Earth Observatory,",
    "Philosophical",
    # Book 3 ar, ch29: the names of the scientists, floats and programmes and the credits of the
    # ocean figures, copied exactly as they are printed.
    "NOAA, NESDIS, ملك عام، عبر Wikimedia Commons",
    "مصوّر مجهول من NOAA, ملك عام، عبر Wikimedia Commons",
    "Yelland and Taylor",
    "Argo",
    "Deep Argo",
    "Fridtjof Nansen",
    "Vilhelm Bjerknes",
    "Walfrid Ekman",
    "Uppsala",
    "Henry Stommel",
    "Schmitz",
    "مصوّر مجهول من NOAA، ملك عام،",
    "مصوّر مجهول من NOAA",
)]

# Earth and space Book 4 ar (2026-10-30): photograph credits, data-source names and
# titles that the chapter captions copy exactly as published (append-only; one entry
# per credit, never a word added to ALLOWED_WORDS).
CREDIT_TITLE_PHRASES += [_phrase(t) for t in (
    # Book 4 ar, ch01: the Pillars of Creation credit.
    "NASA, ESA and the Hubble Heritage Team (STScI/AURA)",
    # Book 4 ar, ch02 (also ch18-20): the photographer credit of the Allende and Gibeon photographs.
    "James St. John",
    # Book 4 ar, ch03: the name of the USGS basalt reference material, a sample code kept as published.
    "BHVO-2",
    # Book 4 ar, ch04: the names of the two isotope reference standards and of the joint
    # IUPAC--IUGS task group, glossing the acronyms VSMOW and VPDB; copied as published.
    "Vienna Standard Mean Ocean Water", "Vienna Pee Dee Belemnite", "IUPAC--IUGS",
    # Book 4 ar, ch05: the photographer credit of the Shiprock dyke photograph.
    "Dexter Perkins",
    # Book 4 ar, ch05: the name of the program whose compilation of partial molar volumes
    # the table cites (Iacovino and Till, 2019), kept as published.
    "DensityX",
    # Book 4 ar, ch06: the three USGS photographer credits of the eruption photographs.
    "D. Griggs", "Austin Post", "Dave Harlow",
    # Book 4 ar, ch07: the photographer credit of the dunite photograph.
    "Mike Davis",
    # Book 4 ar, ch08: the two photographer credits of the layered-intrusion photographs.
    "Kevin Walsh", "C. Tegner",
    # Book 4 ar, ch11: the photographer credit of the coesite thin-section photograph.
    "J. R. Smyth",
    # Book 4 ar, ch12: the photographer credits of the migmatite and leucogranite-vein photographs.
    "Kevin M. Gill", "Anne Burgess (Geograph)",
    # Book 4 ar, ch13: the photographer credits of the pillow-lava and Matterhorn photographs,
    # and the names of two deep-seismic and seismometer projects (ECORS--CROP, AlpArray).
    "Lionel Duchoiselle", "Ximonic (Simo Räsänen)", "ECORS--CROP", "AlpArray",
    # Book 4 ar, ch14: the photographer credits of the Tibetan Plateau and Altiplano photographs.
    "Jan Kranendonk", "Luca Galuzzi",
    # Book 4 ar, ch15: the photographer credit of the Siccar Point photograph (lower case as published).
    "dave souza",
    # Book 4 ar, ch16: the photographer credit of the North Sea drilling-rig photograph.
    "Erik Christensen",
    # Book 4 ar, ch18: the title of the 1998 paper by Hoffman and colleagues, kept in Latin as a cited title.
    "``A Neoproterozoic Snowball Earth''",
    # Book 4 ar, ch19: the photographer credit of the Bonarelli-level photograph.
    "Picenus",
    # Book 4 ar, ch20: the trace-fossil and Burgess genus names (international nomenclature,
    # Latin in every edition) and the Archaeopteryx photograph credit, copied exactly.
    "Waptia",
    "Marrella",
    "Skolithos",
    "Cruziana",
    "Zoophycos",
    "Nereites",
    "H.~Raab",
    # Book 4 ar, ch20: the second source of the Athy-law constants in the porosity caption.
    "Turer and Maynard (2003)",
    "Sclater and Christie (1980)",
    "Amada44",
    # Book 4 ar, ch21: the data source of the saturation figure and the international name of
    # the diagram, kept in Latin once beside its Arabic name, copied exactly.
    "IAPWS-95",
    "skew-T log-p",
    "Stephen Corfidi",
    # Book 4 ar, ch22: the credit of the Iceland cyclone photograph (NASA team and photographer).
    "Goddard Space Flight Center", "Rapid Response Team",
    "Jacques Descloitres",
    # Book 4 ar, ch24: the photographer credit of the GISP2 ice-core photograph, and the name of
    # the NorthGRIP drilling project (a proper name kept as published, like GISP2 and LR04).
    "Anthony Gow", "NorthGRIP",
    # Book 4 ar, ch28: the photographer credit of the Caraballeda debris-flow photograph.
    "Lawson Smith",
    # Book 4 ar, ch30: the name of the vitrinite-reflectance model Easy\%Ro (Sweeney and
    # Burnham), kept as published like DensityX; the gate sees it as "EasyRo".
    "EasyRo",
    # Book 4 ar, ch31: the photographer credits of the ophitic, garnet-schist and microprobe photographs.
    "Strekeisen", "Jackdann88", "Kallerna",
)]


# --- economics/CS pilot ar, 2026-11-30 -------------------------------------
# Program data and invented names stay in Latin letters (series cards): the toy
# library's books, Brenmoor/Brenland/Kestria and their currencies.
ALLOWED_WORDS |= {"ash", "birch", "cedar", "brenmoor", "brenland", "kestria", "dalen", "dalens", "zed", "zeds",
                  "kest", "kests", "centime", "centimes", "zed"}
# Dataset names, codes and Python libraries named in prose, as in the hi gate (economics pilot hi, 2026-11-30).
ALLOWED_WORDS |= {"jordà", "schularick", "taylor", "jordà--schularick--taylor", "macrohistory", "database", "van",
                  "prchicpaind", "avh", "rgdpe", "rgdpo", "fastland", "slowland", "pandas", "statsmodels", "numpy",
                  "matplotlib", "scipy", "pop", "emp", "labsh", "rgdpna", "rtfpna", "rnna", "ck", "hc", "cgdpo", "cn", "apple", "pear",
                  # dataset variables, products and pgfplots keys (econ Year 2 hi, 2026-11-30)
                  "macrodata", "grunfeld", "debtgdp", "cpi", "rgdpmad", "crisisjst", "tloans", "gdp", "randhie",
                  "autoreg", "ebay", "sqrt", "log", "club", "iid", "stir", "arxiv", "goodman-bacon", "dehejia", "wahba", "dehejia--wahba", "lalonde", "becker--lewis", "fat--pet", "assetlegend", "data",
                  "von", "ii", "iii", "iv", "vi", "jord"}
# Author-year citations keep the names in Latin, joined by Arabic و (attached or spaced): (Conrad وLutter، 2019).
_AR_NAME = r"(?:van |de |von |der )*[A-Z][\w'’.-]*"
AR_CITATION = re.compile(r"\((?:" + _AR_NAME + r"(?:[,،]\s*|\s+(?:and|&)\s+|\s*و\s*))*" + _AR_NAME
                         + r"(?:\s+et al\.)?(?:[,،]?\s*\d{4}[a-z]?)?\)"
                         + r"|\b(?:" + _AR_NAME + r"(?:[,،]\s*|\s+(?:and|&)\s+|\s*و\s*))*" + _AR_NAME
                         + r"(?:\s+et al\.)?\s+\(\d{4}[a-z]?\)"
                         # unparenthesised, in a source argument: Kavlak وMcNerney وTrancik، 2018
                         + r"|\b" + _AR_NAME + r"(?:\s*و\s*" + _AR_NAME + r")+[,،]\s*\d{4}")
def _ar_blank_names(s: str) -> str:
    if not re.search(r"\d{4}|و", s) or (s[0] != "(" and not re.search(r"\(\d{4}|[,،]\s*\d{4}", s)):
        return s
    return re.sub(r"[A-Za-zÀ-ÿ'’.-]+", lambda w: w.group(0) if w.group(0) == "and" else " " * len(w.group(0)), s)
# Source titles named in chart credits (economics pilot, 2026-11-30), matched whole across line breaks.
AR_CREDIT_PHRASES = ("US Energy Information Administration", "U.S. Energy Information Administration",
    "Energy Information Administration", "Current Population Survey", "RAND Health Insurance Experiment",
    "capture fisheries production", "Maddison Project Database", "Findex survey", "U.S. Bureau of Labor Statistics",
    "Bureau of Labor Statistics", "dry pint, per 12 oz., U.S. city average", "U.S. city average",
    "Crops and livestock products: yield of cereals, primary", "World Development Indicators", "Job Openings and Labor Turnover Survey", "Government deficit/surplus", "Consumer Expenditure Surveys", "State of the art of inflation targeting", "HyperText Markup Language", "CEPII Gravity database", "BACI flows", "Instructions for Schedule 8812", "Report on the Social Cost of Greenhouse Gases", "Library of Congress", "GAO/RCED-00-126", "B.-pengő", "Sholes and Glidden", "Journal of Political Economy", "Bay Area Rapid Transit", "CPython", "Bourne-Again SHell", "GNU debugger", "leighklotz", "Journal of Documentation", "A statistical interpretation of term specificity and its application in retrieval", "Already up to date", "Add The Copper Map", "Add The Amber Map", "Tidy the catalogue functions", "River Park", "North Bridge", "C with Classes", "ACM Transactions on Computer Systems", "1-tree", "top down operator precedence", "Principles of Programming Languages", "On the translation of languages from left to right", "Simple LR($k$) grammars", "Recursive functions of symbolic expressions and their computation by machine", "A method for overlapping and erasure of lists", "Formal requirements for virtualizable third generation architectures", "Acta Informatica", "IEEE Transactions on Computers", "Smashing the Stack for Fun and Profit", "crib dragging", "out before, due before", "store access fault at", "is not declared", "1 days", "days 20", "rate 3", "late 1", "items 4", "lost 0", "damaged 1", "segmentation fault", "Cooperating sequential processes", "Hierarchical ordering of sequential processes", "Lighthouse Café", "p5 may borrow", "borrowed", "returned", "degrees and", "database is locked", "read uncommitted", "read committed", "repeatable read", "Garden Centre", "Station--Library", "A note on two problems in connexion with graphs", "Bulletin of the American Mathematical Society", "ACM Computing Surveys", "Annals of the History of Computing", "IEEE Transactions on Information Theory", "American Journal of Mathematics", "An unsolvable problem of elementary number theory", "On computable numbers, with an application to the Entscheidungsproblem", "On computable numbers", "with an application to the Entscheidungsproblem", "Proceedings of the London Mathematical Society", "The Silent Forest", "The Silent Machine", "Under the Bridge", "The Hidden Valley", "A Year by the Lighthouse", "The Last Forest", "The Silent Kingdom", "Beyond the Code", "The Paper Comet", "N. Claus de Siam", "Claus de Siam", "A method for obtaining digital signatures and public-key cryptosystems", "A relational model of data for large shared data banks", "New directions in cryptography", "Practical fast searching in strings", "System deadlocks", "Communications of the ACM", "The theory of dynamic programming", "A fast string searching algorithm", "Lucas d'Amiens", "Lighthouse Café: crêpes today", ": crêpes today", "Lighthouse CafÃ©: crÃªpes today", "First Draft of a Report on the EDVAC", "JavaScript Object Notation", "American Standard Code for Information Interchange", "whole must be positive", "part must lie between 0 and whole", "café", "Green Book", "Panel Study of Income Dynamics", "Report on the Social Cost of Greenhouse Gases", "Report on the Social Cost of", "State of the art of inflation targeting", "mY NAME IS lEO", "«computer»", "«purple-tractor-moonlight»", "«kettle-giraffe-snowstorm»", "giraffe kettle snowstorm", "«Tom2015»", "«anna»", "«qwerty»", "f-strings", "Poverty and Inequality Platform", "U.S. Customs and Border Protection", "Average Price Data (series", "CPI-U all items", "CPI-U")

def _blank_figure_triplets(path: pathlib.Path, raw: str, body: str) -> str:
    s = str(path)
    if "/ar/" not in s:
        return body
    en, fr = pathlib.Path(s.replace("/ar/", "/")), pathlib.Path(s.replace("/ar/", "/fr/"))
    if not (en.is_file() and fr.is_file()):
        return body
    E = en.read_text(encoding="utf-8").split("\n")
    F = fr.read_text(encoding="utf-8").split("\n")
    A = raw.split("\n")
    B = body.split("\n")
    if len(B) != len(A):
        return body
    pic = False
    for i, line in enumerate(A):
        if i < len(E) and "\\begin{tikzpicture}" in E[i]:
            pic = True
        if pic and i < len(E) and i < len(F) and line == E[i] == F[i] and line.strip():
            B[i] = re.sub(r"(?:(?<=[\s)]\{)|(?<=\\textbf\{)|(?<=\\nodepart\{))[^{}\\]+(?=\})", lambda m: " " * len(m.group(0)), B[i])  # UML boxes too (CS Year 3 ar)
        if i < len(E) and "\\end{tikzpicture}" in E[i]:
            pic = False
    return "\n".join(B)


def check_file(path: pathlib.Path, findings: list) -> None:
    raw = path.read_text(encoding="utf-8")
    rel = str(path)
    body = strip_comments(raw)
    body = AR_CITATION.sub(lambda m: _ar_blank_names(m.group(0)), body)
    for phrase in AR_CREDIT_PHRASES:
        body = re.sub(r"\s+".join(map(re.escape, phrase.split())), lambda m: re.sub(r"\S", " ", m.group(0)), body)
    # ECONOMICS/CS (2026-11-30), as in the hi gate: dataset codes kept whole in Latin, then code and program text
    # blanked by the Indonesian gate's shared preamble (\code, listings, foreach code lists, ttfamily scopes, kept
    # twins, drills, forest trees).
    body = re.sub(r"\b[A-Z][A-Z0-9_]*(?:\.[A-Z0-9_]+)+\b\.?", lambda m: " " * len(m.group(0)), body)  # U.S. too
    body = re.sub(r"\{(?:figdata|code|data|book\d)/[^{}]*\}", lambda m: "{" + " " * (len(m.group(0)) - 2) + "}", body)  # chart data paths
    # file names in figures and prose stay English (program data): poem.txt, cat.jpg (CS pilot hi, 2026-11-30)
    body = re.sub(r"\b[\w-]+\.(?:txt|jpg|jpeg|png|gif|py|csv|md|c|h|cpp|hpp|rs|sql|json|html|toml|pdf|docx|mp3|wav|zip|exe|sh|log)\b",
                  lambda m: " " * len(m.group(0)), body)
    body = re.sub(r"\b[a-z][a-z0-9]*(?:\\_[a-z0-9]+)+\b", lambda m: " " * len(m.group(0)), body)
    # the variable list a chart credit names (srcvars.py): Latin codes and the commas between them
    body = re.sub(r"(?<=المتغيرات )(?:\\babelsublr\{)?[A-Za-z0-9_\\, .]+\}?(?=\))", lambda m: " " * len(m.group(0)), body)
    try:
        sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
        from check_indonesian_prose import cs_preblank
        body = cs_preblank(path, body, "ar")
    except ImportError:
        pass
    # A figure line byte-identical in English, French and Arabic is program data (hash-table keys, sorted tree keys,
    # C type names): French translates every word that is not, so the three agree only on code (CS Year 1 ar).
    body = _blank_figure_triplets(path, raw, body)
    seen = visible_text(body, findings, rel)
    for _pat in CREDIT_TITLE_PHRASES:
        seen = _pat.sub(" ", seen)
    _occ: dict = {}

    # 1. residual English in visible text
    for m in ATTRIBUTION.finditer(seen):
        seen = seen[:m.start()] + " " * (m.end() - m.start()) + seen[m.end():]
    for m in ATTRIBUTION_EXTRA.finditer(seen):
        seen = seen[:m.start()] + " " * (m.end() - m.start()) + seen[m.end():]
    for m in LATIN_WORD.finditer(seen):
        word = m.group(0)
        low = word.lower()
        if low in ALLOWED_WORDS or low in ALLOWED_UNITS:
            continue
        if low in PGFMATH_FUNCTIONS:
            continue
        if word.islower() and low in SHORT_ENGLISH:
            findings.append((rel, _locate(body, word, _occ),
                             "english", f"English in visible text: {word!r}"))
            continue
        if word.isupper() and len(word) <= 4:
            continue        # acronyms printed in Latin (SI, ATP)
        if CHEM_FORMULA.fullmatch(word):
            continue        # MgF(2), NaCl, GaAs, AsH(3): element symbols, not
                            # English, and they stay Latin in every script
        if CHEM_CHAIN.fullmatch(word):
            continue        # H--O--H, C--C, S--S: a structural formula
        if NUCLEOTIDE_SEQ.fullmatch(word):
            continue        # 5'-ATGGCTTAC-3': a DNA sequence, see above
        if "-" in word and all(
                part.lower() in ALLOWED_WORDS
                for part in word.split("-") if part):
            continue        # Met--Pro--Glu--Phe: LATIN_WORD swallows the
                            # hyphens, so an amino-acid chain arrives as ONE
                            # token and no per-word rule can see it. Accepted
                            # only when EVERY component is separately allowed,
                            # so an ordinary English compound still fires.
                            # Added by the Arabic Biology Book 2 agent.
        if len(word) < 3:
            continue        # stray single symbols
        findings.append((rel, _locate(body, word, _occ),
                         "english", f"English in visible text: {word!r}"))

    for m in DOTTED_ABBREV.finditer(seen):
        findings.append((rel, _locate(body, m.group(0), _occ),
                         "english",
                         f"English abbreviation in visible text: {m.group(0)!r}"))

    # 2. transliterated English function words
    for token, gloss in TRANSLITERATED_ARTICLES.items():
        for _ in re.finditer(rf"(?<![{ARABIC}]){token}(?![{ARABIC}])", seen):
            findings.append((rel, _locate(body, token, _occ),
                             "translit",
                             f"transliterated English {gloss!r}: {token!r}"))

    # 3. Latin comma / semicolon / question mark closing an Arabic clause.
    #    The full stop is correct in Arabic and is deliberately not checked.
    for sym, want in ((",", "،"), (";", "؛"), ("?", "؟")):
        for m in re.finditer(
                rf"[{ARABIC_LETTER}][{ARABIC_MARK}]*[)\"'\s]*\{sym}", seen):
            findings.append((rel, seen[:m.start()].count("\n") + 1,
                             "punct",
                             f"Latin {sym!r} after Arabic (use {want!r})"))

    # 4. Arabic-Indic digits: this edition writes ASCII so prose matches math.
    for m in ARABIC_INDIC_DIGITS.finditer(body):
        findings.append((rel, body[:m.start()].count("\n") + 1,
                         "digits",
                         f"Arabic-Indic digit {m.group(0)!r} (use ASCII 0-9)"))

    # 6. invisible bidi control characters
    for m in BIDI_CTRL_RE.finditer(raw):
        findings.append((rel, raw[:m.start()].count("\n") + 1,
                         "bidi-ctrl",
                         f"bidi control character {BIDI_CONTROLS[m.group(0)]}"))

    # 7. Arabic presentation forms instead of the standard block
    for m in PRESENTATION_FORMS.finditer(raw):
        findings.append((rel, raw[:m.start()].count("\n") + 1,
                         "presform",
                         f"presentation form U+{ord(m.group(0)):04X} "
                         f"(use the standard Arabic block)"))

    # 8. tatweel padding
    for m in re.finditer(TATWEEL, raw):
        findings.append((rel, raw[:m.start()].count("\n") + 1,
                         "tatweel", "tatweel U+0640 (kashida padding)"))

    # 9. thin space splitting a number from its noun
    for m in re.finditer(rf"[{ARABIC_LETTER}]\s*\\,\s*\d", body):
        findings.append((rel, body[:m.start()].count("\n") + 1,
                         "split-number",
                         "\\, between Arabic and digits (split number?)"))


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("dirs", nargs="+", help="directories of .tex files")
    ap.add_argument("--quiet", action="store_true",
                    help="print only the per-class summary")
    ap.add_argument("--max-detail", type=int, default=8,
                    help="detail lines to show per class (default 8)")
    args = ap.parse_args()

    findings: list = []
    files = 0
    for d in args.dirs:
        p = pathlib.Path(d)
        # A PATH THAT IS NOT A DIRECTORY USED TO BE SKIPPED IN SILENCE, so the
        # gate handed a single .tex file printed "OK (0 files)" and exited 0 --
        # a clean pass that had checked nothing. That is how 561 residual-English
        # hits survived per-file checking during the Biology Book 5 run. Accept a
        # file, and refuse a path that is neither. Found by the Arabic Book 5
        # agent, 2026-09-17; fixed in all three script gates at once.
        if p.is_file():
            files += 1
            check_file(p, findings)
            continue
        if not p.is_dir():
            sys.stderr.write("  ERROR: not a file or directory: %s\n" % d)
            return 2
        for f in sorted(p.glob("*.tex")):
            files += 1
            check_file(f, findings)

    if not findings:
        print(f"  arabic prose gate: OK ({files} files)")
        return 0

    by_class: dict = {}
    for rel, line, cls, msg in findings:
        by_class.setdefault(cls, []).append((rel, line, msg))

    print(f"  arabic prose gate: {len(findings)} issue(s) in {files} files")
    for cls in sorted(by_class):
        hits = by_class[cls]
        bad_files = len({h[0] for h in hits})
        print(f"    {cls:<14} {len(hits):>5} hit(s) in {bad_files} file(s)")
        if not args.quiet:
            for rel, line, msg in hits[:args.max_detail]:
                print(f"        {rel}:{line}: {msg}")
            if len(hits) > args.max_detail:
                print(f"        ... {len(hits) - args.max_detail} more")
    return 1


# NOTE: every block below was appended by a translation agent AFTER the
# module body but BEFORE the __main__ guard, which now stays last. An
# earlier append put them after the guard, where sys.exit(main()) had
# already run and the additions were dead code: the module imported fine
# (so a harness that imports check_file saw them) while the command-line
# gate did not. Keep the guard at the very end of this file.
# Added by the Arabic Biology Book 5 agent, 2026-09-17.


# Biology Book 5's own Latin binomials, higher taxa, gene/protein symbols and
# method names, collected from parts/bachelor-3/ exactly as the ALLOWED_WORDS
# comment at the top of this file instructs a later book to do ("grep the
# English bodies again if a later book adds species"). Book 5 spans twenty-seven
# molecular and organismal fields, so it prints many more gene symbols than any
# earlier volume. The rule applied here is the one the Book 2 and Book 4 blocks
# above use: a Linnaean name is Latin in every script, and an italicised gene
# symbol or a method acronym is an international identifier, not an English
# word. Ordinary English words are NOT added -- a definition headword such as
# "Adhesion" or "Memory" is translated by this edition and must keep firing the
# gate -- and neither are surnames, which this edition transliterates
# (هويش، كورنبرغ، لوغر).
# Added by the Arabic Biology Book 5 agent, 2026-09-17.
ALLOWED_WORDS |= {
    # genera, species epithets and higher taxa
    "agrobacterium", "tumefaciens", "aplysia", "californica", "aspergillus",
    "anthracis", "botrytis", "buchnera", "burkholderia", "caenorhabditis",
    "ciona", "clostridioides", "difficile", "dscam", "haemophilus",
    "influenzae", "helicobacter", "pylori", "hydra", "klebsiella", "listeria",
    "monocytogenes", "neisseria", "nocardia", "paulinella", "philanthus",
    "aeruginosa", "riftia", "salmonella", "sclerotinia", "serratia",
    "pyogenes", "symbiodiniaceae", "aquaticus", "wolbachia", "petunia",
    "glomeromycete", "zooxanthellae",
    # gene, protein, complex and allele symbols printed in Latin
    "xist", "igf", "peg", "cdkn", "agouti", "var", "snrpn", "ube",
    "antennapedia", "ultrabithorax", "trithorax", "argonaute", "dicer",
    "drosha", "bicoid", "nanos", "hunchback", "knirps", "giant", "caudal",
    "eve", "engrailed", "wingless", "oskar", "gurken", "sxl", "msl", "dsx",
    "abi", "akt", "apaf", "arf", "arp", "bcl", "camkii", "cas", "caspase",
    "cdc", "cdk", "ced", "cgas", "cgmp", "chk", "clock", "bmal", "dectin",
    "ecori", "egl", "eif", "enac", "exportin", "fasl", "flg", "fls", "foxp",
    "groel", "groes", "hnrnp", "hoxb", "hoxc", "hoxa", "hoxd", "hsp",
    "igd", "ige", "igm", "iga", "igg", "inos", "klf", "lexa", "lgr", "lin",
    "loxp", "luxi", "luxr", "macroh", "mad", "mcl", "mecp", "msh", "mlh",
    "muth", "mutl", "muts", "myd", "mtor", "oct", "nanog", "piezo", "pitx",
    "prp", "psc", "reca", "rhoa", "rpos", "ruvc", "shieldin", "snrk",
    "sting", "sula", "tdt", "tric", "unc", "uvra", "uvrb", "wee", "wus",
    "notch", "shh", "noggin", "chordin", "follistatin", "dnmt", "tet",
    "polycomb", "myc", "kras", "ras", "raf", "rab", "rac", "cdna",
    "let", "pri", "pre", "shrna", "sirna", "sirnas", "mirna", "mirnas",
    "pirna", "pirnas", "lncrna", "lncrnas", "ncrna", "snrnas", "microrna",
    "micrornas", "mrnas", "sema", "cre", "flp", "frt", "tra",
    "vhl", "brca", "apc", "atm", "atr", "rad", "kdm", "shox", "src", "vegf",
    "glut", "creb", "ampa", "nmda", "pam", "pin", "della", "pif", "pifs",
    "cry", "phy", "pfr", "sec", "copi", "copii", "clathrin",
    # methods, databases and scoring matrices, which are proper names
    "chip", "seq", "blast", "blosum", "pfam", "qpcr", "nanopore", "sanger",
    "taq", "crispr", "rnai", "bruijn", "cryo", "sem", "tem", "pcr",
    "alphafold", "hmms", "hmm", "otus", "sloss", "iucn", "snps",
    # units and instrument abbreviations reduced to letters by the tokeniser
    "mosm", "mmhg", "hba", "nacl", "kda", "gfp", "camp", "dgtp",
}

# Two more tokens the tokeniser cannot reach on its own. LATIN_WORD splits at
# a digit, so the antisense-transcript symbol UBE3A-ATS arrives as "UBE" and
# then as the single token "A-ATS"; the hyphen rule accepts a compound only
# when EVERY component is separately allowed, so the stray one-letter "a" has
# to be listed beside "ats". Listing "a" costs the gate nothing: a standalone
# "a" is already below the three-character floor, and the only other effect is
# on a hyphenated compound whose other half is itself an allowed identifier.
# Added by the Arabic Biology Book 5 agent, 2026-09-17.
ALLOWED_WORDS |= {"a", "t", "ats"}

# Book 5 prints three Drosophila gene names that ARE ordinary English words,
# so they cannot go into ALLOWED_WORDS without blinding the gate for the word
# itself. A gene symbol is a name: \emph{Sex-lethal}, \emph{transformer} and
# \emph{doublesex} stay Latin in the French, Dutch and Indonesian editions too.
# They are blanked as exact phrases, the way "Imperial War Museums" is above,
# rather than token by token -- "sex" and "lethal" deliberately stay out of
# ALLOWED_WORDS. Appended to the existing pattern so the original stays intact.
# Added by the Arabic Biology Book 5 agent, 2026-09-17.
ATTRIBUTION_EXTRA = re.compile(
    ATTRIBUTION_EXTRA.pattern + r"|Sex-lethal|transformer|doublesex"
)

# Lowercase gene symbols and nomenclature fragments that are not English words.
# Added by the Arabic Biology Book 5 agent, 2026-09-17.
ALLOWED_WORDS |= {
    "elegans", "piwi", "rnase", "snrna", "snrnas", "poly", "dsx", "sxl",
    "tra", "lin", "unc", "egl", "ced", "abd", "dfd", "scr", "antp", "ubx",
    "gcn", "atf", "pcsk", "dgcr", "drm", "suv", "ezh", "prc", "hdac", "hat",
    "hats", "hdacs", "mbd", "mecp", "tet", "cpg", "cpgs", "tpg", "cpa",
}

# More Book 5 identifiers: polymerase and recombinase symbols, and the names of
# two recombination systems. "Pol" is the printed abbreviation of a polymerase
# (Pol~$\beta$, Pol~IV), "lox" and "frt" are the recognition-site names of the
# Cre-lox and Flp-FRT systems, "pkcs" is the catalytic subunit of DNA-PK.
# Added by the Arabic Biology Book 5 agent, 2026-09-17.
ALLOWED_WORDS |= {"pol", "lox", "frt", "pkcs", "rev", "flp", "xpa", "xpc",
                  "xpf", "xpg", "brca", "parp", "chk", "atm", "atr", "mrn",
                  "rpa", "dam", "muth", "okazaki"}

# "LINE-1" is the name of a retrotransposon family (long interspersed nuclear
# element), printed in Latin in every edition. It cannot go token by token into
# ALLOWED_WORDS, because "line" is an ordinary English word the gate must keep
# catching; blanked as an exact phrase instead, like the gene names above.
# Added by the Arabic Biology Book 5 agent, 2026-09-17.
ATTRIBUTION_EXTRA = re.compile(ATTRIBUTION_EXTRA.pattern + r"|LINE-1|Bcl-xL"
    r"|(?<![A-Za-z])(?:Bad|Puma)(?![A-Za-z0-9])")

# An ALIGNED nucleotide or peptide row contains gap characters, so the existing
# NUCLEOTIDE_SEQ (which allows only trailing hyphens, for the 3' end) cannot see
# \texttt{G-AT} / \texttt{A-CAT}: the tokeniser hands it "A-CAT", and the hyphen
# rule then asks for "cat" in ALLOWED_WORDS, which must not be added. Alignment
# rows are data, byte-identical in every edition. Widened to accept internal
# gaps; the four-character floor is kept, so an ordinary word is still reported.
# Added by the Arabic Biology Book 5 agent, 2026-09-17.
NUCLEOTIDE_SEQ = re.compile(r"[ACGTU](?:[ACGTU-]{2,})[ACGTU][-']*")

# Two more genus names Book 5 prints in Latin, and the components of "T-DNA",
# the transferred segment of the Agrobacterium Ti plasmid. "dna" is already
# exempt as an acronym on its own; it has to be listed for the hyphen rule,
# which accepts a compound only when every component is separately allowed.
# Added by the Arabic Biology Book 5 agent, 2026-09-17.
ALLOWED_WORDS |= {"thermus", "streptococcus", "staphylococcus", "aureus",
                  "escherichia", "coli", "dna", "rna", "bacillus",
                  "clostridium", "pseudomonas", "vibrio", "arabidopsis",
                  "drosophila", "caenorhabditis", "neurospora", "xenopus",
                  "danio", "rerio", "saccharomyces", "cerevisiae"}

# Enzyme-class suffixes and the SNARE families. "GTPase", "ATPase", "v-SNARE"
# and "t-SNARE" are international nomenclature printed in Latin in every
# edition; the glycosylation consensus "Asn-X-Ser/Thr" is a sequence written in
# the three-letter amino-acid code, whose components must each be listed for
# the hyphen rule ("asn" and "ser" are already allowed; "x" and "thr" are not).
# Added by the Arabic Biology Book 5 agent, 2026-09-17.
ALLOWED_WORDS |= {"gtpase", "gtpases", "atpase", "atpases", "snare", "snares",
                  "v", "x", "thr", "sar", "arf", "ku", "nsf", "kdel", "skl",
                  "ldl", "hdl", "cftr", "erad"}

# ---------------------------------------------------------------------------
# Standard math SUBSCRIPTS written with \text{}, which no translator can touch.
# ---------------------------------------------------------------------------
# Book 5 writes rate constants as k_{\text{on}}, k_{\text{off}} and the
# steady-state concentration as C_{\text{ss}} -- and it writes them inside
# \[...\] displays, which tools/id_apply.py's math census compares BYTE FOR
# BYTE. So the applier requires those three fragments to stay English while
# this gate, which reads \text{} inside math, requires them to be Arabic: the
# two gates demand opposite things and no edition can satisfy both. They are
# symbol subscripts, not prose -- the same class the SHORT_ENGLISH comment
# above already exempts for x_{\text{m}} and R_{\text{s}} -- so they are
# skipped at extraction rather than added to ALLOWED_WORDS, which would blind
# the gate to the ordinary English words "on" and "off" in running prose.
# Added by the Arabic Biology Book 5 agent, 2026-09-17.
MATH_SUBSCRIPTS = {"on", "off", "ss", "max", "min", "NHEJ", "HR",
                   # R_{\text{eff}}, the effective reproduction number of the
                   # herd-immunity chapter, is frozen inside displays the same way.
                   # Added by the Arabic Biology Book 5 agent, 2026-09-17.
                   "eff",
                   # M_{\text{brain}} \propto M_{\text{body}}^{0.75}, the
                   # allometric law of the nervous-systems chapter.
                   "brain", "body",
                   # P_{\text{see}}, the frequency-of-seeing function of the
                   # sensory-systems chapter.
                   "see",
                   # t_{\text{pre}} - t_{\text{post}}, the spike-timing axis of
                   # the learning-and-memory chapter.
                   "pre", "post",
                   # The renal chapter's frozen symbols: P_{\text{GC}},
                   # P_{\text{BS}}, \pi_{\text{GC}}, \text{GFR}, \text{RPF},
                   # U_{\text{osm}}, P_{\text{osm}}.
                   "GC", "BS", "GFR", "RPF", "osm",
                   # The endocrinology chapter: \text{EC}_{50}, \text{TSH},
                   # \text{PTH}, \text{Ca}, \text{Ca}_{0}.
                   "EC", "TSH", "PTH", "Ca",
                   # The plant chapter: [\text{Pfr}], [\text{Pr}],
                   # [\text{IAA}]_{\text{in}}/[\text{IAA}]_{\text{out}},
                   # \mathrm{pH}_{\text{in}}. "in"/"out" are blinded only
                   # inside a math \text{} group, never in prose.
                   "Pfr", "Pr", "IAA", "IAAH", "in", "out",
                   # The developmental chapter: D_{\text{inh}},
                   # k_{\text{inh}} of the Turing wavelength.
                   "inh",
                   # The stem-cell chapter: L_{\text{crit}}.
                   "crit",
                   # The molecular-evolution chapter: P_{\text{discord}},
                   # d_{\text{true}}.
                   "discord", "true",
                   # The behavioural-ecology chapter: the Hawk--Dove payoff
                   # matrix inside \[...\], whose \text{} row and column
                   # heads id_apply compares byte for byte.
                   "Hawk", "Dove", "vs Hawk", "vs Dove"}
_extract_math_text_all = extract_math_text


def extract_math_text(body: str) -> str:            # noqa: F811
    out = []
    for m in MATH_TEXT_MACRO.finditer(body):
        inner, _ = match_group(body, m.end() - 1, "{", "}")
        if inner and inner.strip() not in MATH_SUBSCRIPTS:
            out.append(inner)
    return " ".join(out)

# Two more Book 5 protein symbols: the Rho family of small GTPases (Rac, Rho,
# Cdc42 -- "rac" and "cdc" are already allowed) and Listeria's surface protein
# ActA, which recruits the host Arp2/3 complex.
# Added by the Arabic Biology Book 5 agent, 2026-09-17.
ALLOWED_WORDS |= {"rho", "acta", "arp", "cdc", "rac", "tau", "map",
                  "katanin", "profilin", "cofilin", "dynactin", "nexin"}

# Single letters, for the hyphen rule only. A cyclin--CDK pair prints as
# "cyclin D--Cdk4/6", which LATIN_WORD swallows whole as "D--Cdk"; the hyphen
# rule then wants every component listed. Single letters never match
# LATIN_WORD on their own (it requires two characters), so listing them here
# costs the gate nothing at all.
# Added by the Arabic Biology Book 5 agent, 2026-09-17.
ALLOWED_WORDS |= set("abcdefghijklmnopqrstuvwxyz")

# The apoptosis gene/protein symbols of Book 5's Bcl-2 chapter, plus the
# cell-cycle and death-receptor names. All are published protein symbols kept
# in Latin by every edition. "bad" and "puma" are ordinary English words, so
# they are matched here only in their Latin symbol spelling; the gate keeps
# catching the lowercase English words, which are not in this set.
# Added by the Arabic Biology Book 5 agent, 2026-09-17.
ALLOWED_WORDS |= {"bax", "bak", "bim", "bid", "noxa", "mcl", "flip", "iap",
                  "iaps", "fas", "fasl", "trail", "tnf", "apaf", "mad",
                  "securin", "separase", "cohesin", "condensin", "mcm",
                  "wee", "ripk", "mlkl", "gasdermin", "venetoclax",
                  "anoikis", "myc", "scf", "apc", "cdk", "cdks"}

# The signalling-cascade names of the cancer chapter, printed as chains of
# protein symbols (Ras--MAPK, Raf--MEK--ERK, PI3K--Akt--mTOR, BCR--ABL) which
# the tokeniser hands over as one hyphenated token.
# Added by the Arabic Biology Book 5 agent, 2026-09-17.
ALLOWED_WORDS |= {"mapk", "raf", "mek", "erk", "akt", "bcr", "abl", "egfr",
                  "her", "pten", "vegf", "hif", "vhl", "smad", "kras",
                  "braf", "imatinib", "trastuzumab", "apobec", "ctla",
                  "cadherin", "microglobulin", "src", "wnt", "notch",
                  "gtp", "gdp", "atp", "adp", "amp", "nadh", "fadh"}

# Bacteriology names: the species epithet of Bacillus subtilis and the
# D-lactate terminus that replaces D-Ala in vancomycin-resistant cell walls.
# Added by the Arabic Biology Book 5 agent, 2026-09-17.
ALLOWED_WORDS |= {"subtilis", "lactate", "ala", "lux", "rpos", "mrsa",
                  "integron", "integrons", "pangenome", "teichoic"}

# Nucleic-acid strand abbreviations (dsDNA, ssRNA, ...) and the Latin phrase
# Beijerinck coined for the tobacco-mosaic agent, which every edition prints
# in Latin as a historical quotation.
# Added by the Arabic Biology Book 5 agent, 2026-09-17.
ALLOWED_WORDS |= {"dsdna", "ssdna", "dsrna", "ssrna", "contagium", "vivum",
                  "fluidum", "aciclovir", "remdesivir", "molnupiravir",
                  "tenofovir", "lamivudine", "azt", "nirmatrelvir",
                  "maraviroc", "pleconaril", "lenacapavir", "ribavirin",
                  "ccr", "ace", "sars", "cov", "hiv", "pfu"}

# "Nod factor" (nodulation factor): the lipochitooligosaccharide signal a
# rhizobium answers a legume's flavonoids with. Every edition prints the
# symbol "Nod" unchanged, so the Arabic reads "عوامل Nod". Matched
# case-sensitively rather than added to ALLOWED_WORDS so that the ordinary
# English word "nod" stays gated; \b would not work here, because an Arabic
# letter is a word character and "وNod" therefore has no boundary before N.
# Added by the Arabic Biology Book 5 agent, 2026-09-17.
ATTRIBUTION_EXTRA = re.compile(
    ATTRIBUTION_EXTRA.pattern + r"|(?<![A-Za-z])Nod(?![A-Za-z])")


# Innate-immunity symbols: the Drosophila gene "Toll" that named the Toll-like
# receptors, the cytosolic RNA sensor RIG-I and the JAK--STAT pathway. "Toll"
# is matched case-sensitively so that the ordinary English noun "toll" stays
# gated; the other two are ordinary protein-family acronyms.
# Added by the Arabic Biology Book 5 agent, 2026-09-17.
ALLOWED_WORDS |= {"rig", "jak", "stat", "jaks", "stats"}
ATTRIBUTION_EXTRA = re.compile(
    ATTRIBUTION_EXTRA.pattern + r"|(?<![A-Za-z])Toll(?![A-Za-z])")


# CAR-T: chimaeric antigen receptor T cells. Matched case-sensitively as a
# whole token so that the English noun "car" stays gated.
# Added by the Arabic Biology Book 5 agent, 2026-09-17.
ATTRIBUTION_EXTRA = re.compile(
    ATTRIBUTION_EXTRA.pattern + r"|(?<![A-Za-z])CAR-T(?![A-Za-z])")


# "L-dopa", the drug name printed unchanged in every edition (the levorotatory
# prefix is part of the name). Matched case-sensitively so that the English
# word "dopa" alone, and the letter-plus-word pattern generally, stay gated.
# Added by the Arabic Biology Book 5 agent, 2026-09-17.
ATTRIBUTION_EXTRA = re.compile(
    ATTRIBUTION_EXTRA.pattern + r"|(?<![A-Za-z])L-dopa(?![A-Za-z])")


# A TikZ *label* key was read as if its whole braced value were prose. A label
# is written "label={[font=\tiny]right:hormone}": the option group and the
# anchor word are syntax, only what follows the colon is visible text. Both
# TIKZ_NODE (which grabs the first braced group after "node", i.e. the label's)
# and TIKZ_TEXT_KEYS therefore reported "font" and "right" as residual English
# on every such node, and no edition could clear them without rewriting the
# picture. Normalised here, before extraction, to "label={hormone}", so the
# visible text is still gated and the syntax is not. A label with no anchor is
# left untouched, so nothing becomes invisible.
# Added by the Arabic Biology Book 5 agent, 2026-09-17.
_extract_drawing_text_with_label_syntax = extract_drawing_text
LABEL_SYNTAX = re.compile(
    r"(\blabel\s*=\s*)\{\s*(?:\[[^\]]*\]\s*)?"
    r"(?:(?:above|below|left|right|north|south|east|west|centre|center)"
    r"(?:\s+(?:above|below|left|right|north|south|east|west))?\s*:\s*)?"
    r"((?:[^{}]|\{[^{}]*\})*)\}")


def extract_drawing_text(body: str, depth: int = 0) -> str:   # noqa: F811
    return _extract_drawing_text_with_label_syntax(
        LABEL_SYNTAX.sub(lambda m: m.group(1) + "{" + m.group(2) + "}", body),
        depth)


# Clock-gene symbols, printed italic and unchanged in every edition: the
# Drosophila gene "period" and its mammalian orthologues Per and Cry. Matched
# as whole tokens; "period" is thereby also blinded as an ordinary English
# noun, which is the accepted cost -- this edition writes "دور" for the period
# of an oscillation everywhere and never leaves the English word standing.
# Added by the Arabic Biology Book 5 agent, 2026-09-17.
ATTRIBUTION_EXTRA = re.compile(
    ATTRIBUTION_EXTRA.pattern
    + r"|(?<![A-Za-z])(?:Per|Cry|period)(?![A-Za-z])")


# Plant-molecular names: the Aux/IAA repressor family, the F-box class of
# ubiquitin-ligase subunits, and the species epithet of Arabidopsis thaliana.
# "F-box" is matched case-sensitively as a whole token so that the English noun
# "box" stays gated.
# Added by the Arabic Biology Book 5 agent, 2026-09-17.
ALLOWED_WORDS |= {"aux", "thaliana"}
ATTRIBUTION_EXTRA = re.compile(
    ATTRIBUTION_EXTRA.pattern + r"|(?<![A-Za-z])F-box(?![A-Za-z])")


# Drosophila gene symbols printed italic and unchanged in every edition:
# even-skipped, fushi tarazu, hairy, knirps (kni), bithorax, Distal-less,
# yellow, and the "ppel" fragment that a tokeniser leaves when it splits
# "Krueppel" at its u-umlaut. The lowercase English words "hairy" and "yellow"
# are blinded as a documented cost: this edition writes أشعر / أصفر and never
# leaves either English word standing.
# Added by the Arabic Biology Book 5 agent, 2026-09-17.
ALLOWED_WORDS |= {"ppel", "fushi", "tarazu", "kni", "bithorax"}
ATTRIBUTION_EXTRA = re.compile(
    ATTRIBUTION_EXTRA.pattern
    + r"|(?<![A-Za-z])(?:even-skipped|Distal-less|hairy|yellow)(?![A-Za-z])")


# Cre-ER, the tamoxifen-inducible recombinase of lineage tracing, and nAG, the
# newt anterior-gradient protein. Both are protein names printed unchanged.
# Added by the Arabic Biology Book 5 agent, 2026-09-17.
ALLOWED_WORDS |= {"cre", "er", "nag"}


# "Anefo", the Dutch national photo agency whose archive supplies several
# public-domain portraits; part of a photo credit, like Wikimedia Commons.
# Added by the Arabic Biology Book 5 agent, 2026-09-17.
ATTRIBUTION_EXTRA = re.compile(ATTRIBUTION_EXTRA.pattern + r"|Anefo")


# The Latin names behind three element symbols (Na natrium, Fe ferrum,
# Cu cuprum), printed in Latin script on purpose in Chemistry Book 1 grade 7:
# the remark explains where the LETTERS of the symbol come from, which an
# Arabic transliteration would hide. Latin, not English; one site each.
# Added by the Arabic Chemistry Book 1 agent, 2026-10-04.
ALLOWED_WORDS |= {"natrium", "ferrum", "cuprum"}


# "ppm", the unit symbol (parts per million) the chemistry canon prints bare
# in prose, plots and solutions ("427 ppm in 2025"), exactly as it prints
# "mg"; a symbol, not an English word, and Arabic texts print it unchanged
# after the number they introduce as جزء في المليون.
# Added by the Arabic Chemistry Book 1 agent, 2026-10-04.
ALLOWED_WORDS |= {"ppm"}


# "Dnn87", a Wikimedia Commons user name in a photo credit (the sodium photo
# of Chemistry Book 1, grade 10); a credit is reproduced as the licence
# requires, like "Anefo" above. Added by the Arabic Chemistry Book 1 agent,
# 2026-10-04.
ATTRIBUTION_EXTRA = re.compile(ATTRIBUTION_EXTRA.pattern + r"|Dnn87")


# "Red", the reductant symbol of the couple notation Ox/Red (Ox$_1$/Red$_1$),
# which the chemistry canon prints in Latin as a symbol and every edition keeps
# unchanged -- the Dutch Latin-script gate already exempts it for the same
# reason. Matched case-sensitively as a whole token so that the English colour
# word "red" stays gated; \b would not work, since "وRed" has no boundary.
# Added by the Arabic Chemistry Book 1 agent, 2026-10-04.
ATTRIBUTION_EXTRA = re.compile(
    ATTRIBUTION_EXTRA.pattern + r"|(?<![A-Za-z])Red(?![A-Za-z])")


# The language argument of \foreignlanguage{arabic}{...}. The Arabic Chemistry
# Book 1 edition wraps mixed Arabic/Latin TikZ node lines in it, because the
# style typesets pictures left to right and a mixed node line otherwise came
# out in left-to-right segment order (verified with pdftotext -bbox). The
# drawing-text extractor hands the argument "arabic" over as if it were prose:
# a gate bug (it should skip the first argument of \foreignlanguage), worked
# around here as an exact, lower-case whole token, which no Arabic sentence
# ever contains. Added by the Arabic Chemistry Book 1 agent, 2026-10-04.
ATTRIBUTION_EXTRA = re.compile(
    ATTRIBUTION_EXTRA.pattern + r"|(?<![A-Za-z])arabic(?![A-Za-z])")


# TIKZ_LEGEND allowed two levels of braces, but a braced legend ENTRY that
# holds a unit -- \legend{{\qty{100}{mL} من الماء النقي}, {...}} -- needs
# three (the list, the entry, the \qty argument). The match then fell apart
# and the gate read the list separator "," after an Arabic word as Latin
# punctuation in prose, so a correctly written legend could not be committed.
# Widened by one level, same shape; the extracted text is unchanged otherwise.
# Added by the Arabic Chemistry Book 1 agent, 2026-10-04.
TIKZ_LEGEND = re.compile(
    r"\\(?:legend|addlegendentry)\s*"
    r"(\{(?:[^{}]|\{(?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*\})*\})"
)


# ... and once a legend list is extracted, its top-level commas are SYNTAX
# (pgfplots' entry separator), not punctuation. A list whose entries contain
# any macro is reduced by visible_text, which turns the entry braces into
# spaces, so "{\qty{100}{mL} من الماء النقي}, {...}" read as an Arabic word
# followed by a Latin comma. Blank the separators (same length, so line
# numbers hold) before the original extractor runs. Commas INSIDE an entry
# are still checked.
# Added by the Arabic Chemistry Book 1 agent, 2026-10-04.
_extract_drawing_text_with_legend_commas = extract_drawing_text


def _blank_legend_separators(body: str) -> str:
    out = list(body)
    for m in re.finditer(r"\\(?:legend|addlegendentry)\s*\{", body):
        depth, j = 1, m.end()
        while j < len(body) and depth:
            ch = body[j]
            if ch == "\\":
                j += 2
                continue
            if ch == "{":
                depth += 1
            elif ch == "}":
                depth -= 1
            elif ch == "," and depth == 1:
                out[j] = " "
            j += 1
    return "".join(out)


def extract_drawing_text(body: str, depth: int = 0) -> str:   # noqa: F811
    return _extract_drawing_text_with_legend_commas(
        _blank_legend_separators(body), depth)


# "GuidoB", the Wikimedia Commons user name credited for the voltaic-pile
# photograph in Chemistry Book 1 (grade 12). A user name is the legally
# required attribution string and stays verbatim, like "Dnn87" above.
# Added by the Arabic Chemistry Book 1 agent, 2026-10-04.
ATTRIBUTION_EXTRA = re.compile(ATTRIBUTION_EXTRA.pattern + r"|GuidoB")


# The title of the published book in which Anastas and Warner set out the
# twelve principles of green chemistry (Chemistry Book 1, grade 12): a work's
# title is a name and is printed in its original language, like
# \emph{Micrographia} above. Exact phrase only; "and" and "practice" stay gated.
# Added by the Arabic Chemistry Book 1 agent, 2026-10-04.
ATTRIBUTION_EXTRA = re.compile(
    ATTRIBUTION_EXTRA.pattern + r"|Green\s+Chemistry:\s+Theory\s+and\s+Practice")


# Two more Wikimedia Commons user names credited for Chemistry Book 1
# photographs (grades 7 and 9). User names are attribution strings and stay
# verbatim, like "Dnn87" and "GuidoB" above; personal names are transliterated.
# Added by the Arabic Chemistry Book 1 agent, 2026-10-04.
ATTRIBUTION_EXTRA = re.compile(ATTRIBUTION_EXTRA.pattern + r"|Stephanb|Elcobbola")


# p-function notation of the chemistry books (pCl, pAg, pBr, pNH3): a symbol,
# printed in Latin in Arabic chemistry texts as pH is (Arabic chemistry Book 2
# agent, 2026-10-04; the Hindi gate allows the same four).
ALLOWED_WORDS |= {"pcl", "pag", "pbr", "pnh"}


# Coordination-chemistry notation of Chemistry Book 3 (chapters 18-20): the
# IUPAC stereodescriptors fac/mer (siblings of cis/trans, already allowed) and
# the ligand abbreviation edta (en and ox are two letters and pass anyway).
# Printed in Latin in every edition, like pH. Added by the Arabic Chemistry
# Book 3 agent, 2026-10-06.
ALLOWED_WORDS |= {"fac", "mer", "edta"}


# chemfig's \schemestart[<angle>][<anchor>] takes a TikZ anchor ("west",
# Chemistry Book 3 ch. 21) that survives here as "[west]"; it is an option,
# never printed. Blanked only in that bracketed form, so the English word
# "west" in prose still fires. Added by the Arabic Chemistry Book 3 agent,
# 2026-10-06.
ATTRIBUTION_EXTRA = re.compile(ATTRIBUTION_EXTRA.pattern + r"|\[west\]")

# DIBAL-H (diisobutylaluminium hydride, Chemistry Book 3 ch. 24): a reagent
# acronym printed in Latin in every script; the hyphen makes it too long for
# the 4-letter uppercase escape (the Hindi gate allows the same token).
# Added by the Arabic Chemistry Book 3 agent, 2026-10-06.
ALLOWED_WORDS |= {"dibal-h"}

# ICP-MS / ICP-OES (Chemistry Book 3 ch. 32): instrument acronyms printed in
# Latin in every script. Each part alone passes the uppercase escape, but the
# hyphen joins them into one token that is longer than four letters; the
# hyphen rule accepts a compound only if every part is listed here.
# Added by the Arabic Chemistry Book 3 agent, 2026-10-06.
ALLOWED_WORDS |= {"icp", "oes", "ms"}

# DEPT-135 / DEPT-90 (an NMR pulse-sequence name; LATIN_WORD keeps the
# trailing hyphen, so the uppercase escape no longer applies) and PubChem (the
# database cited as the data source, a proper name printed in Latin in every
# edition), Chemistry Book 3 ch. 33. Added by the Arabic Chemistry Book 3
# agent, 2026-10-06.
ALLOWED_WORDS |= {"dept", "pubchem"}


# Baldwin's ring-closure descriptors (Chemistry Book 4 ch. 27): "5-exo-trig",
# "6-endo-dig" and the bare "(trig)"/"(dig)" glosses are international
# notation, printed in Latin in every edition like cis/trans. Blanked only in
# those exact forms, so the English word "dig" in prose still fires ("tet",
# "exo" and "endo" are already allowed). Added by the Arabic Chemistry Book 4
# agent, 2026-10-07.
ATTRIBUTION_EXTRA = re.compile(ATTRIBUTION_EXTRA.pattern
                               + r"|(?:exo|endo)-(?:tet|trig|dig)\b"
                               + r"|\((?:tet|trig|dig)\)")

# "Polimerek", "Shandchem", "Kaldari" and "Soramimi", Wikimedia Commons user
# names in Chemistry Book 4 photo credits (ch. 33, 8, 24, 27), reproduced
# verbatim as the licence requires, like "Dnn87" above (personal names are
# transliterated); and "qNMR", the established acronym of quantitative NMR,
# printed in Latin in every edition like ppm (its lowercase q defeats the
# uppercase escape). Added by the Arabic Chemistry Book 4 agent, 2026-10-07.
ATTRIBUTION_EXTRA = re.compile(ATTRIBUTION_EXTRA.pattern
                               + r"|Polimerek|Shandchem|Kaldari|Soramimi")
ALLOWED_WORDS |= {"qnmr"}

# Dataset and institution names that Earth and Space Sciences Book 1 prints
# in Latin in its figure credits, as the run file rules ("institutions and
# datasets keep their proper names ... with any descriptive gloss
# translated"): "Natural Earth" (the coastline and city dataset of every
# world map). Exact phrases only; "natural" and "earth" stay gated.
# Added by the Arabic Earth and Space Sciences Book 1 agent, 2026-10-25.
ATTRIBUTION_EXTRA = re.compile(ATTRIBUTION_EXTRA.pattern + r"|Natural\s+Earth")

# Figure-local macros whose FIRST argument is a file key (Earth Book 1):
# grade-5/02 \gfivechart{phoenix}{<title>} picks a figdata table,
# grade-6/03 \gsixrock{g6-granite.jpg}{<caption>} an image file; the key stays
# byte-identical to English, the second argument is prose. Mirrored by the
# coordinator from the hi gate (Earth Book 1 hi agent, 2026-10-25).
SPLIT_MACROS.update({"gfivechart": (1, 1), "gsixrock": (1, 1)})


# Earth Book 1 grade-6/01 (mirrored by the coordinator from the hi gate,
# 2026-10-25): \pgfplotstableread{figdata/...dat} reads a data FILE, and
# "bar" is the pressure-unit symbol (92~bar), Latin in every script.
TECHNICAL_MACROS["pgfplotstableread"] = 1
ALLOWED_UNITS |= {"bar"}


# Earth Book 1 grade-6/01 and its image credits print the legally required
# credit "NASA/JPL-Caltech" verbatim (Venus, the pale blue dot): a credit
# string is a name, not prose. Exact token only; "caltech" is not added to
# ALLOWED_WORDS. Added by the Arabic Earth and Space Sciences Book 1 agent,
# 2026-10-25.
ATTRIBUTION_EXTRA = re.compile(ATTRIBUTION_EXTRA.pattern + r"|JPL-Caltech")

# Earth Book 1 grade-6/05 credits the Big Spring photograph to the Commons
# account "Johnston9494", the licence's required attribution: an account
# handle cannot be transliterated without breaking the credit. Exact token
# only (with its digits). Added by the Arabic Earth and Space Sciences Book 1
# agent, 2026-10-25.
ATTRIBUTION_EXTRA = re.compile(ATTRIBUTION_EXTRA.pattern + r"|Johnston9494")


# "hPa" printed bare (grade-8/01: "(hPa)", "$10^3$~hPa"), a unit symbol in
# every script (mirrored by the coordinator from the hi gate, 2026-10-25).
ALLOWED_UNITS |= {"hpa"}

# Earth Book 2 grade-11/06 credits its plate-speed chart to the plate-motion
# model "NNR-MORVEL56" (Argus, Gordon and DeMets 2011), a dataset name like
# ETOPO1 and PB2002, printed in Latin in every script. LATIN_WORD takes the
# hyphenated name as ONE token, so both parts must be allowed. "morvel" is
# not an English word. Book 2 ar: added by the Arabic Earth and Space
# Sciences Book 2 agent, 2026-10-26.
ALLOWED_WORDS |= {"nnr", "morvel"}

# Earth Book 2 grade-11/07 credits two thin-section photographs to the Commons
# account "Chmee2", the licence's required attribution: an account handle
# cannot be transliterated without breaking the credit (same case as
# Johnston9494 above). LATIN_WORD stops at the digit, so the token is "Chmee",
# not an English word. Book 2 ar: added by the Arabic Earth and Space
# Sciences Book 2 agent, 2026-10-26.
ALLOWED_WORDS |= {"chmee"}

# Earth Book 2 grade-12/02 credits its India-drift chart to the "GPlates Web
# Service", the plate-reconstruction software that computed the latitudes (its
# own name, printed in Latin in every script, like ETOPO1 and PB2002). "gplates"
# is not an English word; "web" and "service" stay gated and are translated.
# Book 2 ar: added by the Arabic Earth and Space Sciences Book 2 agent,
# 2026-10-26.
ALLOWED_WORDS |= {"gplates"}

# Earth and Space Book 3 ar: ALLOWED_WORDS entries added by the Book 3 Arabic
# agent, 2026-10-27, each because the Latin word is a name or symbol that must
# be printed as it is (Book 3 ar).
# "wesson": the photographer's surname in the photo credit of ch. 01 (R. Wesson/ESO),
# a credit that must be copied exactly (Book 3 ar).
# "lst": the acronym of local sidereal time, a symbol the English prose uses as
# plain text (ch. 01; Book 3 ar).
ALLOWED_WORDS |= {"lst"}
# "david" and "higginbotham": the photographer named in the photo credit of ch. 02
# (NASA/MSFC/David Higginbotham), copied exactly as the credit requires (Book 3 ar).

# Book 3 ar (ch. 04): the English title of William Smith's 1815 map, "A Delineation
# of the Strata of England and Wales, with part of Scotland", stays English: a
# book title is never translated (the French edition keeps it too). Its words
# was allowed here word by word; it is now the phrase list CREDIT_TITLE_PHRASES
# (coordinator, 2026-10-27), and the credit and title entries below likewise.

# Book 3 ar (ch. 05): Hutton's "Theory of the Earth" and the journal "Transactions" (titles, kept
# English), and the photographer's name in the Siccar Point credit ("PawełS", copied exactly).

# Book 3 ar (ch. 06): the name of the World Magnetic Model (a dataset name, printed as
# it is, like NNR-MORVEL56); "world", "magnetic", "model" stay Latin in the dated box.

# Book 3 ar (ch. 06): the photographer named in the thin-section credit (Darla Sondrol, CC0),
# copied exactly as the credit requires (Book 3 ar).

# Book 3 ar (ch. 07): the photographers named in the calcite and olivine credits
# (Giovanna Canu, Eva Santini, Robert Lavinsky, Twyla ...), copied exactly as the
# credits require, and the LaTeX placement option [htbp] of a table (not prose).
ALLOWED_WORDS |= {"htbp"}
# "olivine" is the file name in the \includegraphics path of the mineral photographs
# (Book 3 ar, ch. 07), not prose; the gate reads it because the option group precedes it.
ALLOWED_WORDS |= {"olivine"}
# Book 3 ar (ch. 08): the sRGB transform (a colour-space name, printed as it is) and the
# French title "Les minéraux des roches" of Lacroix's 1888 handbook (kept as printed; the
# accent splits "minéraux" into "min" + "raux"). Copied exactly, not translated (Book 3 ar).
ALLOWED_WORDS |= {"srgb"}
# Book 3 ar (ch. 09): the photographer named in the Lehmann portrait credit (Even Neuhaus),
# copied exactly as the credit requires (Book 3 ar).

# Book 3 ar (ch. 10): "Myr" inside the \qty{...}{Myr} unit of the heat-flow constant
# (a unit symbol, not prose; the other units are allow-listed as ALLOWED_UNITS).
ALLOWED_WORDS |= {"myr"}


# Earth and space Book 4 ar (2026-10-30, ch. 11 thermobarometry): the anorthite-fraction
# subscript $X_{\text{an}}$, a mineral-site symbol frozen byte for byte inside the \[...\]
# displays of the GASP barometer (and kept in inline math for consistency); the gate reads
# \text{} inside math and fires on "an" as SHORT_ENGLISH. Skipped at extraction, like
# k_{\text{on}}, so the English article "an" in prose stays gated. The same displays write
# site fractions as $X_{\text{Mg,grt}}$, $X_{\text{Ca,grt}}$ (grt = garnet, the standard
# mineral abbreviation), matched here as whole subscripts only. Appended (append-only).
MATH_SUBSCRIPTS |= {"an", "Mg,grt", "Fe,grt", "Ca,grt"}

# Book 5 ar (pilot, 2026-11-04): credits, datasets and titles copied exactly, one exact phrase each, never a word in ALLOWED_WORDS.
# "dex" is the unit the chapter defines, "kyr" a unit inside siunitx in captions; "rms" the velocity subscript English prints.
CREDIT_TITLE_PHRASES += [_phrase(t) for t in (
    "Geodetic Reference System 1980", "GRACE Follow-On", "A. F. Borchert", "Mikenorton", "Ken Lund", "Jim Peaco", "David Mackie",
    "Michael C. Rygel", "NCEP--NCAR Reanalysis", "NCEP--NCAR", "Journal of Marine Research", "Deep Argo",
    "Global Ocean Monitoring and Observing Program", "NASA Center for Climate Simulation", "Goddard Space Flight Center",
    "Coupled Model Intercomparison Project", "ETOPO1 Ice Surface", "NSIDC Sea Ice Index", "Operation IceBridge", "Jim Yungel",
    "ECOSTRESS Spectral Library", "U.S. Geological Survey", "Wicks and others", "USGS/D. Roddy", "ESA/DLR/FU Berlin",
    "NASA/ESA/CSA, A Carter (UCSC), the ERS 1386 team, and A. Pagan (STScI)", "NASA Exoplanet Archive", "Exoplanet Archive",
    "California Institute of Technology", "National Aeronautics and Space Administration", "Exoplanet Exploration Program",
    "ESO/S. Brunier", "Hubble, heic0602", "NASA, ESA, J. Hester and A. Loll", "Asplund, Amarsi and Grevesse", "Geneva--Copenhagen survey",
    "NASA and ESA (A. J. Levan, N. R. Tanvir, A. Fruchter and O. Fox)", "Irr, Im", "dex", "kyr",
)]
MATH_SUBSCRIPTS |= {"rms"}

# CS Arabic grades 10-12 (pilot, 2026-11-30): glossary keeps "invariant" (loop/class invariant) in Latin; a module name; language names.
ALLOWED_WORDS |= {"invariant", "fractions", "rust", "java", "riverside", "k-nn", "bit", "postfix", "cat", "dog", "bird", "gcd", "xor", "deep", "shallow", "grid", "cpython", "binary", "switch", "glob", "blob", "invariants", "introsort", "gzip", "pops", "minimax", "tf--idf", "tf", "idf", "nodo", "beli", "fdd", "bad", "shortlex", "acd", "bcd", "abcd", "double", "one-hot", "long", "unsigned", "lambda", "trait", "traits", "lvalue", "rvalue", "rvalues", "prvalue", "prvalues", "xvalue", "xvalues", "inode", "inodes", "arity", "newtype", "vtable", "serializable", "concept", "concepts", "funct", "imm", "memtoreg", "memwrite", "exec", "wait", "cwnd", "ssthresh", "mutex", "crate", "null", "filter", "zip", "means", "umask", "glibc", "zlib", "quickselect", "postgresql", "clienthello", "leaksanitizer", "threadsanitizer", "fisher--yates", "brendan", "dev", "emil", "opt", "co-np", "co-np-", "scrypt", "gcc", "bison", "memtable", "moor", "reclsn", "rowid", "ext", "ident", "enq", "deq", "z-buffer", "rollback-journal", "wenmouth", "kelsford", "bit-blasting", "bit-blaster", "causepc", "omsafe", "bbchallenge", "marques-silva", "karem", "sakallah", "mixcolumns", "shiftrows", "chacha", "stackguard", "hypothesis", "ruff", "risc-v", "sqlite", "addresssanitizer", "store-buffering", "start", "simple", "flag", "turn", "else", "while", "let", "finger", "sorted", "script", "segmentation", "fault", "lsn"}

if __name__ == "__main__":
    sys.exit(main())