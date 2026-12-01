# 形式语言与机器

**领域**　计算机科学。词条名称与定义长期保留，是否进入正文可选。下方各组给出词条共享的使用条件、可检验现象、角色解释及作者边界。表中“参照”是阅读或对照关系，演绎与归约另见[理论关系图](relations.md)。

先固定字母表、输入编码、存储与接受条件。魔王可重做本地状态实验；短记录既符合有限自动机，也可能来自更强系统。可描述行为是证据，不解决他心与价值。参考 Chomsky《Three Models for the Description of Language》、Turing《On Computable Numbers》、Sipser《Introduction to the Theory of Computation》。

## 1　形式语言等问题


**先备或对照**　[状态转移](automata.md#cs-0109)。比较机器的状态、可用栈或带及接受条件。有限串上的一致无法证明两个识别器接受完全相同的语言。

| 实体 | 中文名 | English / 别名 | 定义、成立范围与可用结论 | 现场用法或角色误判（PROPOSED） | 参照 |
|---|---|---|---|---|---|
| <a id="cs-0107"></a>CS-0107 | 形式语言 | Formal language | 给定字母表上有限字符串的集合；接受哪些串须先约定。 | 魔王要先界定本地哪些符号串能被施术器接受，再谈它认识哪种语言。 | [正则语言](automata.md#cs-0113) · [资料](#source-1) |
| <a id="cs-0108"></a>CS-0108 | 有限状态机 | Finite-state machine; FSM / FSM | 有限状态与按输入定义的转移构成机器；不必是语言识别器。 | 他只见居民重复三步；再出现一个新输入，原状态表仍可能要扩充。 | [状态转移](automata.md#cs-0109) · [资料](#source-1) |
| <a id="cs-0109"></a>CS-0109 | 状态转移 | State transition / 状态转移关系 | 从当前状态经动作或输入到允许后继的关系。 | 他在记录中把相同手势分成两种后继，先检查是否省略了输入。 | [有限状态机](automata.md#cs-0108) · [资料](#source-1) |
| <a id="cs-0110"></a>CS-0110 | 确定性有限自动机 | Deterministic finite automaton; DFA | 每一状态和输入符号有唯一后继，依终态接受字符串。 | 对于同状态同符号若有两个不同后继，他需改状态定义或放弃确定性。 | [非确定性有限自动机](automata.md#cs-0111) · [资料](#source-1) |
| <a id="cs-0111"></a>CS-0111 | 非确定性有限自动机 | Nondeterministic finite automaton; NFA | 允许多个后继，存在一条接受路径即可；语言能力与 DFA 相等。 | 多条允许路径中有一条能接受，不表示现实装置会把所有路径都走一遍。 | [确定性有限自动机](automata.md#cs-0110) · [资料](#source-1) |
| <a id="cs-0112"></a>CS-0112 | 下推自动机 | Pushdown automaton; PDA | 有限控制配一栈；非确定版本恰识别上下文无关语言。 | 层层括号的咒语能用栈配对；一旦要同时长期比较两段记录，单栈未必够用。 | [栈](storage.md#cs-0037) · [资料](#source-1) |
| <a id="cs-0113"></a>CS-0113 | 正则语言 | Regular language | 可由有限自动机识别的语言。 | 他写出识别固定符号模式的小工具，不应声称能识别任意嵌套。 | [确定性有限自动机](automata.md#cs-0110) · [资料](#source-1) |
| <a id="cs-0114"></a>CS-0114 | 上下文无关语言 | Context-free language | 可由上下文无关文法生成，可表达某些无界嵌套。 | 巢状咒句有合法括号，人物所指是否存在仍需语义检查。 | [下推自动机](automata.md#cs-0112) · [资料](#source-1) |
| <a id="cs-0115"></a>CS-0115 | 上下文有关语言 | Context-sensitive language | 由上下文有关文法生成，对应非确定线性有界自动机；空串约定另计。 | 规则允许根据邻近符号决定改写，所用存储界与识别器类型须一并交代。 | [乔姆斯基层级](automata.md#cs-0117) · [资料](#source-1) |
| <a id="cs-0116"></a>CS-0116 | 递归可枚举语言 | Recursively enumerable language | 成员可被图灵机最终接受，非成员不保证停机。 | 对有效术式的搜索最终找到见证，等待太久不等于输入非法。 | [可识别性](automata.md#cs-0126) · [资料](#source-1) |
| <a id="cs-0117"></a>CS-0117 | 乔姆斯基层级 | Chomsky hierarchy | 在相应文法限制下区分正则、上下文无关、上下文有关、可枚举语言。 | 魔王比较的是语言生成或识别能力，不能据此给施法者人格排等级。 | [形式语言](automata.md#cs-0107) · [资料](#source-1) |

## 2　图灵机等问题


**先备或对照**　[图灵机](automata.md#cs-0118)。给出输入编码和无界扩展假设。她让本地器件模拟一台机器，只能据预算报告跑到哪一步。

| 实体 | 中文名 | English / 别名 | 定义、成立范围与可用结论 | 现场用法或角色误判（PROPOSED） | 参照 |
|---|---|---|---|---|---|
| <a id="cs-0118"></a>CS-0118 | 图灵机 | Turing machine | 有限控制、读写头与可无界扩展纸带构成的理想计算模型。 | 墙面标记近似纸带，真实墙面有限；只有扩展约定可支持理想模型。 | [通用图灵机](automata.md#cs-0119) · [资料](#source-2) |
| <a id="cs-0119"></a>CS-0119 | 通用图灵机 | Universal Turing machine | 输入机器编码与数据后模拟该机的计算。 | 他用一种脚本运行另一种脚本，还得给出指令编码和解释方式。 | [图灵机](automata.md#cs-0118) · [资料](#source-2) |
| <a id="cs-0120"></a>CS-0120 | 图灵完备性 | Turing completeness | 在理想无界资源下可模拟通用计算；具体有限装置须说明扩展方式。 | 她能模拟通用计算，仍会在自己一生的预算内算不完一个具体问题。 | [通用图灵机](automata.md#cs-0119) · [资料](#source-2) |
| <a id="cs-0121"></a>CS-0121 | 丘奇—图灵论题 | Church–Turing thesis | 有效可计算函数由图灵可计算性刻画；不是关于一切可能物理定律的已证定理。 | 有效计算的刻画不负责禁止作者另设非普通信息源。 | [可计算函数](automata.md#cs-0123) · [资料](#source-2) |
| <a id="cs-0122"></a>CS-0122 | λ 演算 | Lambda calculus | 以变量、抽象和应用及其归约表达计算。 | 她用函数应用表达同一法术，表达法变化本身不会提高计算阶。 | [可计算函数](automata.md#cs-0123) · [资料](#source-2) |
| <a id="cs-0123"></a>CS-0123 | 可计算函数 | Computable function | 存在统一有效过程，在声明定义域上给出函数值；全函数须对每个输入终止。 | 可重复给每个合法坐标算出结果与只做成三次传送不同。 | [图灵机](automata.md#cs-0118) · [资料](#source-2) |
| <a id="cs-0124"></a>CS-0124 | 部分可计算函数 | Partial computable function | 定义域内停机给值，域外可不终止。 | 一段译码只对某类名字返回，永不返回的输入不能被当作收到“否”。 | [可计算函数](automata.md#cs-0123) · [资料](#source-2) |
| <a id="cs-0125"></a>CS-0125 | 可判定性 | Decidability | 存在对每个合法输入都终止并正确给出是非的算法。 | 她若提出总能判定的检查器，任何合法输入都必须在有限步给出正确结论。 | [停机问题](logic.md#math-0011) · [资料](#source-2) |
| <a id="cs-0126"></a>CS-0126 | 可识别性 | Recognizability | 存在接受全部且仅接受成员的程序，非成员可永远不返回。 | 她列出找到的合法对象，不能把尚未列到的对象直接删为无效。 | [可判定性](automata.md#cs-0125) · [资料](#source-2) |

## 词条资料

- <a id="source-1"></a>Chomsky, Three Models for the Description of Language；Hopcroft、Motwani、Ullman, Introduction to Automata Theory, Languages, and Computation。
- <a id="source-2"></a>Turing, On Computable Numbers；Church, An Unsolvable Problem of Elementary Number Theory；Sipser, Introduction to the Theory of Computation。
