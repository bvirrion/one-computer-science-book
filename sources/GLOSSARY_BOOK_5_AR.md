# Glossary — one-computer-science-book Book 5 in ar

Drafted by `claude-haiku-5-5` (Haiku 5.5, effort medium) from the French glossary on 2026-11-29, one call per 120
lines, then reviewed by the coordinator (`claude-opus-5-5`) for the ambiguous lines. Every line is `00`; later books
inherit these lines. A note in brackets gives the sense; never print the note.

00 | compiler phase | مرحلة المترجم
00 | front end | الواجهة الأمامية
00 | back end | الواجهة الخلفية
00 | token class | صنف الرمز
00 | lexeme | اللكسيم
00 | token | الرمز
00 | scanner | الماسح الضوئي
00 | span [of source text] | المدى
00 | scanner generator | مولّد الماسحات الضوئية
00 | maximal munch | أطول مطابقة
00 | priority rule | قاعدة الأولوية
00 | identifier | المُعرِّف
00 | abstract syntax tree | شجرة البناء المجرّدة
00 | nullable | قابل للخلو
00 | first set | مجموعة FIRST
00 | follow set | مجموعة FOLLOW
00 | predictive parsing table | جدول التحليل التنبئي
00 | ll(1) grammar | قواعد LL(1)
00 | left recursion | العودية اليسرى
00 | left factoring | التفكيك اليساري
00 | recursive descent | التحليل بالنزول التكراري
00 | binding power | قوة الربط
00 | precedence climbing | تسلق الأولويات
00 | panic-mode recovery | الاسترداد بوضع الذعر
00 | synchronising token | الرمز المزامِن
00 | shift--reduce parsing | التحليل بالإزاحة والاختزال
00 | handle [LR parsing] | المقبض
00 | lr(0) item | البند LR(0)
00 | item closure | إغلاق البنود
00 | goto function | دالة الانتقال
00 | viable prefix | البادئة الصالحة
00 | lr(0) automaton | الأتمتة LR(0)
00 | slr table | جدول SLR
00 | shift--reduce conflict | تعارض الإزاحة والاختزال
00 | reduce--reduce conflict | تعارض الاختزال والاختزال
00 | lr(1) item | البند LR(1)
00 | lalr table | جدول LALR
00 | parser generator | مولّد المحللات النحوية
00 | reduce [LR action] | اختزل
00 | accept [LR action] | اقبل
00 | tree-walking interpreter | مفسِّر بالمرور على الشجرة
00 | lexical scope | النطاق المعجمي
00 | dynamic scope | النطاق الديناميكي
00 | binding occurrence | تواجد الربط
00 | name resolution | حلّ الأسماء
00 | static semantics | الدلالات الساكنة
00 | type checking | فحص الأنواع
00 | error type | نوع الخطأ
00 | $\lambda$-terms | حدود $\lambda$
00 | abstraction | التجريد
00 | $\alpha$-equivalent | متكافئات $\alpha$
00 | capture-avoiding substitution | الاستبدال المتجنِّب للالتقاط
00 | de bruijn | دي برويجن
00 | redex | التعبير القابل للاختزال
00 | $\beta$-reduction | اختزال $\beta$
00 | normal form | الصيغة الطبيعية
00 | evaluation strategy | استراتيجية التقييم
00 | normal-order reduction | الاختزال بترتيب عادي
00 | call by name | الاستدعاء بالاسم
00 | call by value | الاستدعاء بالقيمة
00 | lazy evaluation | التقييم الكسول
00 | rewriting system | نظام إعادة الكتابة
00 | confluent | متقارب
00 | church booleans | قيم بوليانية كنسية
00 | church numeral | عدد كنسي
00 | fixed-point combinator | مُركِّب النقطة الثابتة
00 | operational semantics | الدلالات الإجرائية
00 | small-step semantics | الدلالات ذات الخطوات الصغيرة
00 | big-step semantics | الدلالات ذات الخطوات الكبيرة
00 | term rewriting system | نظام إعادة كتابة الحدود
00 | locally confluent | متقارب محليًا
00 | terminating | منتهٍ
00 | type system | نظام الأنواع
00 | typing context | سياق الأنواع
00 | typing judgement | حكم الأنواع
00 | typing rule | قاعدة الأنواع
00 | typing derivation | اشتقاق الأنواع
00 | simply typed $\lambda$-calculus | حساب لامدا المُنمَّط بسيطًا
00 | safe [type system] | آمن
00 | progress | التقدم
00 | preservation | الحفظ
00 | canonical forms | الصيغ القانونية
00 | type variable | متغير النوع
00 | type scheme | مخطط النوع
00 | parametrically polymorphic | متعدد الأشكال الوسيطي
00 | let-polymorphism | تعدد أشكال let
00 | type substitution | استبدال الأنواع
00 | type equation | معادلة الأنواع
00 | type inference | استنتاج الأنواع
00 | principal type | النوع الرئيسي
00 | curry--howard correspondence | مراسلة كاري-هاوارد
00 | affine [type] | تآلفي
00 | intermediate representation | التمثيل الوسيط
00 | three-address code | كود ثلاثي العناوين
00 | temporary | مؤقت
00 | quadruple | رباعية
00 | jumping code | كود القفز
00 | label generation | توليد الوسوم
00 | back-patching | الترقيع الرجعي
00 | basic block | كتلة أساسية
00 | leader [of a basic block] | الرأس
00 | instruction selection | اختيار التعليمات
00 | code generator | مولّد الكود
00 | tile [instruction selection] | بلاطة
00 | naive allocator | مخصِّص ساذج
00 | addresses [three-address code operands] | العناوين
00 | virtual registers | السجلات الافتراضية
00 | layout [of a stack frame] | تخطيط إطار المكدس
00 | optimal tiling | البلطجة المثلى
00 | commutes | يتبادل
00 | dataflow lattice | شبكة تدفق البيانات
00 | transfer function | دالة النقل
00 | monotone framework | الإطار الرتيب
00 | fixed point | نقطة ثابتة
00 | least fixed point | أصغر نقطة ثابتة
00 | worklist algorithm | خوارزمية قائمة العمل
00 | live [variable] | حيّ
00 | definition [of a variable in dataflow] | تعريف
00 | static single assignment form | صيغة SSA
00 | $\phi$-function | دالة $\phi$
00 | dominates | يهيمن
00 | dominance frontier | حدّ الهيمنة
00 | constant propagation | انتشار الثوابت
00 | constant folding | طيّ الثوابت
00 | copy propagation | انتشار النسخ
00 | value numbering | ترقيم القيم
00 | dead code | الشيفرة الميتة
00 | register allocation | تخصيص السجلات
00 | interference graph | مخطط التداخل
00 | spilled | مُفرَّغ
00 | register coalescing | دمج السجلات
00 | backward [analysis] | عكسي
00 | liveness | الحيوية
00 | reaches [a definition reaches] | يصل
00 | strictly [dominates] | يهيمن بشكل صارم
00 | immediate dominator | الهيمن المباشر
00 | iterated [dominance frontier] | متكرر
00 | available [expression] | متاح
00 | dead-code elimination | حذف الشيفرة الميتة
00 | interfere | يتداخل
00 | spill cost | تكلفة التفريغ
00 | allocator | المخصِّص
00 | free list | قائمة الكتل الحرة
00 | first fit | أول ملاءمة
00 | best fit | أفضل ملاءمة
00 | boundary tag | وسم الحدود
00 | internal fragmentation | التجزؤ الداخلي
00 | external fragmentation | التجزؤ الخارجي
00 | coalescing of free blocks | دمج الكتل الحرة
00 | reference counting | عدّ المراجع
00 | reference count | عدّاد المراجع
00 | root set | مجموعة الجذور
00 | garbage | القمامة
00 | garbage collection | جمع القمامة
00 | mark-and-sweep | التعليم والمسح
00 | tri-colour invariant | الثلاثية اللونية غير المتغيرة
00 | copying collector | جامع النسخ
00 | forwarding pointer | مؤشر إعادة التوجيه
00 | generational collector | جامع الأجيال
00 | remembered set | مجموعة التذكّر
00 | write barrier | حاجز الكتابة
00 | white [object colour] | أبيض
00 | grey [object colour] | رمادي
00 | black [object colour] | أسود
00 | from-space | الفضاء المصدر
00 | to-space | الفضاء الهدف
00 | nursery | حضانة
00 | minor [collection] | صغرى
00 | promotion [to the old generation] | ترقية
00 | major [collection] | كبرى
00 | monolithic kernel | النواة الأحادية
00 | microkernel | النواة المصغّرة
00 | trap | الاستثناء الفخّي
00 | hardware exception | استثناء عتادي
00 | interrupt vector | متجه المقاطعة
00 | timer interrupt | مقاطعة المؤقت
00 | preemption | الاستباق
00 | process control block | كتلة التحكم بالعملية
00 | turnaround time | زمن الدوران
00 | waiting time | زمن الانتظار
00 | response time | زمن الاستجابة
00 | scheduling policy | سياسة الجدولة
00 | first come first served | الأول وارد أولاً مخدوم أولاً
00 | shortest job first | أقصر مهمة أولاً
00 | shortest remaining time first | أقصر زمن متبقٍ أولاً
00 | time slice | شريحة زمنية
00 | multilevel feedback queue | طوابير متعددة المستويات ذات التغذية الراجعة
00 | fair-share scheduling | الجدولة بالحصص العادلة
00 | lottery scheduling | الجدولة باليانصيب
00 | stride scheduling | الجدولة بالخطوات
00 | real-time scheduling | الجدولة في الزمن الحقيقي
00 | deadline | الموعد النهائي
00 | rate-monotonic scheduling | الجدولة الرتيبة بحسب المعدل
00 | earliest deadline first | أقرب موعد نهائي أولاً
00 | stride | خطوة
00 | pass [stride scheduling counter] | مرور
00 | virtual memory | الذاكرة الافتراضية
00 | address space | فضاء العناوين
00 | virtual address | العنوان الافتراضي
00 | physical address | العنوان الفعلي
00 | pages | صفحات
00 | page frames | إطارات الصفحات
00 | page table | جدول الصفحات
00 | page-table entries | مدخلات جدول الصفحات
00 | multi-level page table | جدول صفحات متعدد المستويات
00 | translation lookaside buffer | المخزن المؤقت لترجمة العناوين
00 | tlb reach | مدى المخزن المؤقت لترجمة العناوين
00 | address-space identifier | معرّف فضاء العناوين
00 | page fault | خطأ الصفحة
00 | demand paging | الترحيل عند الطلب
00 | optimal replacement | الاستبدال الأمثل
00 | clock algorithm | خوارزمية الساعة
00 | second-chance bit | بت الفرصة الثانية
00 | belady's anomaly | شذوذ بيلادي
00 | stack algorithm | خوارزمية المكدّس
00 | working set | مجموعة العمل
00 | thrashing | الانهيار
00 | copy on write | النسخ عند الكتابة
00 | memory-mapped file | ملف مُسقَط في الذاكرة
00 | paging | الترقيم بالصفحات
00 | sector | قطاع
00 | disk block | كتلة القرص
00 | seek time | زمن البحث
00 | rotational latency | زمن التأخر الدوراني
00 | disk scheduling | جدولة القرص
00 | scan algorithm | خوارزمية المصعد
00 | erase block | كتلة المسح
00 | flash translation layer | طبقة ترجمة الفلاش
00 | wear levelling | توزيع البلى
00 | write amplification | تضخيم الكتابة
00 | superblock | الكتلة الفائقة
00 | block bitmap | خريطة بتية للكتل
00 | inode table | جدول العُقد
00 | direct blocks | الكتل المباشرة
00 | indirect block | الكتلة غير المباشرة
00 | directory entry | مدخل الدليل
00 | crash consistency | اتساق التعافي من الأعطال
00 | journaling | التسجيل في دفتر اليوميات
00 | idempotent | عديم التأثير
00 | log-structured file system | نظام الملفات المسجّل في السجل
00 | segment cleaning | تنظيف الشرائح
00 | raid | RAID
00 | striping | تشريط البيانات
00 | mirroring | المرآة
00 | parity block | كتلة التماثل
00 | shortest seek time first | أقصر زمن بحث أولاً
00 | cleaning [of segments] | تنظيف
00 | safety property | خاصية الأمان
00 | liveness property | خاصية الحيوية
00 | livelock | الانحباس الحي
00 | coffman conditions | شروط كوفمان
00 | resource-allocation graph | مخطط تخصيص الموارد
00 | lock ordering | ترتيب اقتناء الأقفال
00 | safe state | الحالة الآمنة
00 | banker's algorithm | خوارزمية المصرفي
00 | deadlock detection | كشف الجمود
00 | monitor | المراقب
00 | hoare semantics | دلالات هоар
00 | mesa semantics | دلالات ميسا
00 | memory model | نموذج الذاكرة
00 | sequential consistency | الاتساق التسلسلي
00 | read-modify-write operation | عملية القراءة-التعديل-الكتابة
00 | compare-and-swap | المقارنة والمبادلة
00 | acquire ordering | ترتيب الاكتساب
00 | release ordering | ترتيب التحرير
00 | lock-free | خالٍ من الأقفال
00 | wait-free | خالٍ من الانتظار
00 | aba problem | مشكلة ABA
00 | linearisable | قابل للتخطيط الخطي
00 | linearisation point | نقطة التخطيط الخطي
00 | system virtual machine | آلة افتراضية للنظام
00 | hypervisor | المشرف الافتراضي
00 | type-1 hypervisor | المشرف الافتراضي من النوع 1
00 | type-2 hypervisor | المشرف الافتراضي من النوع 2
00 | guest | الضيف
00 | sensitive instruction | تعليمة حساسة
00 | privileged instruction | تعليمة ممتازة
00 | trap and emulate | الاعتراض والمحاكاة
00 | binary translation | الترجمة الثنائية
00 | paravirtualisation | شبه الافتراضية
00 | nested paging | التصفح المتداخل للصفحات
00 | kernel namespace | فضاء أسماء النواة
00 | control group | مجموعة التحكم
00 | resource limit | حد الموارد
00 | isolation boundary | حدّ العزل
00 | turing machine | آلة تورينغ
00 | multi-tape turing machine | آلة تورينغ متعددة الأشرطة
00 | primitive recursive functions | الدوال التكرارية الأولية
00 | \(\mu\)-recursive functions | الدوال التكرارية-μ
00 | ackermann function | دالة أكرمان
00 | church--turing thesis | أطروحة تشيرش-تورينغ
00 | universal turing machine | آلة تورينغ الشاملة
00 | decider | المقرِّر
00 | halting problem | مشكلة التوقف
00 | many-one reduction | الاختزال متعدد-إلى-واحد
00 | semantic [property] | دلالية
00 | non-trivial | غير تافه
00 | post correspondence problem | مشكلة تطابق بوست
00 | busy beaver function | دالة القندس المشغول
00 | halts | تتوقف
00 | primitive recursion | التكرار الأولي
00 | minimisation | التصغير
00 | recognises | يتعرّف على
00 | instance size | حجم النسخة
00 | time complexity class | صنف التعقيد الزمني
00 | space complexity class | صنف التعقيد المكاني
00 | class p | الصنف P
00 | verifier | المُحقِّق
00 | class np | الصنف NP
00 | nondeterministic turing machine | آلة تورينغ غير حتمية
00 | self-reducible | ذاتي الاختزال
00 | exp | EXP
00 | pspace | PSPACE
00 | tqbf | TQBF
00 | class l | الصنف L
00 | class nl | الصنف NL
00 | log-space reduction | اختزال بفضاء لوغاريتمي
00 | polynomial-time reduction | اختزال زمني متعدد الحدود
00 | np-hard | NP-صعب
00 | np-complete | NP-كامل
00 | independent set | المجموعة المستقلة
00 | clique | الزمرة
00 | hamiltonian cycle | الدورة الهاميلتونية
00 | subset sum problem | مشكلة مجموع المجموعة الجزئية
00 | gadget | أداة الاختزال
00 | co-np | co-NP
00 | 2-sat | 2-SAT
00 | strongly np-complete | NP-كامل بقوة
00 | approximation algorithm | خوارزمية التقريب
00 | approximation ratio | نسبة التقريب
00 | maximal matching | المطابقة العظمى
00 | set cover problem | مشكلة تغطية المجموعات
00 | metric travelling salesman problem | مشكلة البائع المتجول المترية
00 | tree doubling | مضاعفة الشجرة
00 | inapproximability | عدم قابلية التقريب
00 | relaxed problem | مشكلة مُرخاة
00 | relaxation bound | حد الإرخاء
00 | watched literals | الliterals المراقَبة
00 | solver implication graph | مخطط الاستلزام للمحل
00 | conflict clause | بند التعارض
00 | clause learning | تعلم البنود
00 | unique implication point | نقطة الاستلزام الفريدة
00 | backjumping | التراجع غير الزمني
00 | cdcl solver | محلّل CDCL
00 | horn clause | بند هورن
00 | horn-sat | Horn-SAT
00 | forward chaining | التسلسل الأمامي
00 | local search | البحث المحلي
00 | 2-opt move | حركة 2-opt
00 | walksat | WalkSAT
00 | self-information | المعلومات الذاتية
00 | entropy of a source | إنتروبيا المصدر
00 | uniquely decodable | قابل لفك الترميز بشكل فريد
00 | kraft inequality | متباينة كرافت
00 | binary symmetric channel | القناة الثنائية المتماثلة
00 | channel capacity | سعة القناة
00 | repetition code | شيفرة التكرار
00 | hamming distance | مسافة هامينغ
00 | minimum distance | المسافة الدنيا
00 | error-correcting code | شيفرة تصحيح الأخطاء
00 | linear code | الشفرة الخطية
00 | generator matrix | مصفوفة المولِّد
00 | parity-check matrix | مصفوفة فحص التكافؤ
00 | syndrome | المتلازمة
00 | hamming code | شفرة هامينغ
00 | sphere-packing bound | حدّ تعبئة الكرات
00 | perfect code | الشفرة التامة
00 | cyclic code | الشفرة الدورية
00 | reed--solomon code | شفرة ريد-سولومون
00 | block entropy | إنتروبيا الكتل
00 | rate [of a code] | معدل الشفرة
00 | generator polynomial | كثيرة الحدود المولِّدة
00 | hoare triple | الثلاثية لهوار
00 | hoare logic | منطق هوار
00 | assignment axiom | مسلَّمة الإسناد
00 | rule of consequence | قاعدة النتيجة
00 | weakest precondition | أضعف شرط مسبق
00 | strongest postcondition | أقوى شرط لاحق
00 | annotated program | البرنامج المُشروَح
00 | verification conditions | شروط التحقق
00 | bit-blasting | bit-blasting
00 | kripke structure | بنية كريبكه
00 | temporal logic | المنطق الزمني
00 | computation tree logic | منطق شجرة الحساب
00 | linear temporal logic | المنطق الزمني الخطي
00 | model checking | التحقق من النماذج
00 | counterexample trace | أثر المثال المضاد
00 | state explosion | انفجار عدد الحالات
00 | database page | صفحة قاعدة البيانات
00 | slotted page | الصفحة ذات الفتحات
00 | record identifier | معرّف السجل
00 | buffer pool | مجمع المخازن المؤقتة
00 | pin count | عدد التثبيت
00 | dirty page | الصفحة المُعدَّلة
00 | b+ tree | شجرة B+
00 | order [of a B+ tree] | رتبة
00 | fill factor | معامل الملء
00 | node split | انشطار العقدة
00 | bulk loading | التحميل الجماعي
00 | static hashing | التجزئة الساكنة
00 | extendible hashing | التجزئة القابلة للتوسع
00 | linear hashing | التجزئة الخطية
00 | log-structured merge tree | شجرة الدمج ذات البنية السجلّية
00 | memtable | memtable
00 | sorted run | تسلسل مرتَّب
00 | read amplification | تضخيم القراءة
00 | clustered [index] | الفهرس المجمّع
00 | secondary index | الفهرس الثانوي
00 | covering [index] | الفهرس المغطّي
00 | slot array | مصفوفة الفتحات
00 | directory [extendible hashing] | الدليل
00 | global depth | العمق العام
00 | local depth | العمق المحلي
00 | query plan | خطة الاستعلام
00 | physical operators | المعاملات الفيزيائية
00 | access path | مسار الوصول
00 | external merge sort | الفرز الدمجي الخارجي
00 | nested-loop join | الضم بالحلقات المتداخلة
00 | block nested-loop join | الضم بالحلقات المتداخلة بالكتل
00 | index nested-loop join | الضم بالحلقات المتداخلة المفهرسة
00 | sort--merge join | الضم بالفرز والدمج
00 | hash join | الضم بالتجزئة
00 | selectivity | الانتقائية
00 | cardinality estimate | تقدير الكاردينالية
00 | equi-depth histogram | المدرّج التكراري متساوي العمق
00 | left-deep plan | خطة العمق الأيسر
00 | cost-based optimiser | المُحسِّن المستند إلى التكلفة
00 | interesting order | الترتيب المثير للاهتمام
00 | equi-width histogram | المدرّج التكراري متساوي العرض
00 | conflicting operations | العمليات المتعارضة
00 | conflict serialisability | قابلية التسلسل بالتعارض
00 | precedence graph | مخطط الأسبقية
00 | view serialisability | قابلية التسلسل بالعرض
00 | two-phase locking | القفل ثنائي المرحلة
00 | strict two-phase locking | القفل ثنائي المرحلة الصارم
00 | cascading abort | الإلغاء المتتالي
00 | recoverable schedule | الجدولة القابلة للاسترداد
00 | wait-for graph | مخطط الانتظار
00 | wait--die | الانتظار-الموت
00 | wound--wait | الجرح-الانتظار
00 | multiversion concurrency control | التحكم في التزامن متعدد الإصدارات
00 | snapshot isolation | عزل اللقطة
00 | serialisable snapshot isolation | عزل اللقطة القابل للتسلسل
00 | predicate lock | القفل بالمسند
00 | trigger | المُحفِّز
00 | write-ahead log | سجل الكتابة المسبقة
00 | log sequence number | رقم تسلسل السجل
00 | redo record | سجل الإعادة
00 | undo record | سجل التراجع
00 | checkpoint | نقطة التفتيش
00 | lock point | نقطة القفل
00 | analysis [recovery phase] | التحليل
00 | losers [transactions] | المعاملات الخاسرة
00 | redo | الإعادة
00 | undo | التراجع
00 | speed-up | التسريع
00 | efficiency [parallel] | الكفاءة
00 | data parallelism | التوازي في البيانات
00 | task parallelism | التوازي في المهام
00 | fork--join | التفريع-الدمج
00 | work [total operations] | العمل
00 | parallelism | التوازي
00 | greedy scheduler | المجدوِل الجشع
00 | work stealing | سرقة العمل
00 | parallel reduction | الاختزال المتوازي
00 | prefix sum | المجموع البادئي
00 | false sharing | المشاركة الزائفة
00 | simd | SIMD
00 | vectorisation | التجهيز المتجهي
00 | distributed system | النظام الموزّع
00 | synchronous system | النظام المتزامن
00 | asynchronous system | النظام غير المتزامن
00 | crash failure | عطل الانهيار
00 | omission failure | عطل الإغفال
00 | byzantine failure | العطل البيزنطي
00 | failure detector | كاشف الأعطال
00 | two generals problem | مسألة الجنرالين
00 | remote procedure call | الاستدعاء البعيد للإجراءات
00 | stub | الوكيل
00 | marshalling | التسلسل
00 | idempotent operation | عملية متماثلة القوة
00 | at-least-once semantics | دلالات «مرة واحدة على الأقل»
00 | at-most-once semantics | دلالات «مرة واحدة على الأكثر»
00 | happened-before relation | علاقة «حدث قبل»
00 | concurrent events | أحداث متزامنة
00 | lamport clock | ساعة لامبورت
00 | vector clock | ساعة متجهية
00 | causal delivery | تسليم سببي
00 | consistent cut | قطع متسق
00 | channel state | حالة القناة
00 | global snapshot | لقطة عامة
00 | chandy--lamport algorithm | خوارزمية تشاندي–لامبورت
00 | replication [of data] | تكرار البيانات
00 | primary--backup replication | تكرار أساسي–احتياطي
00 | state-machine replication | تكرار آلة الحالة
00 | consistency model | نموذج الاتساق
00 | causal consistency | الاتساق السببي
00 | eventual consistency | الاتساق النهائي
00 | conflict-free replicated data type | نوع بيانات مكرر خالٍ من التعارض
00 | write quorums | أنصبة الكتابة
00 | read quorums | أنصبة القراءة
00 | quorum | نصاب
00 | consensus problem | مشكلة الإجماع
00 | partial synchrony | التزامن الجزئي
00 | raft | Raft
00 | election terms | فترات الانتخاب
00 | leader election | انتخاب القائد
00 | replicated log | السجل المكرر
00 | commit index | فهرس الالتزام
00 | log matching property | خاصية مطابقة السجلات
00 | two-phase commit | الالتزام ذو المرحلتين
00 | coordinator | المنسِّق
00 | blocking protocol | بروتوكول حاجب
00 | network partition | تقسيم الشبكة
00 | kerckhoffs's principle | مبدأ كيركهوفس
00 | attack model | نموذج الهجوم
00 | perfect secrecy | السرية التامة
00 | computational security | الأمن الحسابي
00 | indistinguishability | عدم القابلية للتمييز
00 | one-time pad | لوحة الاستخدام الواحد
00 | block cipher | شيفرة الكتل
00 | round key | مفتاح الجولة
00 | aes | AES
00 | mode of operation | نمط التشغيل
00 | ecb mode | نمط ECB
00 | cbc mode | نمط CBC
00 | initialisation vector | متجه التهيئة
00 | ctr mode | نمط CTR
00 | padding oracle | أوراكل الحشو
00 | stream cipher | شيفرة التدفق
00 | keystream | تدفق المفاتيح
00 | nonce | قيمة عابرة
00 | cryptographic hash function | دالة التجزئة التشفيرية
00 | preimage resistance | مقاومة الصورة الأولية
00 | second-preimage resistance | مقاومة الصورة الأولية الثانية
00 | collision resistance | مقاومة التصادم
00 | merkle--damgård construction | بناء ميركل–دامغارد
00 | length-extension attack | هجوم تمديد الطول
00 | message authentication code | رمز مصادقة الرسالة
00 | hmac | HMAC
00 | authenticated encryption | التشفير الموثَّق
00 | aead | AEAD
00 | public-key cryptography | التشفير بالمفتاح العام
00 | diffie--hellman key exchange | تبادل مفاتيح ديفي–هيلمان
00 | discrete-logarithm problem | مسألة اللوغاريتم المتقطع
00 | man-in-the-middle attack | هجوم الرجل في المنتصف
00 | rsa | RSA
00 | textbook rsa | RSA الأساسي
00 | oaep | OAEP
00 | elliptic curve | المنحنى الإهليلجي
00 | hash-then-sign | التجزئة ثم التوقيع
00 | schnorr signature | توقيع شنور
00 | certificate chain | سلسلة الشهادات
00 | trust anchor | مرساة الثقة
00 | revocation | الإبطال
00 | forward secrecy | السرية الأمامية
00 | password hashing | تجزئة كلمات المرور
00 | key-derivation function | دالة اشتقاق المفاتيح
00 | threat model | نموذج التهديد
00 | asset | الأصل
00 | adversary | الخصم
00 | trust boundary | حد الثقة
00 | attack surface | سطح الهجوم
00 | stack smashing | تحطيم المكدس
00 | integer overflow vulnerability | ثغرة فيض الأعداد الصحيحة
00 | stack canary | كناري المكدس
00 | address-space layout randomisation | عشوائية تخطيط فضاء العناوين ASLR
00 | non-executable memory | الذاكرة غير القابلة للتنفيذ
00 | control-flow integrity | سلامة تدفق التحكم
00 | parameterised query | الاستعلام المُعامَل
00 | command injection | حقن الأوامر
00 | path traversal | اجتياز المسارات
00 | input validation | التحقق من المدخلات
00 | output encoding | ترميز المخرجات
00 | cross-site scripting | XSS
00 | cross-site request forgery | CSRF
00 | session token | رمز الجلسة
00 | access-control matrix | مصفوفة التحكم في الوصول
00 | access-control list | قائمة التحكم في الوصول
00 | capability [security] | القدرة
00 | role-based access control | التحكم في الوصول القائم على الأدوار
00 | least privilege | أقل الامتيازات
00 | privilege separation | فصل الامتيازات
00 | confused deputy | النائب المرتبك
00 | requirement | متطلب
00 | use case | حالة استخدام
00 | uml class diagram | مخطط الأصناف UML
00 | sequence diagram | مخطط التسلسل
00 | modularity | النمطية
00 | coupling | الاقتران
00 | cohesion | التماسك
00 | information hiding | إخفاء المعلومات
00 | dependency inversion | عكس التبعية
00 | design pattern | نمط التصميم
00 | strategy pattern | نمط الاستراتيجية
00 | observer pattern | نمط المراقب
00 | adapter pattern | نمط المُهايئ
00 | model--view--controller | النموذج–العرض–المتحكم
00 | integration test | اختبار التكامل
00 | test double | بديل الاختبار
00 | metamorphic testing | الاختبار الاستبدالي الماورائي
00 | shrinking | التقليص
00 | mutation testing | اختبار الطفرات
00 | mutant | طافرة
00 | mutation score | درجة الطفرات
00 | equivalent mutant | الطافرة المكافئة
00 | continuous integration | التكامل المستمر
00 | code review | مراجعة الشيفرة
00 | refactoring | إعادة الهيكلة
00 | characterisation test | اختبار التوصيف
00 | technical debt | الدين التقني
00 | homogeneous coordinates | الإحداثيات المتجانسة
00 | model transform | تحويل النموذج
00 | view transform | تحويل العرض
00 | projection matrix | مصفوفة الإسقاط
00 | perspective projection | الإسقاط المنظوري
00 | view frustum | هرم الرؤية
00 | perspective division | القسمة المنظورية
00 | rasterisation | التنقيط
00 | edge function | دالة الحافة
00 | top-left rule | قاعدة الأعلى-الأيسر
00 | depth buffer | المخزن المؤقت للعمق
00 | back-face culling | إزالة الأوجه الخلفية
00 | lambertian shading | تظليل لامبرت
00 | gouraud shading | تظليل غورو
00 | phong shading | تظليل فونغ
00 | ray tracing | تتبع الأشعة
00 | primary ray | الشعاع الأولي
00 | shadow ray | شعاع الظل
