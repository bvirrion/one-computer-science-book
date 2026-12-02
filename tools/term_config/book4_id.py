"""Book 4 -- id. Curation only; the rules live in tools/termlink/.

The id pilot edition (2026-11-29). STOP keeps a term linkable in its own chapter and nowhere else; DROP removes it
everywhere. Curated from this edition's link census against the English twin. Regenerate with:
  python3 tools/link_defined_terms.py --book 4 --lang id --unwrap --apply
  python3 tools/link_defined_terms.py --book 4 --lang id --apply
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
STOP = {"Koherensi", "Komposisi", "Pemblokiran", "Resolusi", "adil", "akurasi", "alamat broadcast", "aliran", "aliran-aliran", "ambigu", "anak", "anak-anak", "bahasa", "bahasa-bahasa", "batas", "batas-batas", "bebas", "bingkai", "bingkai-bingkai", "buang", "cache", "cakupan", "capture", "closure", "constraint", "contoh", "contoh-contoh", "dapat diakses", "dekomposisi", "derivasi", "dihasilkan", "enumerasi", "exhaustive", "faktor", "faktor-faktor", "filter", "filter-filter", "fitur", "fitur-fitur", "fork", "fork-fork", "hit", "indeks", "indeks-indeks", "induk", "induk-induk", "irisan", "irisan-irisan", "isolasi", "istilah", "istilah-istilah", "jendela", "jendela-jendela", "kalimat", "kalimat-kalimat", "kata", "kata-kata", "keadilan", "kelas", "kelas-kelas", "kemunculan", "kemunculan-kemunculan", "koherensi", "kolisi", "kompak", "komposisi", "komposisi-komposisi", "konsep", "konsep-konsep", "konsisten", "konsistensi", "kotak", "kotak-kotak", "kumulatif", "label", "label-label", "langsung", "latensi", "linier", "lokal", "malas", "membatalkan", "mengimplikasikan", "minimal", "miss", "model", "model-model", "murni", "nilai", "nilai-nilai", "objek", "objek-objek", "padat", "paling kanan", "paling kiri", "pangkas", "pautan", "pemblokiran", "pemenang", "penangan", "penangan-penangan", "pencocokan", "perbatasan", "perbatasan-perbatasan", "persisten", "persistensi", "pindah", "pola", "pola-pola", "posisi", "posisi-posisi", "potong", "produk", "produk-produk", "referensi", "referensi-referensi", "reguler", "residu", "residu-residu", "resolusi", "sahih", "secara exhaustive", "secara kumulatif", "secara lokal", "secara sepele", "sepele", "sink", "sinyal", "sinyal-sinyal", "strategi", "strategi-strategi", "struktur", "struktur-struktur", "substitusi", "sumber", "sumber daya", "sumber-sumber", "tabrakan", "tabrakan-tabrakan", "tanpa kehilangan", "tautan", "tautan-tautan", "terminal", "terminal-terminal", "throughput", "urutan", "urutan-urutan", "valid", "yatim"}  # drafted from book4_en.py STOP by claude-haiku-5-5 (stop_draft.py), 2026-11-29
NO_CAPITAL = set()
EXTRA = {}
DROP = set()
DERIVED = {}
