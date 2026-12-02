"""Book 5 -- zh. Curation only; the rules live in tools/termlink/.

The zh pilot edition (2026-11-29). STOP keeps a term linkable in its own chapter and nowhere else; DROP removes it
everywhere. Curated from this edition's link census against the English twin. Regenerate with:
  python3 tools/link_defined_terms.py --book 5 --lang zh --unwrap --apply
  python3 tools/link_defined_terms.py --book 5 --lang zh --apply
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
STOP = {'遮蔽', '页面', '触发器', '需求', '垃圾', '领导者', '陷阱', '容器', '线性的', '瓦片', '复制', '词法单元', '聚集的', '句柄', '语义的', '串行的', '割', '支配', '效率', '客户机', '块', '验证器', '定义', '顺序', '页', '活跃性', '宿主机', '能力', '溢出', '帧', '活跃的', '资产', '四元式', '正确的', '管程', '应用', '临时变量', '串行地', '工作', '覆盖', '缩减', '安全的', '填充', '非平凡的', '可达性', '可达的', '保持性', '编码', '检查点', '并行度', '抽象', '截止时间', '应用程序', '仿射', '内核', '配置', '进展性', '桩'}  # + two-sense words from the per-target link census (2026-12-02)
NO_CAPITAL = set()
EXTRA = {}
DROP = set()
DERIVED = {}
