"""Book 5 -- nl. Curation only; the rules live in tools/termlink/.

The nl pilot edition (2026-11-29). STOP keeps a term linkable in its own chapter and nowhere else; DROP removes it
everywhere. Curated from this edition's link census against the English twin. Regenerate with:
  python3 tools/link_defined_terms.py --book 5 --lang nl --unwrap --apply
  python3 tools/link_defined_terms.py --book 5 --lang nl --apply
"""
_G = r'(?:[^{}]|\{[^{}]*\})'
# Structural masks: code identifiers, listing and output captions' include arguments, chart heads. Not prose in any
# language.
EXTRA_PROTECT = [
    r'\\texttt\{' + _G + r'*\}',
    r'\\code\{' + _G + r'*\}',
    r'\\omcode\{[^{}]*\}\{[^{}]*\}\{[^{}]*\}',
    r'\\omcodes\{[^{}]*\}\{[^{}]*\}',
    r'\\omoutput(?:\[[^\]]*\])?\{[^{}]*\}',
    r'\\begin\{(?:omchart|openingchart)\}\{[^{}]*\}\{[^{}]*\}',
]
AMBIG_POLICY = "drop"
STOP = {"Levendigheid", "Opvulling", "Opvullingen", "Preservatie", "Preservaties", "Progressie", "Progressies", "Reductie", "Reducties", "abstractie", "abstracties", "affien", "afval", "bereikbaar", "bereikbaarheid", "beschermd goed", "beschermde goederen", "capaciteit", "capaciteiten", "checkpoint", "checkpoints", "codering", "coderingen", "configuratie", "configuraties", "container", "containers", "correct", "deadline", "deadlines", "definitie", "definities", "domineert", "domineren", "efficiëntie", "efficiënties", "eis", "eisen", "frame", "frames", "gast", "gasten", "geclusterd", "handvat", "handvatten", "host", "hosts", "kernel", "kernels", "leider", "leiders", "levend", "levendigheid", "lineair", "monitor", "monitors", "niet-triviaal", "opvulling", "opvullingen", "orde", "ordes", "overdekkend", "overschaduwen", "overschaduwt", "pagina", "pagina's", "parallellisme", "parallellismen", "preservatie", "preservaties", "progressie", "progressies", "quadruple", "quadruples", "reductie", "reducties", "semantisch", "serieel", "snede", "sneden", "stub", "stubs", "tegel", "tegels", "tijdelijke variabele", "tijdelijke variabelen", "toepassing", "toepassingen", "token", "tokens", "trap", "traps", "trigger", "triggers", "veilig", "verifieerder", "verifieerders", "werk"}  # drafted from book5_en.py STOP by claude-haiku-5-5 (stop_draft.py), 2026-11-29
NO_CAPITAL = set()
EXTRA = {}
DROP = set()
DERIVED = {}
