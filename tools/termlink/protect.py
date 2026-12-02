"""Spans of a source file that must never be touched.

Everything a link would break: math, comments, macro arguments, environment
names and their key arguments (wrapping a term inside \\begin{solution}{exo:...}
once blew up the build).

Deliberately NOT protected, because links are wanted there: tabular bodies (a
grade book puts real prose in its cells, and Book 5 links two terms inside a
table row), omfigure captions (Book 5 has 27 links in captions), and method
bodies (imperative prose -- exactly where a young reader needs the link).

Writing a pattern (here or in a book's EXTRA_PROTECT): NEVER CONSUME A `$`.
The whole list is one alternation scanned left to right, so a pattern that eats
an opening $ leaves the inline-math rule pairing the *closing* $ with the next
formula's opening one -- and from there every span is masked inside out for the
rest of the file. It reports no error; the link count just quietly collapses
(one such pattern cost Book 3 a thousand links before it was noticed). Match a
trailing $ with a lookahead, never with a literal.
"""
import re

MATH_ENVS = (r'align\*?|alignat\*?|equation\*?|gather\*?|multline\*?|aligned|'
             r'cases|dcases|subequations|tikzpicture|array|matrix|pmatrix|'
             r'bmatrix|Bmatrix|vmatrix|Vmatrix|smallmatrix|psmallmatrix|'
             r'bsmallmatrix|verbatim|lstlisting|axis|scope')

GROUP = r'(?:[^{}]|\{[^{}]*\})'      # a brace group, one level of nesting
GROUP2 = r'(?:[^{}]|\{' + GROUP + r'*\})'   # two levels of nesting

