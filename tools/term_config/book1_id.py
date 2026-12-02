"""Book 1 -- id. Curation only; the rules live in tools/termlink/.

The id pilot edition (2026-11-29). STOP keeps a term linkable in its own chapter and nowhere else; DROP removes it
everywhere. Curated from this edition's link census against the English twin. Regenerate with:
  python3 tools/link_defined_terms.py --book 1 --lang id --unwrap --apply
  python3 tools/link_defined_terms.py --book 1 --lang id --apply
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
STOP = {"argumen", "argumen-argumen", "bidang", "bidang-bidang", "blok", "blok-blok", "cabang", "cabang-cabang", "entri", "entri-entri", "inti", "inti-inti", "jam", "jam-jam", "jendela", "jendela-jendela", "kelas", "kelas-kelas", "kunci", "kunci-kunci", "medan", "medan-medan", "panjang", "panjang-panjang", "pembaruan", "pembaruan-pembaruan", "rekaman", "rekaman-rekaman", "rumus", "rumus-rumus", "tipe", "tipe-tipe"}  # drafted from book1_en.py STOP by claude-haiku-5-5 (stop_draft.py), 2026-11-29
NO_CAPITAL = set()
EXTRA = {}
DROP = set()
DERIVED = {}
