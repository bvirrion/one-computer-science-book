"""Book 2 -- id. Curation only; the rules live in tools/termlink/.

The id pilot edition (2026-11-29). STOP keeps a term linkable in its own chapter and nowhere else; DROP removes it
everywhere. Curated from this edition's link census against the English twin. Regenerate with:
  python3 tools/link_defined_terms.py --book 2 --lang id --unwrap --apply
  python3 tools/link_defined_terms.py --book 2 --lang id --apply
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
STOP = {"Kompresi", "Lapisan", "Panjang", "Panjang-panjang", "Pengelompokan", "Penskalaan", "Pustaka", "Rekursi", "Unpacking", "agregat", "akar", "alias", "anak", "anak-anak", "anomali", "antarmuka", "antrean", "assertion", "atribut", "baris", "benar", "bentuk", "biaya", "bingkai", "bus", "dekoder", "derajat", "deskriptor", "diameter", "domain", "eksponen", "encoding", "fitur", "flag", "fragmen", "geser", "grup", "header", "himpunan", "induk", "instans", "jalur", "jarak", "jari-jari", "join", "kanonik", "karakter", "kasus terbaik", "kasus terburuk", "kasus uji", "keadaan", "kedalaman", "kelas", "kemunculan", "kompilator", "kompresi", "konstanta", "konvergen", "konvergensi", "kuantum", "kueri", "label", "lapisan", "lapisan-lapisan", "lompat", "merosot", "metadata", "metode", "modul", "objektif", "opsi", "overflow", "panjang", "parameter", "pendahulu", "penerus", "pengelompokan", "penggabungan", "pengguna", "penjajaran", "penskalaan", "perintah", "peristiwa", "permintaan", "pipa", "pohon", "pola", "pop", "prefiks", "proses", "protokol", "proyeksi", "pusat", "push", "pustaka", "pustaka-pustaka", "redundansi", "rekursi", "relasi", "respons", "ringkasan", "rute", "salt", "secara stabil", "seimbang", "sel", "seleksi", "sertifikat", "sesi", "shell", "siklus", "simpul", "simulator", "sisi", "skema", "spesifikasi", "stabil", "submasalah", "subpohon", "tanda", "terhubung", "terminasi", "tetangga", "tetangga-tetangga", "timeout", "transisi", "tumpukan", "tuple", "ukuran", "unpacking", "varian"}  # drafted from book2_en.py STOP by claude-haiku-5-5 (stop_draft.py), 2026-11-29
NO_CAPITAL = set()
EXTRA = {}
DROP = set()
DERIVED = {}
