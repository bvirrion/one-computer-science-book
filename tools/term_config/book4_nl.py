"""Book 4 -- nl. Curation only; the rules live in tools/termlink/.

The nl pilot edition (2026-11-29). STOP keeps a term linkable in its own chapter and nowhere else; DROP removes it
everywhere. Curated from this edition's link census against the English twin. Regenerate with:
  python3 tools/link_defined_terms.py --book 4 --lang nl --unwrap --apply
  python3 tools/link_defined_terms.py --book 4 --lang nl --apply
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
STOP = {"Blokkering", "Blokkeringen", "Coherentie", "Coherenties", "Compositie", "Composities", "Resolutie", "Resoluties", "afleiding", "afleidingen", "afsluiting", "afsluitingen", "ambigu", "begrenzing", "begrenzingen", "blokkering", "blokkeringen", "botsing", "botsingen", "broadcast address", "broadcast addressen", "bron", "bronnen", "cache", "caches", "captures", "coherentie", "coherenties", "compact", "compositie", "composities", "concept", "concepten", "consistent", "consistentie", "consistenties", "constraint", "constraints", "correct", "cumulatief", "daling", "dalingen", "decompositie", "decomposities", "doorvoer", "doos", "dozen", "enumeratie", "enumeraties", "exhaustief", "factor", "factoren", "fair", "fairness", "filter", "filters", "fork", "forks", "frame", "frames", "gegenereerd", "geldig", "grens", "grenzen", "handler", "handlers", "impliceert", "index", "indexen", "isolatie", "isolaties", "kenmerk", "kenmerken", "kind", "kinderen", "klasse", "klassen", "koppeling", "koppelingen", "label", "labels", "latentie", "latenties", "lineair", "link", "linkage", "linkages", "links", "lokaal", "lui", "maakt ongeldig", "meest linkse", "meest rechtse", "minimaal", "misser", "missers", "nauwkeurigheden", "nauwkeurigheid", "object", "objecten", "onmiddellijk", "ouder", "ouders", "patronen", "patroon", "persistent", "persistentie", "persistenties", "positie", "posities", "product", "producten", "puur", "reeks", "reeksen", "referentie", "referenties", "regulier", "residu", "residuen", "resolutie", "resoluties", "resource", "resources", "scope", "scopes", "signaal", "signalen", "sink", "sinks", "slice", "slices", "snede", "sneden", "strategie", "strategieën", "stream", "streams", "stromen", "stroom", "structuren", "structuur", "substitutie", "substituties", "taal", "talen", "term", "termen", "terminal", "terminalen", "toegankelijk", "treffer", "treffers", "trim", "triviaal", "venster", "vensters", "verliesvrij", "voorbeeld", "voorbeelden", "voorkomen", "voorkomens", "vrij", "waarde", "waarden", "wees", "wezen", "winnend", "woord", "woorden", "zet", "zetten", "zin", "zinnen"}  # drafted from book4_en.py STOP by claude-haiku-5-5 (stop_draft.py), 2026-11-29
NO_CAPITAL = set()
EXTRA = {}
DROP = set()
DERIVED = {}
