"""Book 3 -- nl. Curation only; the rules live in tools/termlink/.

The nl pilot edition (2026-11-29). STOP keeps a term linkable in its own chapter and nowhere else; DROP removes it
everywhere. Curated from this edition's link census against the English twin. Regenerate with:
  python3 tools/link_defined_terms.py --book 3 --lang nl --unwrap --apply
  python3 tools/link_defined_terms.py --book 3 --lang nl --apply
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
STOP = {"Opvulling", "Spilelement", "adres", "adressen", "afstand", "afstanden", "attributen", "attribuut", "beperking", "beperkingen", "bereik", "bereiken", "beëindiging", "bisectie", "bisecties", "bogen", "boog", "breedte", "breedtes", "capaciteit", "capaciteiten", "cel", "cellen", "centra", "centrum", "clausule", "clausules", "cycli", "cyclus", "deling", "delingen", "diameter", "diameters", "diepte", "dieptes", "doel", "doelen", "domein", "domeinen", "eenvoudig", "eindigt", "entiteit", "entiteiten", "enumeratie", "enumeraties", "essentieel", "filter", "filters", "graad", "graden", "haalbaar", "haalbaarheid", "heap", "heaps", "hernoemen", "implementatie", "implementaties", "index", "indexen", "interface", "interfaces", "inversie", "inversies", "kind", "kinderen", "kruisingen", "kruist", "letterlijk", "literal", "literals", "lus", "lussen", "minimaal", "model", "modellen", "monotoon", "multipliciteit", "multipliciteiten", "opvolger", "opvolgers", "opvulling", "opvullingen", "overgang", "overgangen", "pad", "paden", "pijplijn", "pijplijnen", "priem", "priemen", "projectie", "projecties", "rang", "rangen", "recept", "recepten", "register", "registers", "relatie", "relaties", "relaxeren", "representant", "representanten", "selectie", "selecties", "sleutel", "sleutels", "snede", "sneden", "specificatie", "specificaties", "spilelement", "spilelementen", "stabiel", "stabiliteit", "stapel", "stapels", "stromen", "stroom", "structuren", "structuur", "symbolen", "symbool", "tak", "takken", "teller", "tellers", "toestand", "toestanden", "tupel", "tupels", "unie", "uniën", "variant", "varianten", "veld", "velden", "verbergt", "verbonden", "vereiste", "vereisten", "vol", "volledig", "voorouder", "voorouders", "wachtrij", "wachtrijen", "weergave", "weergaven", "wortel", "wortels"}  # drafted from book3_en.py STOP by claude-haiku-5-5 (stop_draft.py), 2026-11-29
NO_CAPITAL = set()
EXTRA = {}
DROP = set()
DERIVED = {}
