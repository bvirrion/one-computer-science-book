"""Book 1 -- es. Curation only; the rules live in tools/termlink/.

The es pilot edition (2026-11-29). STOP keeps a term linkable in its own chapter and nowhere else; DROP removes it
everywhere. Curated from this edition's link census against the English twin. Regenerate with:
  python3 tools/link_defined_terms.py --book 1 --lang es --unwrap --apply
  python3 tools/link_defined_terms.py --book 1 --lang es --apply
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
STOP = {"actualizaciones", "actualización", "argumento", "argumentos", "bloque", "bloques", "campo", "campos", "clase", "clases", "clave", "claves", "entrada", "entradas", "fórmula", "fórmulas", "longitud", "longitudes", "núcleo", "núcleos", "rama", "ramas", "registro", "registros", "reloj", "relojes", "tipo", "tipos", "ventana", "ventanas"}  # drafted from book1_en.py STOP by claude-haiku-5-5 (stop_draft.py), 2026-11-29
NO_CAPITAL = set()
EXTRA = {}
DROP = set()
DERIVED = {}
