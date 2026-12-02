"""Book 2 -- nl. Curation only; the rules live in tools/termlink/.

The nl pilot edition (2026-11-29). STOP keeps a term linkable in its own chapter and nowhere else; DROP removes it
everywhere. Curated from this edition's link census against the English twin. Regenerate with:
  python3 tools/link_defined_terms.py --book 2 --lang nl --unwrap --apply
  python3 tools/link_defined_terms.py --book 2 --lang nl --apply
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
STOP = {"Bibliotheek", "Bibliotheken", "Compressie", "Compressies", "Groepering", "Groeperingen", "Laag", "Lagen", "Lengte", "Lengtes", "Recursie", "Recursies", "Schaling", "Schalingen", "Uitpakken", "afstand", "afstanden", "aggregaat", "aggregaten", "alias", "aliassen", "anomalie", "anomalieën", "antwoord", "antwoorden", "assertie", "asserties", "attributen", "attribuut", "beste geval", "beste gevallen", "bibliotheek", "bibliotheken", "bogen", "bomen", "boog", "boom", "buren", "bus", "bussen", "buur", "canoniek", "canonieke", "cel", "cellen", "centra", "centrum", "certificaat", "certificaten", "codering", "coderingen", "commando", "commando's", "compiler", "compilers", "compressie", "compressies", "constant", "constante", "constanten", "convergentie", "convergenties", "correct", "correcte", "cycli", "cyclus", "decoder", "decoders", "deelbomen", "deelboom", "deelprobleem", "deelproblemen", "descriptor", "descriptoren", "diameter", "diameters", "diepte", "dieptes", "digest", "digests", "doelfunctie", "doelfuncties", "domein", "domeinen", "evenement", "evenementen", "exponent", "exponenten", "fragment", "fragmenten", "frame", "frames", "gebalanceerd", "gebalanceerde", "gebruiker", "gebruikers", "geconvergeerd", "gedegenereerd", "gedegenereerde", "graad", "graden", "groep", "groepen", "groepering", "groeperingen", "grootte", "groottes", "instantie", "instanties", "interface", "interfaces", "join", "joins", "karakter", "karakters", "kenmerk", "kenmerken", "kind", "kinderen", "klasse", "klassen", "knoop", "knopen", "kop", "koppen", "kost", "kosten", "laag", "label", "labels", "lagen", "lengte", "lengtes", "metadata", "methode", "methoden", "module", "modules", "optie", "opties", "opvolger", "opvolgers", "ouder", "ouders", "overloop", "overlopen", "pad", "paden", "parameter", "parameters", "patronen", "patroon", "pijp", "pijpen", "pop", "pops", "prefix", "prefixen", "proces", "processen", "projectie", "projecties", "protocol", "protocollen", "push", "pushes", "quanta", "quantum", "query", "query's", "recursie", "recursies", "redundantie", "redundanties", "relatie", "relaties", "rij", "rijen", "route", "routes", "salt", "salts", "samenhangend", "samenhangende", "samenvoegen", "samenvoeging", "samenvoegingen", "schaling", "schalingen", "schema", "schema's", "selectie", "selecties", "sessie", "sessies", "shell", "shells", "simulator", "simulators", "slechtste geval", "slechtste gevallen", "specificatie", "specificaties", "sprong", "sprongen", "stabiel", "stabiele", "stack", "stapel", "stapels", "straal", "stralen", "teken", "tekens", "terminatie", "terminaties", "testgeval", "testgevallen", "timeout", "timeouts", "toestand", "toestanden", "transitie", "transities", "tupel", "tupels", "uitlijning", "uitlijningen", "uitpakken", "variant", "varianten", "verschuiving", "verschuivingen", "verzameling", "verzamelingen", "verzoek", "verzoeken", "vlag", "vlaggen", "voorganger", "voorgangers", "voorkomen", "voorkomens", "vorm", "vormen", "wachtrij", "wachtrijen", "wortel", "wortels"}  # drafted from book2_en.py STOP by claude-haiku-5-5 (stop_draft.py), 2026-11-29
NO_CAPITAL = set()
EXTRA = {}
DROP = set()
DERIVED = {}
