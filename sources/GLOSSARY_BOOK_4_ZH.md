# Glossary — one-computer-science-book Book 4 in zh

Drafted by `claude-haiku-5-5` (Haiku 5.5, effort medium) from the French glossary on 2026-11-29, one call per 120
lines, then reviewed by the coordinator (`claude-opus-5-5`) for the ambiguous lines. Every line is `00`; later books
inherit these lines. A note in brackets gives the sense; never print the note.

00 | namespace | 命名空间
00 | data members | 数据成员
00 | member functions | 成员函数
00 | access specifiers | 访问说明符
00 | destructor | 析构函数
00 | const member function | const 成员函数
00 | const-correct | const 正确的
00 | resource | 资源
00 | resource acquisition is initialisation | 资源获取即初始化
00 | exception | 异常
00 | throw expression | throw 表达式
00 | handlers | 处理程序
00 | stack unwinding | 栈展开
00 | basic guarantee | 基本保证
00 | const reference | const 引用
00 | member initialiser list | 成员初始化列表
00 | strong guarantee | 强保证
00 | no-throw guarantee | 不抛异常保证
00 | copy constructor | 拷贝构造函数
00 | copy assignment operator | 拷贝赋值运算符
00 | value semantics | 值语义
00 | reference semantics | 引用语义
00 | value category | 值类别
00 | lvalue | 左值
00 | rvalues | 右值
00 | rvalue reference | 右值引用
00 | move constructor | 移动构造函数
00 | move assignment operator | 移动赋值运算符
00 | moved-from object | 已被移动的对象
00 | copy elision | 复制省略
00 | rule of zero | 零规则
00 | rule of five | 五法则
00 | smart pointer | 智能指针
00 | unique pointer | 唯一指针
00 | unique ownership | 唯一所有权
00 | shared pointer | 共享指针
00 | shared ownership | 共享所有权
00 | weak pointer | 弱指针
00 | prvalue | 纯右值
00 | xvalue | 将亡值
00 | named return value optimisation | 具名返回值优化
00 | sole [owner] | 唯一
00 | control block | 控制块
00 | derived class | 派生类
00 | base class | 基类
00 | object slicing | 对象切片
00 | virtual function | 虚函数
00 | dynamic dispatch | 动态分派
00 | subtype polymorphism | 子类型多态
00 | dispatch table | 分派表
00 | vtable | 虚函数表
00 | table pointer | 虚表指针
00 | pure virtual function | 纯虚函数
00 | abstract class | 抽象类
00 | composition | 组合
00 | substitution principle | 替换原则
00 | base part | 基类部分
00 | hidden [member] | 被隐藏的
00 | template | 模板
00 | template parameters | 模板参数
00 | function template | 函数模板
00 | class template | 类模板
00 | template argument deduction | 模板实参推导
00 | generic programming | 泛型编程
00 | template instantiation | 模板实例化
00 | full specialisation | 全特化
00 | concept [C++] | 概念
00 | constraint | 约束
00 | static polymorphism | 静态多态
00 | overloaded | 重载的
00 | container | 容器
00 | sequence container | 序列容器
00 | associative container | 关联容器
00 | unordered container | 无序容器
00 | iterator range | 迭代器区间
00 | iterator categories | 迭代器类别
00 | invalidates | 使失效
00 | generic algorithm | 泛型算法
00 | lambda expression | lambda 表达式
00 | captures | 捕获
00 | complexity guarantee | 复杂度保证
00 | forward [iterator] | 前向
00 | bidirectional | 双向
00 | random-access | 随机访问
00 | contiguous | 连续
00 | logarithmic | 对数
00 | amortised | 摊还
00 | on average | 平均
00 | owner | 所有者
00 | ownership | 所有权
00 | drop [Rust] | 释放
00 | copy type | 可复制类型
00 | borrow | 借用
00 | borrow checker | 借用检查器
00 | dangling reference | 悬垂引用
00 | lifetime of a reference | 引用的生命周期
00 | moved from | 被移动
00 | shared borrow | 共享借用
00 | exclusive [borrow] | 独占
00 | borrowing rule | 借用规则
00 | string slice | 字符串切片
00 | product type | 积类型
00 | sum type | 和类型
00 | algebraic data types | 代数数据类型
00 | enum variants | 枚举变体
00 | pattern matching | 模式匹配
00 | exhaustive | 穷尽的
00 | option type | 选项类型
00 | result type | 结果类型
00 | error propagation | 错误传播
00 | panic | 恐慌
00 | recursive type | 递归类型
00 | box [Rust Box] | 装箱
00 | guard [of a match arm] | 守卫
00 | no value | 无值
00 | trait | 特征
00 | trait implementation | 特征实现
00 | default method | 默认方法
00 | coherence | 一致性
00 | generic function | 泛型函数
00 | trait bound | 类型约束
00 | monomorphisation | 单态化
00 | trait object | 特征对象
00 | fat pointer | 胖指针
00 | object safe | 对象安全
00 | associated type | 关联类型
00 | newtype | newtype
00 | zero-cost | 零成本
00 | orphan rule | 孤儿规则
00 | dyn compatible | dyn 兼容
00 | first-class | 一等
00 | higher-order function | 高阶函数
00 | closure | 闭包
00 | captured environment | 捕获环境
00 | map operation | map 操作
00 | fold | 折叠
00 | lazy | 惰性
00 | iterator adaptor | 迭代器适配器
00 | persistent [data structure] | 持久
00 | structural sharing | 结构共享
00 | path copying | 路径复制
00 | tail call | 尾调用
00 | tail-recursive | 尾递归
00 | pure | 纯
00 | referentially transparent | 引用透明
00 | equational reasoning | 等式推理
00 | tail-call elimination | 尾调用消除
00 | instruction set architecture | 指令集体系结构
00 | general-purpose register | 通用寄存器
00 | register file | 寄存器堆
00 | immediate | 立即数
00 | assembler directive | 汇编指示符
00 | pseudo-instruction | 伪指令
00 | load--store architecture | 加载-存储体系结构
00 | base plus offset | 基址加偏移
00 | jump table | 跳转表
00 | opcode | 操作码
00 | instruction format | 指令格式
00 | calling convention | 调用约定
00 | argument registers | 参数寄存器
00 | return-value registers | 返回值寄存器
00 | caller-saved register | 调用者保存寄存器
00 | callee-saved register | 被调用者保存寄存器
00 | leaf function | 叶函数
00 | prologue | 序言
00 | epilogue | 尾声
00 | single-cycle processor | 单周期处理器
00 | control signal | 控制信号
00 | instruction pipeline | 指令流水线
00 | pipeline stages | 流水级
00 | pipeline register | 流水线寄存器
00 | throughput | 吞吐率
00 | hazard | 冒险
00 | stall | 停顿
00 | bubble | 气泡
00 | load-use hazard | 加载-使用冒险
00 | forwarding | 前递
00 | bypassing | 旁路
00 | branch prediction | 分支预测
00 | branch predictor | 分支预测器
00 | misprediction penalty | 预测错误惩罚
00 | saturating counter | 饱和计数器
00 | cycles per instruction | 每条指令周期数
00 | performance equation | 性能方程
00 | structural [hazard] | 结构
00 | data hazard | 数据冒险
00 | control hazard | 控制冒险
00 | flushed | 被清空
00 | temporal locality | 时间局部性
00 | spatial locality | 空间局部性
00 | memory hierarchy | 存储层次结构
00 | cache | 高速缓存
00 | cache line | 缓存行
00 | hit [cache] | 命中
00 | miss [cache] | 缺失
00 | hit rate | 命中率
00 | offset field | 偏移字段
00 | index field | 索引字段
00 | tag field | 标记字段
00 | direct-mapped | 直接映射
00 | $a$-way set-associative | $a$路组相联
00 | fully associative | 全相联
00 | replacement policy | 替换策略
00 | least recently used | 最近最少使用
00 | write-through | 写直达
00 | write-back | 写回
00 | write-allocate | 写分配
00 | compulsory [miss] | 强制
00 | capacity miss | 容量缺失
00 | conflict miss | 冲突缺失
00 | loop interchange | 循环交换
00 | blocking [loops] | 循环分块
00 | tiling | 平铺
00 | hit time | 命中时间
00 | miss penalty | 缺失惩罚
00 | average memory access time | 平均内存访问时间
00 | miss ratio | 缺失率
00 | dirty [cache line] | 脏
00 | user mode | 用户模式
00 | kernel mode | 内核模式
00 | process tree | 进程树
00 | fork | fork
00 | exec | exec
00 | argument vector | 参数向量
00 | waits for a child | 等待子进程
00 | zombie | 僵尸进程
00 | orphan | 孤儿进程
00 | built-in command | 内建命令
00 | file descriptor | 文件描述符
00 | descriptor table | 描述符表
00 | open file description | 打开文件描述
00 | file offset | 文件偏移量
00 | buffered input and output | 缓冲输入输出
00 | flush | 刷新
00 | inode | inode
00 | link count | 链接计数
00 | directory entries | 目录项
00 | duplicating a descriptor | 描述符复制
00 | signal [Unix] | 信号
00 | disposition [of a signal] | 处置
00 | signal handler | 信号处理函数
00 | async-signal-safe | 异步信号安全
00 | fully buffered | 全缓冲
00 | line buffered | 行缓冲
00 | thread | 线程
00 | interleaving | 交错执行
00 | data race | 数据竞争
00 | atomic | 原子操作
00 | condition variable | 条件变量
00 | bounded buffer | 有界缓冲区
00 | semaphore | 信号量
00 | barrier | 屏障
00 | readers--writers lock | 读者-写者锁
00 | starves | 饥饿
00 | schedule [an interleaving] | 调度（一个交错执行）
00 | producer | 生产者
00 | consumer | 消费者
00 | wait [on a condition] | 等待（某个条件）
00 | socket | 套接字
00 | socket address | 套接字地址
00 | stream socket | 流式套接字
00 | datagram socket | 数据报套接字
00 | loopback address | 回环地址
00 | listening socket | 监听套接字
00 | connected socket | 已连接套接字
00 | network byte order | 网络字节序
00 | length-prefixed framing | 长度前缀帧定界
00 | blocking call | 阻塞调用
00 | non-blocking | 非阻塞
00 | event loop | 事件循环
00 | link layer | 链路层
00 | error-detecting code | 检错码
00 | checksum | 校验和
00 | even parity bit | 偶校验位
00 | internet checksum | 因特网校验和
00 | cyclic redundancy code | 循环冗余校验码
00 | burst [of errors] | 突发（错误）
00 | multiple access protocol | 多路访问协议
00 | aloha | ALOHA
00 | csma/cd | CSMA/CD
00 | binary exponential backoff | 二进制指数退避
00 | hidden terminal | 隐藏终端
00 | mac address | MAC地址
00 | broadcast address | 广播地址
00 | address resolution | 地址解析
00 | one's complement sum | 反码和
00 | generator [polynomial] | 生成多项式
00 | check bits | 校验位
00 | slotted aloha | 时隙ALOHA
00 | group [address] | 组地址
00 | locally administered | 本地管理
00 | switch table | 交换表
00 | address resolution protocol | 地址解析协议
00 | routing | 路由选择
00 | forwarding table | 转发表
00 | longest-prefix match | 最长前缀匹配
00 | time to live | 生存时间
00 | nat | NAT
00 | maximum transmission unit | 最大传输单元
00 | fragmentation | 分片
00 | ipv6 address | IPv6地址
00 | autonomous system | 自治系统
00 | path-vector routing | 路径向量路由选择
00 | network address | 网络地址
00 | count to infinity | 无穷计数
00 | split horizon | 水平分割
00 | multiplexes | 复用
00 | reliable data transfer | 可靠数据传输
00 | stop-and-wait | 停等
00 | sequence number | 序号
00 | cumulative [acknowledgement] | 累积（确认）
00 | go-back-n | 回退N步
00 | selective repeat | 选择重传
00 | tcp connection | TCP连接
00 | three-way handshake | 三次握手
00 | receive window | 接收窗口
00 | flow control | 流量控制
00 | congested | 拥塞
00 | congestion window | 拥塞窗口
00 | additive increase, multiplicative decrease | 加性增、乘性减
00 | fair | 公平
00 | jain's index | Jain指数
00 | demultiplexes | 分用
00 | round-trip time | 往返时间
00 | retransmission timeout | 重传超时
00 | sliding-window | 滑动窗口
00 | connection state | 连接状态
00 | zones [DNS] | 区域
00 | authoritative server | 权威服务器
00 | resolver | 解析器
00 | resource record | 资源记录
00 | persistent connection | 持久连接
00 | head-of-line blocking | 队首阻塞
00 | stream multiplexing | 流复用
00 | tls records | TLS记录
00 | delegate [a zone] | 委派（一个区域）
00 | referral | 转介
00 | iterative resolution | 迭代解析
00 | recursive resolution | 递归解析
00 | transport layer security | 传输层安全
00 | alphabet | 字母表
00 | word [over an alphabet] | 词（字母表上的）
00 | language [formal] | 语言（形式语言）
00 | suffix | 后缀
00 | factor [of a word] | 因子（词的）
00 | subword | 子词
00 | deterministic finite automaton | 确定有限自动机
00 | transition function | 转移函数
00 | accepting states | 接受状态
00 | accessible [state] | 可达（状态）
00 | co-accessible | 可余达
00 | trim [automaton] | 修剪（自动机）
00 | recognisable | 可识别
00 | nondeterministic finite automaton | 非确定有限自动机
00 | $\varepsilon$-closure | $\varepsilon$-闭包
00 | product [automaton] | 乘积（自动机）
00 | letters | 字母
00 | empty word | 空词
00 | concatenation | 连接
00 | powers | 幂
00 | star [Kleene] | 克林闭包
00 | extended [transition function] | 扩展的
00 | accepts | 接受
00 | language recognised | 识别的语言
00 | sink [state] | 陷阱状态
00 | with spontaneous transitions | 带自发转移的
00 | regular expressions | 正则表达式
00 | language denoted | 所表示的语言
00 | regular [language] | 正则
00 | extended regular expression | 扩展正则表达式
00 | local [language] | 局部的
00 | glushkov automaton | Glushkov 自动机
00 | residual [of a language] | 剩余的
00 | equivalent for $l$ | 对于 $L$ 等价
00 | equivalent | 等价
00 | context-free grammar | 上下文无关文法
00 | nonterminals | 非终结符
00 | terminals | 终结符
00 | productions | 产生式
00 | start symbol | 开始符号
00 | derivation | 推导
00 | generated [language] | 生成的
00 | context-free | 上下文无关的
00 | right-linear | 右线性的
00 | parse tree | 语法分析树
00 | leftmost | 最左的
00 | rightmost | 最右的
00 | ambiguous | 有歧义的
00 | weakly equivalent | 弱等价
00 | chomsky normal form | Chomsky 范式
00 | pushdown automaton | 下推自动机
00 | stack alphabet | 栈字母表
00 | sentential form | 句型
00 | immediate derivation | 直接推导
00 | yield [of a parse tree] | 语法分析树的结果
00 | configuration | 格局
00 | first-order signature | 一阶签名
00 | terms [first-order] | 一阶项
00 | atomic formula | 原子公式
00 | first-order formulas | 一阶公式
00 | quantifiers | 量词
00 | predicate logic | 谓词逻辑
00 | bound [variable] | 约束变量
00 | free [variable] | 自由变量
00 | sentence [closed formula] | 语句
00 | substitution | 代入
00 | capture-avoiding | 避免捕获的
00 | variable assignment | 变量赋值
00 | satisfaction | 满足
00 | valid [formula] | 有效的
00 | first-order logical consequence | 一阶逻辑蕴含
00 | sequent | 相继式
00 | inference rule | 推理规则
00 | proof tree | 证明树
00 | natural deduction | 自然演绎
00 | introduction rules | 引入规则
00 | elimination rules | 消去规则
00 | sound | 可靠的
00 | proof checker | 证明检查器
00 | unifier | 合一子
00 | most general unifier | 最一般合一子
00 | occurs check | 出现检查
00 | resolvent | 归结式
00 | implication graph | 蕴含图
00 | function symbols | 函数符号
00 | predicate symbols | 谓词符号
00 | arity | 元数
00 | for all | 对所有
00 | there exists | 存在
00 | hypotheses | 假设
00 | side condition | 附加条件
00 | reductio ad absurdum | 归谬法
00 | refutation | 反驳
00 | string matching | 字符串匹配
00 | bad-character rule | 坏字符规则
00 | failure function | 失效函数
00 | string-matching automaton | 字符串匹配自动机
00 | rolling hash | 滚动哈希
00 | spurious hit | 伪匹配
00 | trie | 字典树
00 | dictionary coder | 字典编码器
00 | lempel--ziv--welch coding | Lempel-Ziv-Welch 编码
00 | bad character | 坏字符
00 | flow network | 流网络
00 | source [of a flow network] | 流网络的源点
00 | flow | 流
00 | residual capacity | 剩余容量
00 | residual network | 剩余网络
00 | augmenting path | 增广路径
00 | matching | 匹配
00 | alternating path | 交替路径
00 | vertex cover | 顶点覆盖
00 | edge-disjoint | 边不相交的
00 | conservation | 守恒
00 | maximum flow | 最大流
00 | net flow | 净流量
00 | matched | 已匹配的
00 | maximum matching | 最大匹配
00 | perfect matching | 完美匹配
00 | separates | 分隔
00 | randomised algorithm | 随机算法
00 | las vegas algorithm | Las Vegas 算法
00 | monte carlo algorithm | Monte Carlo 算法
00 | expected running time | 期望运行时间
00 | one-sided error | 单边误差
00 | amplification | 放大
00 | universal family | 通用族
00 | bloom filter | Bloom 过滤器
00 | false positive | 假阳性
00 | fermat witness | Fermat 见证
00 | carmichael number | Carmichael 数
00 | miller--rabin witness | Miller-Rabin 见证
00 | contracting [an edge] | 收缩（边）
00 | search problem | 搜索问题
00 | goal test | 目标测试
00 | state space | 状态空间
00 | iterative deepening | 迭代加深
00 | uniform-cost search | 一致代价搜索
00 | heuristic | 启发式
00 | admissible | 可采纳的
00 | consistent [heuristic] | 一致的
00 | reachability game | 可达性博弈
00 | game graph | 博弈图
00 | positions | 位置
00 | memoryless [strategy] | 无记忆
00 | winning | 获胜的
00 | winning position | 获胜位置
00 | attractor | 吸引集
00 | game tree | 博弈树
00 | evaluation function | 评估函数
00 | minimax value | 极小极大值
00 | alpha--beta pruning | alpha-beta剪枝
00 | expanded [node] | 已展开
00 | example [labelled data point] | 样本
00 | class label | 类别标签
00 | supervised learning | 监督学习
00 | classifier | 分类器
00 | unsupervised learning | 无监督学习
00 | confusion matrix | 混淆矩阵
00 | accuracy | 准确率
00 | $k$-nearest-neighbour classifier | $k$近邻分类器
00 | $k$-d tree | $k$-d树
00 | decision tree | 决策树
00 | entropy | 熵
00 | information gain | 信息增益
00 | overfits | 过拟合
00 | clustering | 聚类
00 | centroid | 质心
00 | $k$-means cost | $k$-均值代价
00 | $k$-means++ | $k$-means++
00 | hierarchical agglomerative clustering | 层次凝聚聚类
00 | linkage | 连接准则
00 | dendrogram | 树状图
00 | clusters | 簇
00 | functional dependency | 函数依赖
00 | trivial [dependency] | 平凡
00 | implies | 蕴含
00 | armstrong's axioms | Armstrong公理
00 | attribute closure | 属性闭包
00 | minimal cover | 最小覆盖
00 | boyce--codd normal form | Boyce-Codd范式
00 | third normal form | 第三范式
00 | decomposition | 分解
00 | preserves the dependencies | 保持依赖
00 | multivalued dependency | 多值依赖
00 | fourth normal form | 第四范式
00 | transaction | 事务
00 | rollback | 回滚
00 | atomicity | 原子性
00 | consistency | 一致性
00 | isolation | 隔离性
00 | durability | 持久性
00 | dirty read | 脏读
00 | non-repeatable read | 不可重复读
00 | phantom read | 幻读
00 | lost update | 丢失更新
00 | write skew | 写偏斜
00 | isolation level | 隔离级别
00 | satisfies | 满足
00 | reflexivity | 自反性
00 | augmentation | 增广性
00 | transitivity | 传递性
00 | serial [schedule] | 串行
00 | read uncommitted | read uncommitted
00 | read committed | read committed
00 | repeatable read | repeatable read
00 | serializable | serializable
00 | key--value store | 键值存储
00 | thread pool | 线程池
00 | sharding | 分片
00 | lock striping | 锁分段
00 | append-only log | 仅追加日志
00 | replay | 重放
00 | compact [a log] | 压缩
00 | load test | 负载测试
00 | $p$-th latency percentile | 第$p$百分位延迟
00 | workers | 工作者
00 | shards | 分片
