"""Book 3 -- id. Curation only; the rules live in tools/termlink/.

The id pilot edition (2026-11-29). STOP keeps a term linkable in its own chapter and nowhere else; DROP removes it
everywhere. Curated from this edition's link census against the English twin. Regenerate with:
  python3 tools/link_defined_terms.py --book 3 --lang id --unwrap --apply
  python3 tools/link_defined_terms.py --book 3 --lang id --apply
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
STOP = {"Padding", "Pivot", "address", "akar", "akar-akar", "alamat", "alamat-alamat", "anak", "anak-anak", "ancestor", "antarmuka", "antarmuka-antarmuka", "antrean", "antrean-antrean", "atribut", "atribut-atribut", "attributes", "berhenti", "bidang", "bidang-bidang", "bisection", "bisection-bisection", "branch", "cabang", "cabang-cabang", "capacity", "cells", "centre", "children", "clause", "complete", "connected", "constraints", "counter", "crosses", "cut", "cycle", "degree", "depth", "derajat", "diameter", "diameter-diameter", "distance", "division", "domain", "domain-domain", "edges", "entitas", "entitas-entitas", "entity", "enumerasi", "enumeration", "esensial", "essential", "feasibility", "feasible", "fields", "filter", "filter-filter", "full", "gabungan", "heap", "heap-heap", "implementasi", "implementation", "indeks", "indeks-indeks", "index", "interface", "inversi", "inversion", "jarak", "kapasitas", "kardinalitas", "keadaan", "keadaan-keadaan", "kedalaman", "kelayakan", "kendala", "kendala-kendala", "keys", "klausa", "klausa-klausa", "kunci", "kunci-kunci", "layak", "lebar", "leluhur", "leluhur-leluhur", "lengkap", "lintasan", "lintasan-lintasan", "literal", "literal-literal", "literally", "loop", "loop-loop", "memotong", "menutupi", "minimal", "minimal-minimal", "model", "model-model", "monoton", "monotone", "multiplicity", "padding", "path", "pembagian", "penamaan ulang", "penghitung", "penghitung-penghitung", "penuh", "pipeline", "pipeline-pipeline", "pivot", "pivot-pivot", "pivots", "potongan", "potongan-potongan", "prasyarat", "prasyarat-prasyarat", "prerequisite", "prerequisites", "prima", "prima-prima", "prime", "projection", "proyeksi", "pusat", "queue", "rank", "rank-rank", "recipe", "register", "register-register", "relaksasi", "relasi", "relasi-relasi", "relation", "relationship", "relax", "renaming", "representatif", "representative", "resep", "root", "scope", "scope-scope", "secara harfiah", "secara stabil", "sederhana", "sel", "sel-sel", "selection", "seleksi", "shadows", "siklus", "siklus-siklus", "simbol", "simbol-simbol", "simple", "sisi", "sisi-sisi", "specification", "spesifikasi", "stabil", "stabilitas", "stability", "stable", "stably", "stack", "states", "stream", "stream-stream", "streams", "structure", "struktur", "struktur-struktur", "successor", "successor-successor", "symbol", "tampilan", "tampilan-tampilan", "target", "target-target", "terhubung", "terminasi", "terminates", "termination", "transisi", "transisi-transisi", "transition", "tumpukan", "tumpukan-tumpukan", "tupel", "tupel-tupel", "tuple", "union", "varian", "varian-varian", "variant", "view", "width"}  # drafted from book3_en.py STOP by claude-haiku-5-5 (stop_draft.py), 2026-11-29
NO_CAPITAL = set()
EXTRA = {}
DROP = set()
DERIVED = {}
