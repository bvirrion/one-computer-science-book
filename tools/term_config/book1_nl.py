"""Book 1 -- nl. Curation only; the rules live in tools/termlink/.

The nl pilot edition (2026-11-29). STOP keeps a term linkable in its own chapter and nowhere else; DROP removes it
everywhere. Curated from this edition's link census against the English twin. Regenerate with:
  python3 tools/link_defined_terms.py --book 1 --lang nl --unwrap --apply
  python3 tools/link_defined_terms.py --book 1 --lang nl --apply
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
STOP = {"argument", "argumenten", "blok", "blokken", "formule", "formules", "invoer", "invoeren", "kern", "kernen", "klasse", "klassen", "klok", "klokken", "lengte", "lengtes", "record", "records", "sleutel", "sleutels", "tak", "takken", "type", "typen", "update", "updates", "veld", "velden", "venster", "vensters"}  # drafted from book1_en.py STOP by claude-haiku-5-5 (stop_draft.py), 2026-11-29
NO_CAPITAL = set()
EXTRA = {}
DROP = set()
DERIVED = {}
