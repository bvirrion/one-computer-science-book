# Glossary — one-computer-science-book Book 5 in zh

Drafted by `claude-haiku-5-5` (Haiku 5.5, effort medium) from the French glossary on 2026-11-29, one call per 120
lines, then reviewed by the coordinator (`claude-opus-5-5`) for the ambiguous lines. Every line is `00`; later books
inherit these lines. A note in brackets gives the sense; never print the note.

00 | compiler phase | 编译器阶段
00 | front end | 前端
00 | back end | 后端
00 | token class | 词法类别
00 | lexeme | 词素
00 | token | 词法单元
00 | scanner | 扫描器
00 | span [of source text] | 跨度
00 | scanner generator | 扫描器生成器
00 | maximal munch | 最长匹配
00 | priority rule | 优先规则
00 | identifier | 标识符
00 | abstract syntax tree | 抽象语法树
00 | nullable | 可空
00 | first set | FIRST集
00 | follow set | FOLLOW集
00 | predictive parsing table | 预测分析表
00 | ll(1) grammar | LL(1)文法
00 | left recursion | 左递归
00 | left factoring | 提取左公因子
00 | recursive descent | 递归下降
00 | binding power | 结合强度
00 | precedence climbing | 优先级爬升
00 | panic-mode recovery | 恐慌模式恢复
00 | synchronising token | 同步词法单元
00 | shift--reduce parsing | 移进-归约分析
00 | handle [LR parsing] | 句柄
00 | lr(0) item | LR(0)项
00 | item closure | 项闭包
00 | goto function | goto函数
00 | viable prefix | 可行前缀
00 | lr(0) automaton | LR(0)自动机
00 | slr table | SLR表
00 | shift--reduce conflict | 移进-归约冲突
00 | reduce--reduce conflict | 归约-归约冲突
00 | lr(1) item | LR(1)项
00 | lalr table | LALR表
00 | parser generator | 语法分析器生成器
00 | reduce [LR action] | 归约
00 | accept [LR action] | 接受
00 | tree-walking interpreter | 树遍历解释器
00 | lexical scope | 词法作用域
00 | dynamic scope | 动态作用域
00 | binding occurrence | 绑定出现
00 | name resolution | 名字解析
00 | static semantics | 静态语义
00 | type checking | 类型检查
00 | error type | 错误类型
00 | $\lambda$-terms | $\lambda$项
00 | abstraction | 抽象
00 | $\alpha$-equivalent | $\alpha$等价
00 | capture-avoiding substitution | 避免捕获的代换
00 | de bruijn | de Bruijn
00 | redex | 可约式
00 | $\beta$-reduction | $\beta$归约
00 | normal form | 范式
00 | evaluation strategy | 求值策略
00 | normal-order reduction | 正规序归约
00 | call by name | 按名调用
00 | call by value | 按值调用
00 | lazy evaluation | 惰性求值
00 | rewriting system | 重写系统
00 | confluent | 合流的
00 | church booleans | Church布尔值
00 | church numeral | Church数
00 | fixed-point combinator | 不动点组合子
00 | operational semantics | 操作语义
00 | small-step semantics | 小步语义
00 | big-step semantics | 大步语义
00 | term rewriting system | 项重写系统
00 | locally confluent | 局部合流的
00 | terminating | 终止的
00 | type system | 类型系统
00 | typing context | 类型上下文
00 | typing judgement | 类型判断
00 | typing rule | 类型规则
00 | typing derivation | 类型推导
00 | simply typed $\lambda$-calculus | 简单类型$\lambda$演算
00 | safe [type system] | 安全的
00 | progress | 进展性
00 | preservation | 保持性
00 | canonical forms | 标准形式
00 | type variable | 类型变量
00 | type scheme | 类型模式
00 | parametrically polymorphic | 参数多态的
00 | let-polymorphism | let多态
00 | type substitution | 类型代换
00 | type equation | 类型方程
00 | type inference | 类型推断
00 | principal type | 主类型
00 | curry--howard correspondence | Curry-Howard对应
00 | affine [type] | 仿射的
00 | intermediate representation | 中间表示
00 | three-address code | 三地址码
00 | temporary | 临时变量
00 | quadruple | 四元式
00 | jumping code | 跳转代码
00 | label generation | 标号生成
00 | back-patching | 回填
00 | basic block | 基本块
00 | leader [of a basic block] | 首指令
00 | instruction selection | 指令选择
00 | code generator | 代码生成器
00 | tile [instruction selection] | 瓦片
00 | naive allocator | 朴素分配器
00 | addresses [three-address code operands] | 地址
00 | virtual registers | 虚拟寄存器
00 | layout [of a stack frame] | 栈帧布局
00 | optimal tiling | 最优瓦片覆盖
00 | commutes | 可交换
00 | dataflow lattice | 数据流格
00 | transfer function | 传递函数
00 | monotone framework | 单调框架
00 | fixed point | 不动点
00 | least fixed point | 最小不动点
00 | worklist algorithm | 工作表算法
00 | live [variable] | 活跃的
00 | definition [of a variable in dataflow] | 定义
00 | static single assignment form | 静态单赋值形式
00 | $\phi$-function | $\phi$函数
00 | dominates | 支配
00 | dominance frontier | 支配边界
00 | constant propagation | 常量传播
00 | constant folding | 常量折叠
00 | copy propagation | 复制传播
00 | value numbering | 值编号
00 | dead code | 死代码
00 | register allocation | 寄存器分配
00 | interference graph | 冲突图
00 | spilled | 溢出
00 | register coalescing | 寄存器合并
00 | backward [analysis] | 后向
00 | liveness | 活跃性
00 | reaches [a definition reaches] | 到达
00 | strictly [dominates] | 严格
00 | immediate dominator | 直接支配者
00 | iterated [dominance frontier] | 迭代
00 | available [expression] | 可用
00 | dead-code elimination | 死代码消除
00 | interfere | 相互冲突
00 | spill cost | 溢出代价
00 | allocator | 分配器
00 | free list | 空闲链表
00 | first fit | 首次适应
00 | best fit | 最佳适应
00 | boundary tag | 边界标记
00 | internal fragmentation | 内部碎片
00 | external fragmentation | 外部碎片
00 | coalescing of free blocks | 空闲块合并
00 | reference counting | 引用计数
00 | reference count | 引用计数值
00 | root set | 根集合
00 | garbage | 垃圾
00 | garbage collection | 垃圾回收
00 | mark-and-sweep | 标记-清除
00 | tri-colour invariant | 三色不变式
00 | copying collector | 复制式回收器
00 | forwarding pointer | 转发指针
00 | generational collector | 分代回收器
00 | remembered set | 记忆集
00 | write barrier | 写屏障
00 | white [object colour] | 白色
00 | grey [object colour] | 灰色
00 | black [object colour] | 黑色
00 | from-space | 源空间
00 | to-space | 目标空间
00 | nursery | 新生代
00 | minor [collection] | 次要（回收）
00 | promotion [to the old generation] | 晋升
00 | major [collection] | 主要（回收）
00 | monolithic kernel | 宏内核
00 | microkernel | 微内核
00 | trap | 陷阱
00 | hardware exception | 硬件异常
00 | interrupt vector | 中断向量
00 | timer interrupt | 时钟中断
00 | preemption | 抢占
00 | process control block | 进程控制块
00 | turnaround time | 周转时间
00 | waiting time | 等待时间
00 | response time | 响应时间
00 | scheduling policy | 调度策略
00 | first come first served | 先到先服务
00 | shortest job first | 最短作业优先
00 | shortest remaining time first | 最短剩余时间优先
00 | time slice | 时间片
00 | multilevel feedback queue | 多级反馈队列
00 | fair-share scheduling | 公平份额调度
00 | lottery scheduling | 彩票调度
00 | stride scheduling | 步长调度
00 | real-time scheduling | 实时调度
00 | deadline | 截止时间
00 | rate-monotonic scheduling | 速率单调调度
00 | earliest deadline first | 最早截止时间优先
00 | stride | 步长
00 | pass [stride scheduling counter] | 步数
00 | virtual memory | 虚拟内存
00 | address space | 地址空间
00 | virtual address | 虚拟地址
00 | physical address | 物理地址
00 | pages | 页
00 | page frames | 页框
00 | page table | 页表
00 | page-table entries | 页表项
00 | multi-level page table | 多级页表
00 | translation lookaside buffer | 转换检测缓冲区
00 | tlb reach | TLB覆盖范围
00 | address-space identifier | 地址空间标识符
00 | page fault | 缺页
00 | demand paging | 按需分页
00 | optimal replacement | 最优替换
00 | clock algorithm | 时钟算法
00 | second-chance bit | 二次机会位
00 | belady's anomaly | Belady异常
00 | stack algorithm | 栈算法
00 | working set | 工作集
00 | thrashing | 抖动
00 | copy on write | 写时复制
00 | memory-mapped file | 内存映射文件
00 | paging | 分页
00 | sector | 扇区
00 | disk block | 磁盘块
00 | seek time | 寻道时间
00 | rotational latency | 旋转延迟
00 | disk scheduling | 磁盘调度
00 | scan algorithm | 电梯算法
00 | erase block | 擦除块
00 | flash translation layer | 闪存转换层
00 | wear levelling | 磨损均衡
00 | write amplification | 写放大
00 | superblock | 超级块
00 | block bitmap | 块位图
00 | inode table | inode表
00 | direct blocks | 直接块
00 | indirect block | 一级间接块
00 | directory entry | 目录项
00 | crash consistency | 崩溃一致性
00 | journaling | 日志记录
00 | idempotent | 幂等
00 | log-structured file system | 日志结构文件系统
00 | segment cleaning | 段清理
00 | raid | RAID
00 | striping | 条带化
00 | mirroring | 镜像
00 | parity block | 奇偶校验块
00 | shortest seek time first | 最短寻道时间优先
00 | cleaning [of segments] | 段清理
00 | safety property | 安全性质
00 | liveness property | 活性性质
00 | livelock | 活锁
00 | coffman conditions | Coffman 条件
00 | resource-allocation graph | 资源分配图
00 | lock ordering | 锁排序
00 | safe state | 安全状态
00 | banker's algorithm | 银行家算法
00 | deadlock detection | 死锁检测
00 | monitor | 管程
00 | hoare semantics | Hoare 语义
00 | mesa semantics | Mesa 语义
00 | memory model | 内存模型
00 | sequential consistency | 顺序一致性
00 | read-modify-write operation | 读-改-写操作
00 | compare-and-swap | 比较并交换
00 | acquire ordering | 获取序
00 | release ordering | 释放序
00 | lock-free | 无锁
00 | wait-free | 无等待
00 | aba problem | ABA 问题
00 | linearisable | 可线性化
00 | linearisation point | 线性化点
00 | system virtual machine | 系统虚拟机
00 | hypervisor | 虚拟机监视器
00 | type-1 hypervisor | 1 型虚拟机监视器
00 | type-2 hypervisor | 2 型虚拟机监视器
00 | guest | 客户机
00 | sensitive instruction | 敏感指令
00 | privileged instruction | 特权指令
00 | trap and emulate | 陷入并模拟
00 | binary translation | 二进制翻译
00 | paravirtualisation | 半虚拟化
00 | nested paging | 嵌套分页
00 | kernel namespace | 内核命名空间
00 | control group | 对照组
00 | resource limit | 资源限制
00 | isolation boundary | 隔离边界
00 | turing machine | 图灵机
00 | multi-tape turing machine | 多带图灵机
00 | primitive recursive functions | 原始递归函数
00 | \(\mu\)-recursive functions | μ-递归函数
00 | ackermann function | Ackermann 函数
00 | church--turing thesis | Church-Turing 论题
00 | universal turing machine | 通用图灵机
00 | decider | 判定器
00 | halting problem | 停机问题
00 | many-one reduction | 多对一归约
00 | semantic [property] | 语义性质
00 | non-trivial | 非平凡的
00 | post correspondence problem | Post 对应问题
00 | busy beaver function | 忙碌海狸函数
00 | halts | 停机
00 | primitive recursion | 原始递归
00 | minimisation | 极小化
00 | recognises | 识别
00 | instance size | 实例规模
00 | time complexity class | 时间复杂度类
00 | space complexity class | 空间复杂度类
00 | class p | P 类
00 | verifier | 验证器
00 | class np | NP 类
00 | nondeterministic turing machine | 非确定性图灵机
00 | self-reducible | 自归约
00 | exp | EXP
00 | pspace | PSPACE
00 | tqbf | TQBF
00 | class l | L 类
00 | class nl | NL 类
00 | log-space reduction | 对数空间归约
00 | polynomial-time reduction | 多项式时间归约
00 | np-hard | NP 难
00 | np-complete | NP 完全
00 | independent set | 独立集
00 | clique | 团
00 | hamiltonian cycle | 哈密顿回路
00 | subset sum problem | 子集和问题
00 | gadget | 小工具
00 | co-np | co-NP
00 | 2-sat | 2-SAT
00 | strongly np-complete | 强 NP 完全
00 | approximation algorithm | 近似算法
00 | approximation ratio | 近似比
00 | maximal matching | 极大匹配
00 | set cover problem | 集合覆盖问题
00 | metric travelling salesman problem | 度量旅行商问题
00 | tree doubling | 树加倍法
00 | inapproximability | 不可近似性
00 | relaxed problem | 松弛问题
00 | relaxation bound | 松弛界
00 | watched literals | 监视文字
00 | solver implication graph | 求解器蕴含图
00 | conflict clause | 冲突子句
00 | clause learning | 子句学习
00 | unique implication point | 唯一蕴含点
00 | backjumping | 回跳
00 | cdcl solver | CDCL 求解器
00 | horn clause | Horn 子句
00 | horn-sat | Horn-SAT
00 | forward chaining | 前向链
00 | local search | 局部搜索
00 | 2-opt move | 2-opt 移动
00 | walksat | WalkSAT
00 | self-information | 自信息
00 | entropy of a source | 信源熵
00 | uniquely decodable | 唯一可译码
00 | kraft inequality | Kraft 不等式
00 | binary symmetric channel | 二元对称信道
00 | channel capacity | 信道容量
00 | repetition code | 重复码
00 | hamming distance | Hamming 距离
00 | minimum distance | 最小距离
00 | error-correcting code | 纠错码
00 | linear code | 线性码
00 | generator matrix | 生成矩阵
00 | parity-check matrix | 奇偶校验矩阵
00 | syndrome | 伴随式
00 | hamming code | 汉明码
00 | sphere-packing bound | 球填装界
00 | perfect code | 完美码
00 | cyclic code | 循环码
00 | reed--solomon code | 里德-所罗门码
00 | block entropy | 块熵
00 | rate [of a code] | 码率
00 | generator polynomial | 生成多项式
00 | hoare triple | 霍尔三元组
00 | hoare logic | 霍尔逻辑
00 | assignment axiom | 赋值公理
00 | rule of consequence | 结果推论规则
00 | weakest precondition | 最弱前置条件
00 | strongest postcondition | 最强后置条件
00 | annotated program | 带注释的程序
00 | verification conditions | 验证条件
00 | bit-blasting | 位爆破
00 | kripke structure | 克里普克结构
00 | temporal logic | 时序逻辑
00 | computation tree logic | 计算树逻辑
00 | linear temporal logic | 线性时序逻辑
00 | model checking | 模型检验
00 | counterexample trace | 反例踪迹
00 | state explosion | 状态爆炸
00 | database page | 数据库页
00 | slotted page | 槽页
00 | record identifier | 记录标识符
00 | buffer pool | 缓冲池
00 | pin count | 钉住计数
00 | dirty page | 脏页
00 | b+ tree | B+树
00 | order [of a B+ tree] | 阶数
00 | fill factor | 填充因子
00 | node split | 节点分裂
00 | bulk loading | 批量加载
00 | static hashing | 静态哈希
00 | extendible hashing | 可扩展哈希
00 | linear hashing | 线性哈希
00 | log-structured merge tree | 日志结构合并树
00 | memtable | 内存表
00 | sorted run | 有序段
00 | read amplification | 读放大
00 | clustered [index] | 聚簇索引
00 | secondary index | 辅助索引
00 | covering [index] | 覆盖索引
00 | slot array | 槽数组
00 | directory [extendible hashing] | 目录
00 | global depth | 全局深度
00 | local depth | 局部深度
00 | query plan | 查询计划
00 | physical operators | 物理算子
00 | access path | 访问路径
00 | external merge sort | 外部归并排序
00 | nested-loop join | 嵌套循环连接
00 | block nested-loop join | 块嵌套循环连接
00 | index nested-loop join | 索引嵌套循环连接
00 | sort--merge join | 排序归并连接
00 | hash join | 哈希连接
00 | selectivity | 选择率
00 | cardinality estimate | 基数估计
00 | equi-depth histogram | 等深直方图
00 | left-deep plan | 左深计划
00 | cost-based optimiser | 基于代价的优化器
00 | interesting order | 有意义的排序
00 | equi-width histogram | 等宽直方图
00 | conflicting operations | 冲突操作
00 | conflict serialisability | 冲突可串行化
00 | precedence graph | 优先图
00 | view serialisability | 视图可串行化
00 | two-phase locking | 两阶段封锁
00 | strict two-phase locking | 严格两阶段封锁
00 | cascading abort | 级联中止
00 | recoverable schedule | 可恢复调度
00 | wait-for graph | 等待图
00 | wait--die | 等待-死亡
00 | wound--wait | 伤害-等待
00 | multiversion concurrency control | 多版本并发控制
00 | snapshot isolation | 快照隔离
00 | serialisable snapshot isolation | 可串行化快照隔离
00 | predicate lock | 谓词锁
00 | trigger | 触发器
00 | write-ahead log | 预写式日志
00 | log sequence number | 日志序列号
00 | redo record | 重做记录
00 | undo record | 撤销记录
00 | checkpoint | 检查点
00 | lock point | 加锁点
00 | analysis [recovery phase] | 分析
00 | losers [transactions] | 失败事务
00 | redo | 重做
00 | undo | 撤销
00 | speed-up | 加速比
00 | efficiency [parallel] | 效率
00 | data parallelism | 数据并行
00 | task parallelism | 任务并行
00 | fork--join | 分叉-合并
00 | work [total operations] | 工作量
00 | parallelism | 并行度
00 | greedy scheduler | 贪心调度器
00 | work stealing | 工作窃取
00 | parallel reduction | 并行归约
00 | prefix sum | 前缀和
00 | false sharing | 伪共享
00 | simd | SIMD
00 | vectorisation | 向量化
00 | distributed system | 分布式系统
00 | synchronous system | 同步系统
00 | asynchronous system | 异步系统
00 | crash failure | 崩溃故障
00 | omission failure | 遗漏故障
00 | byzantine failure | 拜占庭故障
00 | failure detector | 故障检测器
00 | two generals problem | 两将军问题
00 | remote procedure call | 远程过程调用
00 | stub | 桩
00 | marshalling | 编组
00 | idempotent operation | 幂等操作
00 | at-least-once semantics | 至少一次语义
00 | at-most-once semantics | 至多一次语义
00 | happened-before relation | 先行发生关系
00 | concurrent events | 并发事件
00 | lamport clock | Lamport 时钟
00 | vector clock | 向量时钟
00 | causal delivery | 因果有序投递
00 | consistent cut | 一致割集
00 | channel state | 信道状态
00 | global snapshot | 全局快照
00 | chandy--lamport algorithm | Chandy-Lamport 算法
00 | replication [of data] | 复制
00 | primary--backup replication | 主备复制
00 | state-machine replication | 状态机复制
00 | consistency model | 一致性模型
00 | causal consistency | 因果一致性
00 | eventual consistency | 最终一致性
00 | conflict-free replicated data type | 无冲突复制数据类型
00 | write quorums | 写quorum
00 | read quorums | 读quorum
00 | quorum | 法定人数
00 | consensus problem | 共识问题
00 | partial synchrony | 部分同步
00 | raft | Raft
00 | election terms | 任期
00 | leader election | 领导者选举
00 | replicated log | 复制日志
00 | commit index | 提交索引
00 | log matching property | 日志匹配性质
00 | two-phase commit | 两阶段提交
00 | coordinator | 协调者
00 | blocking protocol | 阻塞式协议
00 | network partition | 网络分区
00 | kerckhoffs's principle | Kerckhoffs 原则
00 | attack model | 攻击模型
00 | perfect secrecy | 完美保密性
00 | computational security | 计算安全性
00 | indistinguishability | 不可区分性
00 | one-time pad | 一次性密码本
00 | block cipher | 分组密码
00 | round key | 轮密钥
00 | aes | AES
00 | mode of operation | 工作模式
00 | ecb mode | ECB 模式
00 | cbc mode | CBC 模式
00 | initialisation vector | 初始化向量
00 | ctr mode | CTR 模式
00 | padding oracle | 填充预言机
00 | stream cipher | 流密码
00 | keystream | 密钥流
00 | nonce | 一次性随机数
00 | cryptographic hash function | 密码学哈希函数
00 | preimage resistance | 原像抗性
00 | second-preimage resistance | 第二原像抗性
00 | collision resistance | 碰撞抗性
00 | merkle--damgård construction | Merkle–Damgård 结构
00 | length-extension attack | 长度扩展攻击
00 | message authentication code | 消息认证码
00 | hmac | HMAC
00 | authenticated encryption | 认证加密
00 | aead | AEAD
00 | public-key cryptography | 公钥密码学
00 | diffie--hellman key exchange | Diffie–Hellman 密钥交换
00 | discrete-logarithm problem | 离散对数问题
00 | man-in-the-middle attack | 中间人攻击
00 | rsa | RSA
00 | textbook rsa | 教科书式 RSA
00 | oaep | OAEP
00 | elliptic curve | 椭圆曲线
00 | hash-then-sign | 先哈希后签名
00 | schnorr signature | Schnorr 签名
00 | certificate chain | 证书链
00 | trust anchor | 信任锚
00 | revocation | 吊销
00 | forward secrecy | 前向保密性
00 | password hashing | 口令哈希
00 | key-derivation function | 密钥派生函数
00 | threat model | 威胁模型
00 | asset | 资产
00 | adversary | 攻击者
00 | trust boundary | 信任边界
00 | attack surface | 攻击面
00 | stack smashing | 栈溢出
00 | integer overflow vulnerability | 整数溢出漏洞
00 | stack canary | 栈金丝雀
00 | address-space layout randomisation | 地址空间布局随机化
00 | non-executable memory | 不可执行内存
00 | control-flow integrity | 控制流完整性
00 | parameterised query | 参数化查询
00 | command injection | 命令注入
00 | path traversal | 路径遍历
00 | input validation | 输入验证
00 | output encoding | 输出编码
00 | cross-site scripting | 跨站脚本攻击
00 | cross-site request forgery | 跨站请求伪造
00 | session token | 会话令牌
00 | access-control matrix | 访问控制矩阵
00 | access-control list | 访问控制列表
00 | capability [security] | 能力
00 | role-based access control | 基于角色的访问控制
00 | least privilege | 最小权限
00 | privilege separation | 权限分离
00 | confused deputy | 混淆代理人
00 | requirement | 需求
00 | use case | 用例
00 | uml class diagram | UML 类图
00 | sequence diagram | 顺序图
00 | modularity | 模块性
00 | coupling | 耦合
00 | cohesion | 内聚
00 | information hiding | 信息隐藏
00 | dependency inversion | 依赖倒置
00 | design pattern | 设计模式
00 | strategy pattern | 策略模式
00 | observer pattern | 观察者模式
00 | adapter pattern | 适配器模式
00 | model--view--controller | 模型–视图–控制器
00 | integration test | 集成测试
00 | test double | 测试替身
00 | metamorphic testing | 变形测试
00 | shrinking | 缩减
00 | mutation testing | 变异测试
00 | mutant | 变异体
00 | mutation score | 变异得分
00 | equivalent mutant | 等价变异体
00 | continuous integration | 持续集成
00 | code review | 代码审查
00 | refactoring | 重构
00 | characterisation test | 特征化测试
00 | technical debt | 技术债务
00 | homogeneous coordinates | 齐次坐标
00 | model transform | 模型变换
00 | view transform | 视图变换
00 | projection matrix | 投影矩阵
00 | perspective projection | 透视投影
00 | view frustum | 视锥体
00 | perspective division | 透视除法
00 | rasterisation | 光栅化
00 | edge function | 边函数
00 | top-left rule | 左上角规则
00 | depth buffer | 深度缓冲区
00 | back-face culling | 背面剔除
00 | lambertian shading | 朗伯着色
00 | gouraud shading | 高洛德着色
00 | phong shading | 冯氏着色
00 | ray tracing | 光线追踪
00 | primary ray | 主光线
00 | shadow ray | 阴影光线
