"""Book 1 -- zh. Curation only; the rules live in tools/termlink/.

The zh pilot edition (2026-11-29). STOP keeps a term linkable in its own chapter and nowhere else; DROP removes it
everywhere. Curated from this edition's link census against the English twin. Regenerate with:
  python3 tools/link_defined_terms.py --book 1 --lang zh --unwrap --apply
  python3 tools/link_defined_terms.py --book 1 --lang zh --apply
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
# Drafted from book1_en.py by stop_draft.py (2026-12-02), plus Chinese-only two-sense words from the link census.
STOP = {'时钟', '输入', '类别', '复制', '字段', '移动', '分支', '代码块', '类型', '块', '比较', '保存', '区块', '条目', '输出', '浏览器', '窗口', '公式', '键', '词条', '更新', '类', '长度', '记录', '内核', '网页', '域', '实参', '核心'}  # + two-sense words from the per-target link census (2026-12-02)
NO_CAPITAL = set()
EXTRA = {}
DROP = set()
DERIVED = {}
