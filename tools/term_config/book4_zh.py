"""Book 4 -- zh. Curation only; the rules live in tools/termlink/.

The zh pilot edition (2026-11-29). STOP keeps a term linkable in its own chapter and nowhere else; DROP removes it
everywhere. Curated from this edition's link census against the English twin. Regenerate with:
  python3 tools/link_defined_terms.py --book 4 --lang zh --unwrap --apply
  python3 tools/link_defined_terms.py --book 4 --lang zh --apply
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
STOP = {'约束', '结构', '盒', '组合', '位置', '使失效', '公平', '值', '子', '分解', '作用域', '持久性', '立即数', '语言', '模型', '边界', '吞吐率', '紧凑的', '冲突', '持久的', '资源', '引用', '正则的', '归结', '界', '有效的', '未命中', '隔离性', '孤儿进程', '切片', '积', '自由的', '准确率', '局部的', '枚举', '延迟', '线性的', '类', '窗口', '阻塞', '概念', '终结符', '捕获', '项', '有歧义的', '序列', 'fork', '修剪', '获胜的', '残差', '丢弃', '连接准则', '割', '无损的', '标签', '特征', '极小的', '模式', '生成的', '收缩', '广播地址', '可访问的', '最右的', '惰性', '局部地', '推导', '词', '因子', '最左的', '匹配', '出现', '过滤器', '代入', '处理程序', '闭包', '高速缓存', '公平性', '信号', '链接', '穷尽地', '父', '释放', '流', '句子', '一致性', '纯', '策略', '帧', '平凡地', '汇', '源', '满足', '索引', '蕴含', '累积的', '区域', '一致的', '例子', '穷尽的', '对象', '平凡的', '移动', '命中', '可靠的', '累积地'}  # + two-sense words from the per-target link census (2026-12-02)
NO_CAPITAL = set()
EXTRA = {}
DROP = set()
DERIVED = {}