BASE_PROTECT = [
    # A comment runs to end of LINE. The whole list is compiled with re.S, so
    # `%.*` would run to end of FILE -- and a line-final % is the standard way
    # to kill the space after a tikzpicture, so that one % silently swallowed
    # the rest of the chapter (it did, in 90 of 354 files). \% is not a comment.
    r'(?<!\\)%[^\n]*',
    r'\$\$.*?\$\$', r'(?<!\\)\$(?:\\.|[^$\\])*\$',
    # (?<!\\) or the row break \\[4pt] reads as the start of display math and
    # masks everything up to the next real \] -- 3.4 KB of prose in
    # parts/bachelor-1/02-counting.tex alone.
    r'(?<!\\)\\\[.*?\\\]',
    r'\\begin\{(' + MATH_ENVS + r')\}.*?\\end\{\1\}',
    # the second argument takes a brace group too: an \omterm display of
    # quoti\"{e}nt that this does not match would be re-wrapped on every run
    r'\\(?:label|index|cref|Cref|ref|pageref|nameref|eqref|input|ominput|ominputsol|hyperref'
    r'|href|hypertarget|hyperlink|omterm|texorpdfstring)\{[^{}]*\}(?:\{' + GROUP + r'*\})?',
    # Raster includes: never link inside a filename (\omimg first arg, graphicx).
    r'\\omimg\{[^{}]*\}',
    r'\\includegraphics(?:\[[^\]]*\])?\s*\{[^{}]*\}',
    # siunitx arguments are typeset in MATH mode, so a link inside one is a
    # \hyperref in math -- and an accented or non-Latin character there expands
    # to an invalid escape, drops characters from the page and still exits 0.
    # Nothing else masked these, so the linker itself minted the defect:
    # \qty{50}{\omterm{...}{nucleotides}/s} shipped in Books 2 and 3, found by
    # the Portuguese Book 2 agent, 2026-09-05. Note this masks the NUMBER
    # argument too, which is correct: it is mathematics, never prose.
    r'\\qty(?:\[[^\]]*\])?\s*\{' + GROUP + r'*\}\s*\{' + GROUP + r'*\}',
    r'\\qtyrange(?:\[[^\]]*\])?\s*\{' + GROUP + r'*\}\s*\{' + GROUP
    + r'*\}\s*\{' + GROUP + r'*\}',
    r'\\(?:qtylist|numrange)(?:\[[^\]]*\])?\s*\{' + GROUP + r'*\}\s*\{'
    + GROUP + r'*\}',
    r'\\(?:num|numlist|unit|si|SI)(?:\[[^\]]*\])?\s*\{' + GROUP + r'*\}',
    # Chemistry: a formula or an equation is never prose. \ce{} is typeset by
    # mhchem's own parser (a link inside it breaks the parse), and \chemfig{}
    # is a drawing; both nest braces two levels deep (\ce{^{14}_{6}C},
    # \chemfig{C(-[2]{H})}), hence GROUP2. \ghs{} takes a pictogram code.
    r'\\(?:ce|chemfig|ghs)(?:\[[^\]]*\])?\s*\{' + GROUP2 + r'*\}',
    # Macro arguments that are code, not prose (Book 2 found both breaking the
    # build once linked, 2026-10-02): key names in \omperiodictable's options
    # ("f block=false"), chemfig scheme arrows with their labels
    # (\arrow{->[label][label]}), \chemmove's TikZ code and \omorbs' spins.
    r'\\omperiodictable(?:\[[^\]]*\])?',
    # Earth series: the bold Part headings of a weekend problem
    # (\noindent\textbf{Part III --- The forcing.}) are headings, never linked,
    # in every edition's word for Part (es and nl linked terms inside them,
    # Earth Book 1 wave 1, 2026-10-25). Keep the Roman numeral in the heading.
    r'\\textbf\{(?:Part|Partie|Parte|Deel|Bagian|भाग|الجزء)\s+[IVX]+\b' + GROUP + r'*\}',
    # Earth series: lithology swatches (\omlith{limestone}: the argument is a
    # TikZ style name) and the vertical-exaggeration label's number.
    r'\\(?:omlith|omve|omwx)(?:\[[^\]]*\])?\s*\{' + GROUP + r'*\}',
    # Computer science series (2026-11-19): code is never prose. Inline code
    # (\code{..} detokenizes its argument, so a link inside it prints the macro's
    # name), typewriter text, keys, menu paths, URLs, and the file paths and
    # line ranges of \omcode / \omcodes / \omoutput.
    r'\\(?:code|texttt|key|menu|url|path|lstinline)\s*\{' + GROUP2 + r'*\}',
    r'\\omcode\{[^{}]*\}\{[^{}]*\}\{[^{}]*\}',
    r'\\omcodes\{[^{}]*\}\{[^{}]*\}',
    r'\\omoutput(?:\[[^\]]*\])?\{[^{}]*\}',
    # typing drills are English text the reader types (2026-11-29: the fr linker linked three words in them)
    r'\\ompassage\{[^{}]*\}\{' + GROUP2 + r'*\}',
    r'\\begin\{(?:forest|bytefield|circuitikz|lstlisting)\}.*?\\end\{(?:forest|bytefield|circuitikz|lstlisting)\}',
    # inline TikZ (Book 1 report, 2026-10-23): \tikz[...]{...} or \tikz ...; is
    # drawing code; a link inside it breaks the build
    r'\\tikz(?:\[(?:\{[^{}]*\}|[^\]{}])*\])?\s*\{' + GROUP2 + r'*\}',
    r'\\tikz(?:\[(?:\{[^{}]*\}|[^\]{}])*\])?\s*\\[^;]*;',
    r'\\arrow(?:\[[^\]]*\])?\{' + GROUP + r'*\}(?:\[[^\]]*\])*',
    r'\\(?:chemmove|omorbs)(?:\[[^\]]*\])?\s*\{' + GROUP2 + r'*\}',
    # Key=value settings and figure keys (Book 1, 2026-10-02): "atom" was
    # linked inside \setchemfig{atom sep=...}, chemfig ignored the key and
    # two rows went overfull; a link in \irpanel{key} was a fatal error.
    r'\\(?:setchemfig|irpanel)\s*\{' + GROUP2 + r'*\}',
    # a heading may nest \texorpdfstring{}{} or \ref{}; without the nesting the
    # heading is not masked and the link ends up in the contents and the
    # running head, where it has no business being
    r'\\(?:chapter|section|subsection|part)\*?\{' + GROUP + r'*\}',
    # a defining \emph{term}\index{...} is never linked: inside the definition
    # of "outer measure", the inner word "measure" must not link away.
    r'\\emph\{' + GROUP + r'*\}\s*\\index\{' + GROUP + r'*\}',
    # a braced optional title -- \begin{theorem}[{Ideals of $K[X]$}] -- must be
    # taken whole, or the guard stops at the first ] and leaves an odd number of
    # $ behind, which desynchronises inline-math masking for the rest of the file
    r'\\begin\{[a-zA-Z*]+\}\[(?:\{[^{}]*\}|[^\]{}])*\]',
    # one level of nesting, so a column spec \begin{tabular}{>{\bfseries}l} is
    # masked whole
    r'\\begin\{[a-zA-Z*]+\}\{' + GROUP + r'*\}',
    r'\\(?:begin|end)\{[a-zA-Z*]+\}',
]


def masker(extra=()):
    rx = re.compile("|".join(list(BASE_PROTECT) + list(extra)), re.S)

    def mask(s):
        m = bytearray(len(s))
        for mt in rx.finditer(s):
            for i in range(mt.start(), mt.end()):
                m[i] = 1
        return m

    return mask
