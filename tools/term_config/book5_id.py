"""Book 5 -- id. Curation only; the rules live in tools/termlink/.

The id pilot edition (2026-11-29). STOP keeps a term linkable in its own chapter and nowhere else; DROP removes it
everywhere. Curated from this edition's link census against the English twin. Regenerate with:
  python3 tools/link_defined_terms.py --book 5 --lang id --unwrap --apply
  python3 tools/link_defined_terms.py --book 5 --lang id --apply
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
STOP = {"Keaktifan", "Padding", "Preservasi", "Progres", "Reduksi", "abstraksi", "abstraksi-abstraksi", "afin", "afin-afin", "aktif", "aman", "aplikasi", "aplikasi-aplikasi", "aset", "aset-aset", "bayangan", "benar", "bingkai", "bingkai-bingkai", "checkpoint", "checkpoint-checkpoint", "dapat dijangkau", "definisi", "definisi-definisi", "efisiensi", "efisiensi-efisiensi", "enkoding", "guest", "guest-guest", "halaman", "halaman-halaman", "handel", "host", "host-host", "inang", "kapabilitas", "kapabilitas-kapabilitas", "keaktifan", "kebutuhan", "kebutuhan-kebutuhan", "kerja", "kernel", "kernel-kernel", "keterjangkauan", "keterjangkauan-keterjangkauan", "konfigurasi", "konfigurasi-konfigurasi", "kontainer", "kontainer-kontainer", "kuadrupel", "langsung", "linear", "meliputi", "membayangi", "mendominasi", "monitor", "monitor-monitor", "non-trivial", "padding", "paralelisme", "pekerjaan", "pemimpin", "pemimpin-pemimpin", "pemotongan", "pengodean", "penutup", "penutup-penutup", "potong", "preservasi", "progres", "reduksi", "sampah", "secara serial", "semantik", "sementara", "serial", "stub", "stub-stub", "temporer", "tenggat waktu", "tenggat-tenggat waktu", "tepat", "terkluster", "tidak trivial", "token", "trap", "trap-trap", "trigger", "trigger-trigger", "ubin", "ubin-ubin", "urutan", "urutan-urutan", "verifier", "verifier-verifier"}  # drafted from book5_en.py STOP by claude-haiku-5-5 (stop_draft.py), 2026-11-29
NO_CAPITAL = set()
EXTRA = {}
DROP = set()
DERIVED = {}
