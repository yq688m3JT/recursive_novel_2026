# 集合、序与表达框架

**领域**　数学与逻辑。词条名称与定义长期保留，是否进入正文可选。下方各组给出词条共享的使用条件、可检验现象、角色解释及作者边界。表中“参照”是阅读或对照关系，演绎与归约另见[理论关系图](relations.md)。

先固定对象域、语言与等价关系；写收敛还需指定拓扑、序或度量。魔女会把难以分类当成“比集合更大”；无限实例本身可在集合论内表达。此组是研究正义规范统一、邪恶认识域扩展的候选工具，正式结构 OPEN。参考 Cantor《Über eine elementare Frage der Mannigfaltigkeitslehre》、Russell《Mathematical Logic as Based on the Theory of Types》、Gödel《The Consistency of the Axiom of Choice…》、Cohen《The Independence of the Continuum Hypothesis》。

## 1　集合等问题


**先备或对照**　[集合](foundations.md#math-0047)。指定域、等价关系或次序再比较。即使都无限也可能有不同结构；计数不能证明正义统一或邪恶开放。

| 实体 | 中文名 | English / 别名 | 定义、成立范围与可用结论 | 现场用法或角色误判（PROPOSED） | 参照 |
|---|---|---|---|---|---|
| <a id="math-0047"></a>MATH-0047 | 集合 | Set | 以成员关系确定其外延的对象，合法构造受所用公理限制。 | 她把全部已知伤害列成集合，尚未遇到的价值主体未必在其域中。 | [幂集](foundations.md#math-0053) · [资料](#source-1) |
| <a id="math-0048"></a>MATH-0048 | 基数 | Cardinal number | 用双射等价衡量集合大小。 | 两组行为都有可数多个实例，不说明它们具有相同规范结构。 | [集合](foundations.md#math-0047) · [资料](#source-1) |
| <a id="math-0049"></a>MATH-0049 | 序数 | Ordinal number | 表示良序的序型，可有相同基数而序型不同。 | 两段相同基数的历史可以有不同先后结构。 | [偏序](foundations.md#math-0067) · [资料](#source-1) |
| <a id="math-0050"></a>MATH-0050 | 可数无限 | Countably infinite | 与自然数集存在双射。 | 她能给旧病例逐一编号，没有据此保证每一种价值都进入病例库。 | [基数](foundations.md#math-0048) · [资料](#source-1) |
| <a id="math-0051"></a>MATH-0051 | 不可数无限 | Uncountable infinity | 无限且不存在由自然数对全体元素的枚举。 | 连续参数可能给出不可数多个模型，仍不自动提供任何神谕。 | [可数无限](foundations.md#math-0050) · [资料](#source-1) |
| <a id="math-0052"></a>MATH-0052 | 康托尔对角线论证 | Cantor’s diagonal argument | 针对假设枚举构造与每项在对应位置不同的对象。 | 给出号称列尽所有无限二进串的表，可构造逐位与对角线相异的串。 | [幂集](foundations.md#math-0053) · [资料](#source-1) |
| <a id="math-0053"></a>MATH-0053 | 幂集 | Power set | 由给定集合全部子集组成的集合，其基数严格更大。 | 所有旧价值的子集能表达组合，但不自动容纳新的价值类型。 | [康托尔对角线论证](foundations.md#math-0052) · [资料](#source-1) |
| <a id="math-0054"></a>MATH-0054 | 罗素悖论 | Russell’s paradox | 无约束概括下，“不属于自身的集合”组成的总集会产生矛盾。 | 写“包含所有不包含自身的集合”之前要看所用概括原则允许什么。 | [类型论](foundations.md#math-0055) · [资料](#source-1) |
| <a id="math-0067"></a>MATH-0067 | 偏序 | Partial order | 满足自反、反对称、传递的关系，允许不可比较项。 | 两套评价有些改进彼此不可比较，可先用偏序而非强制打总分。 | [上界与上确界](foundations.md#math-0068) · [资料](#source-1) |
| <a id="math-0068"></a>MATH-0068 | 上界与上确界 | Upper bound and supremum | 上界大于等于各元素，上确界是最小上界，未必存在于给定域。 | 她找到一个同时覆盖两种表示的模型，还须检验它是否最小上界。 | [偏序](foundations.md#math-0067) · [资料](#source-1) |
| <a id="math-0069"></a>MATH-0069 | 序列与收敛 | Sequence and convergence | 序列有指标次序；收敛须指定拓扑、距离或其他趋近结构。 | 若依距离谈趋近同一正义形式，必须说明两个实例之间怎样量距。 | [极限](foundations.md#math-0071) · [资料](#source-1) |
| <a id="math-0070"></a>MATH-0070 | 闭包 | Closure | 在指定运算下闭合的最小扩张，或拓扑中含原集的最小闭集。 | 封闭于原有操作只保证这些操作的结果已含入，不能保证涵盖未来的新操作。 | [集合](foundations.md#math-0047) · [资料](#source-1) |
| <a id="math-0071"></a>MATH-0071 | 极限 | Limit | 依指定结构定义趋近的目标，不能由“越来越复杂”直接推出。 | 若新模型推翻旧判断，先验证有无合适的趋近关系再谈极限。 | [序列与收敛](foundations.md#math-0069) · [资料](#source-1) |
| <a id="math-0072"></a>MATH-0072 | 真类与集合的区分 | Proper class versus set | 在相应类论或元语言下，真类不能作为集合处理；例为全体序数。 | 实例无穷不能证明构成真类，是否能成集取决于所用体系及构造。 | [集合](foundations.md#math-0047) · [资料](#source-1) |

## 2　类型论等问题


**先备或对照**　[形式系统](logic.md#math-0001)。明示形式语言、模型和翻译保持什么。能解释另一理论不会给观察者增加一条通信渠道。

| 实体 | 中文名 | English / 别名 | 定义、成立范围与可用结论 | 现场用法或角色误判（PROPOSED） | 参照 |
|---|---|---|---|---|---|
| <a id="math-0055"></a>MATH-0055 | 类型论 | Type theory | 以类型规则约束表达式与构造，不同系统允许的依赖不同。 | 她新增合法类型后能表述以前的错误，却也可能继续漏掉一种主体。 | [分支类型论](foundations.md#math-0056) · [资料](#source-2) |
| <a id="math-0056"></a>MATH-0056 | 分支类型论 | Ramified type theory | 除类型外引入阶以限制某些非直谓定义。 | 阻止定义无条件量化包含其自身的全体，不是禁止人物反思。 | [类型论](foundations.md#math-0055) · [资料](#source-2) |
| <a id="math-0057"></a>MATH-0057 | 一阶逻辑 | First-order logic | 量词作用于个体，谓词与函数符号由语言指定。 | 量词可在集合论模型的全部个体上取值，不要求宇宙只有一层。 | [一阶集合论](foundations.md#math-0059) · [资料](#source-2) |
| <a id="math-0058"></a>MATH-0058 | 高阶逻辑 | Higher-order logic | 允许对谓词或函数等量化，语义选择会改变性质。 | 换成高阶量词要明确标准或 Henkin 语义，不能把“高阶”直接当成能量。 | [一阶逻辑](foundations.md#math-0057) · [资料](#source-2) |
| <a id="math-0059"></a>MATH-0059 | 一阶集合论 | First-order set theory | 在一阶语言中以成员关系和公理研究集合，可表达超限结构。 | 普通一阶语言中的集合可以编码模型、证明和超限序列。 | [一阶逻辑](foundations.md#math-0057) · [资料](#source-2) |
| <a id="math-0060"></a>MATH-0060 | ZFC 公理体系 | Zermelo–Fraenkel set theory with Choice | 常用的一阶集合论公理体系，含选择公理。 | 她能在 ZFC 中描述一棵树，不能证明宇宙已经被这组公理穷尽。 | [一阶集合论](foundations.md#math-0059) · [资料](#source-3) |
| <a id="math-0061"></a>MATH-0061 | 模型论 | Model theory | 研究形式语言、理论与满足它们的结构之间的关系。 | 同一公理系统可能有不同模型；符合公理尚未唯一指认这个世界。 | [一阶逻辑](foundations.md#math-0057) · [资料](#source-2) |
| <a id="math-0062"></a>MATH-0062 | 证明论 | Proof theory | 把形式推导本身作为研究对象。 | 她检查的是推导文本，受伤者的经历不能由文本长度恢复。 | [形式证明](logic.md#math-0008) · [资料](#source-2) |
| <a id="math-0063"></a>MATH-0063 | 形式系统之间的解释关系 | Interpretability | 以受约束翻译在另一个理论内表示并验证某理论的公理与推导。 | 若要把旧理论译入新理论，须检查译后的公理与推导，而非只换名字。 | [形式系统](logic.md#math-0001) · [资料](#source-2) |
| <a id="math-0064"></a>MATH-0064 | 相对一致性 | Relative consistency | 由一个理论的一致性推出另一个一致性，须说明元理论。 | “若旧理论一致，新理论也一致”不是对二者无条件的担保。 | [一致性](logic.md#math-0003) · [资料](#source-3) |
| <a id="math-0065"></a>MATH-0065 | 超限递归 | Transfinite recursion | 沿良序用前序阶段的数据定义后续对象。 | 构造极限阶段前，须说明此前整段历史如何决定下一对象。 | [序数](foundations.md#math-0049) · [资料](#source-3) |
| <a id="math-0066"></a>MATH-0066 | 公理独立性 | Independence | 给定理论既不能证明也不能反驳某个句子。 | 搜索暂时找不到证明与证明独立是两种不同的研究结果。 | [可证明性](logic.md#math-0005) · [资料](#source-3) |

## 词条资料

- <a id="source-1"></a>Cantor 的 1891 年对角线论证；Halmos, Naive Set Theory；Kelley, General Topology。
- <a id="source-2"></a>Russell, Mathematical Logic as Based on the Theory of Types；Tarski, On the Concept of Logical Consequence；Enderton, A Mathematical Introduction to Logic。
- <a id="source-3"></a>Gödel 关于选择公理与广义连续统假设的相对一致性专著；Cohen, The Independence of the Continuum Hypothesis；Jech, Set Theory。
