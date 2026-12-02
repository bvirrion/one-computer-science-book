"""Book 2 -- zh. Curation only; the rules live in tools/termlink/.

The zh pilot edition (2026-11-29). STOP keeps a term linkable in its own chapter and nowhere else; DROP removes it
everywhere. Curated from this edition's link census against the English twin. Regenerate with:
  python3 tools/link_defined_terms.py --book 2 --lang zh --unwrap --apply
  python3 tools/link_defined_terms.py --book 2 --lang zh --apply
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
# Drafted from book2_en.py by stop_draft.py (2026-12-02), plus Chinese-only two-sense words from the link census.
STOP = {'子树', '断言', '证书', '实例', '编译器', '投影', '元数据', '稳定的', '关系', '平衡的', '深度', '元组', '进程', '字符', '归并', '库', '直径', '类', '顶点', '结点', '父结点', '中心', '形式', '分组', '对齐', '出栈', '前驱结点', '入栈', '译码器', '环', '符号', '模拟器', '集合', '路径', '总线', '溢出', '连接', '队列', '代价', '事件', '递归', '测试用例', '变体', '片段', '规约', '最坏情况', '别名', '终止', '单元', '摘要', '解包', '行', '描述符', '编码', '最好情况', '特征', '查询', '子问题', '管道', '异常', '指数', '稳定地', '半径', '子结点', '接口', '退化的', '属性', '冗余', '前缀', '大小', '用户', '规范的', '协议', '目标', '选项', '长度', '模式', '压缩', '连通的', '出现', '距离', '盐值', '层', '参数', '常量', '时间片', '模块', '头部', '标签', '跳转', '转移', '度', '响应', 'shell', '请求', '标志', '域', '收敛', '后继结点', '邻居', '聚合', '会话', '根', '方法', '路由', '选择', '超时', '方案', '树', '栈', '帧', '正确的', '命令', '缩放', '边', '组', '移位', '循环', '状态', '单元格'}
NO_CAPITAL = set()
EXTRA = {}
DROP = set()
DERIVED = {}
