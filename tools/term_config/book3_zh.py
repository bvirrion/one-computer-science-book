"""Book 3 -- zh. Curation only; the rules live in tools/termlink/.

The zh pilot edition (2026-11-29). STOP keeps a term linkable in its own chapter and nowhere else; DROP removes it
everywhere. Curated from this edition's link census against the English twin. Regenerate with:
  python3 tools/link_defined_terms.py --book 3 --lang zh --unwrap --apply
  python3 tools/link_defined_terms.py --book 3 --lang zh --apply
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
# Generic or two-sense Chinese words, linked only in their own chapter (link census 2026-12-02: zh 5,592 links against
# en 4,077): 无符号 (unsigned); 合并 also merges sorted lists and heaps; 索引 also array and database indexes; 分支 also
# if-branches; 状态, 实现, 终止, 规模, 深度 (深度优先搜索), 转移 are everyday words.
# Drafted from book3_en.py by stop_draft.py (2026-12-02), plus Chinese-only two-sense words from the link census.
STOP = {'单元格', '投影', '关键字', '结构体', '稳定的', '分支', '关系', '深度', '元组', '子节点', '直径', '中心', '满的', '完备的', '定义域', '划分', '实体', '地址', '环', '符号', '寄存器', '路径', '队列', '素数', '相交', '并集', '变体', '过滤', '祖先', '终止', '割', '枚举', '并', '质数', '松弛', '本质的', '宽度', '单调', '字面地', '交叉', '配方', '稳定地', '字段', '模型', '合并', '接口', '代表元', '过滤器', '属性', '目标', '连通的', '基数', '填充', '距离', '单调的', '极小的', '转移', '度', '视图', '流', '可行的', '域', '除法', '实现', '子句', '根', '联系', '流水线', '遮蔽', '文字', '计数器', '容量', '逆序对', '可行性', '秩', '选择', '作用域', '二分法', '栈', '规范', '稳定性', '约束', '索引', '重命名', '后继', '堆', '边', '简单的', '规模', '基准元素', '完全的', '下标', '循环', '状态', '键', '依赖项'}
NO_CAPITAL = set()
EXTRA = {}
DROP = set()
DERIVED = {}
