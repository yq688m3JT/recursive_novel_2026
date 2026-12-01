# 可判定、可证与可定义

**领域**　数学与逻辑。词条名称与定义长期保留，是否进入正文可选。下方各组给出词条共享的使用条件、可检验现象、角色解释及作者边界。表中“参照”是阅读或对照关系，演绎与归约另见[理论关系图](relations.md)。

先说明语言、编码、推理规则和问题类。魔女可能把一次沉默称为不可判定；作者要分别检查信息缺失、时间耗尽、独立性与不存在统一算法。完备性的类比支撑核心方向，但无从替小说证明哲学归约。参考 Gödel《Über formal unentscheidbare Sätze…》、Tarski《The Concept of Truth in Formalized Languages》、Rice《Classes of Recursively Enumerable Sets and Their Decision Problems》。

## 1　形式系统等问题


**先备或对照**　[形式证明](logic.md#math-0008)。逐项登记语言、公理、推理与语义模型。魔女找不到证明不等于命题独立；自洽的角色解释也可能指错现实对象。

| 实体 | 中文名 | English / 别名 | 定义、成立范围与可用结论 | 现场用法或角色误判（PROPOSED） | 参照 |
|---|---|---|---|---|---|
| <a id="math-0001"></a>MATH-0001 | 形式系统 | Formal system | 用形式语言、公理和推理规则产生证明。 | 她若换掉一项推理规则，先前的“可证”就需重新核对。 | [公理系统](logic.md#math-0002) · [资料](#source-1) |
| <a id="math-0002"></a>MATH-0002 | 公理系统 | Axiom system | 给定语言中选定的公理及背景推理机制。 | 她把所有居民追求存续写作公理，得到的是假定它成立时的推论。 | [形式证明](logic.md#math-0008) · [资料](#source-1) |
| <a id="math-0003"></a>MATH-0003 | 一致性 | Consistency | 在经典系统中不存在命题与其否定皆可导出的情况。 | 一套从未遇到反例的规范也许自洽，却仍可能漏掉一类主体。 | [公理系统](logic.md#math-0002) · [资料](#source-1) |
| <a id="math-0004"></a>MATH-0004 | 完备性 | Completeness | 理论的句法完备指每个闭句或其否定可证；逻辑的语义完备指语义有效者均可证。 | 她把模型内每题均有答案与逻辑演算对语义的完备混用，须分开。 | [可证明性](logic.md#math-0005) · [资料](#source-1) |
| <a id="math-0005"></a>MATH-0005 | 可证明性 | Provability | 在指定系统内存在有限形式推导，与模型中为真分别考察。 | 找不到证明也可能只是没有足够时间搜索。 | [形式证明](logic.md#math-0008) · [资料](#source-1) |
| <a id="math-0006"></a>MATH-0006 | 真理谓词 | Truth predicate | 用于表达某语言句子为真的谓词，语言层级与语义须明确。 | “这句为真”需要说明真理判断的语言所在层，不能随意内嵌。 | [对象语言与元语言](logic.md#math-0007) · [资料](#source-2) |
| <a id="math-0007"></a>MATH-0007 | 对象语言与元语言 | Object language and metalanguage | 被描述的语言与用于谈论其表达式或真值的语言。 | 她在后台谈术式是否有效，本地术式语言未必能谈自己的全部语义。 | [真理谓词](logic.md#math-0006) · [资料](#source-2) |
| <a id="math-0008"></a>MATH-0008 | 形式证明 | Formal proof | 从公理按规则得到结论的有限推导。 | 逐步复核推导能查有没有用错规则，无法替当事者生成缺失经历。 | [形式系统](logic.md#math-0001) · [资料](#source-1) |
| <a id="math-0009"></a>MATH-0009 | 构造性证明 | Constructive proof | 对存在性主张给出可构造对象或相应有效内容，逻辑体系须说明。 | 若主张存在能译出该标签的程序，需交出构造或有效见证而非只有口号。 | [构造性见证](logic.md#math-0010) · [资料](#source-3) |
| <a id="math-0010"></a>MATH-0010 | 构造性见证 | Constructive witness | 满足指定性质的对象；单一事件只能见证声明过的存在断言。 | 导师之死可以见证一个选择和代价，不能见证所有人都会如此选择。 | [构造性证明](logic.md#math-0009) · [资料](#source-3) |
| <a id="math-0014"></a>MATH-0014 | 哥德尔第一不完备定理 | First incompleteness theorem | 一致、可有效公理化且足以表达算术的理论不可能句法完备（采用 Rosser 加强）。 | 她未能证明某句话，得先问当前理论是否一致、有效且能表达足够算术。 | [一致性](logic.md#math-0003) · [资料](#source-1) |
| <a id="math-0015"></a>MATH-0015 | 哥德尔第二不完备定理 | Second incompleteness theorem | 满足标准推导条件的足够强一致有效算术理论，不能证明其通常表达的自身一致性。 | 一次自检报告“未发现矛盾”，不能当作系统对自身一致性的通用证明。 | [哥德尔第一不完备定理](logic.md#math-0014) · [资料](#source-1) |
| <a id="math-0016"></a>MATH-0016 | 塔斯基真理不可定义定理 | Tarski’s undefinability theorem | 标准算术的全部真句不能在同一算术语言内由一个算术谓词定义。 | 元语言可谈对象语言的真，不代表同一层内已有完整的算术真理谓词。 | [真理谓词](logic.md#math-0006) · [资料](#source-2) |

## 2　停机问题等问题


**先备或对照**　[可判定性](automata.md#cs-0125)。区别一个已运行实例和所有程序组成的问题族。一次三分钟内未回答，只建立这一期限里的失败。

| 实体 | 中文名 | English / 别名 | 定义、成立范围与可用结论 | 现场用法或角色误判（PROPOSED） | 参照 |
|---|---|---|---|---|---|
| <a id="math-0011"></a>MATH-0011 | 停机问题 | Halting problem / 通用停机问题 | 给定程序及输入，问是否终止；通用停机问题没有统一判定算法，可计算枚举完备。 | 观察到一个法术已经终止，是一个实例，无法据此打造普适预言机。 | [可判定性](automata.md#cs-0125) · [资料](#source-4) |
| <a id="math-0012"></a>MATH-0012 | 对角线论证 | Diagonal argument | 假定有统一预测器后构造在自身编码上与预测冲突的程序；不是一次有限对局。 | 把预测公布给会反向选择的对象，须检查是否满足严格对角构造的量词。 | [对角化](self.md#cs-0142) · [资料](#source-4) |
| <a id="math-0013"></a>MATH-0013 | 莱斯定理 | Rice’s theorem | 部分可计算函数的任何非平凡外延性质，其程序指标集不可判定；不涉及灵魂是否存在。 | 她读不到“灵魂”字段，莱斯定理不提供不存在灵魂的证据。 | [部分可计算函数](automata.md#cs-0124) · [资料](#source-4) |

## 3　多一归约等问题


**先备或对照**　[多一归约](logic.md#math-0017)。明示问题类、变换、还原答案的办法及保留的信息。比较难度不能靠将两个问题都叫“终极”。

| 实体 | 中文名 | English / 别名 | 定义、成立范围与可用结论 | 现场用法或角色误判（PROPOSED） | 参照 |
|---|---|---|---|---|---|
| <a id="math-0017"></a>MATH-0017 | 多一归约 | Many-one reduction | 存在全可计算 f，使 x 属于 A 当且仅当 f(x) 属于 B。 | 把一项判断翻译成一次是非查询，必须保留两个方向的答案对应。 | [困难性](logic.md#math-0018) · [资料](#source-4) |
| <a id="math-0018"></a>MATH-0018 | 困难性 | Hardness | 固定归约和问题类后，类中每个问题均可归约至目标。 | 要称某问题够难，得先说哪些原问题能用哪种变换交给它。 | [完备问题](logic.md#math-0019) · [资料](#source-4) |
| <a id="math-0019"></a>MATH-0019 | 完备问题 | Complete problem | 目标既属于指定类，又在指定归约下对该类困难。 | 只证明困难性还不够，须说明目标自身也属于所说问题类。 | [困难性](logic.md#math-0018) · [资料](#source-4) |
| <a id="math-0020"></a>MATH-0020 | 可计算枚举集的完备性 | c.e. completeness | 一个可枚举集在如可计算多一归约下承载所有可枚举集的成员问题。 | 停机集能承担各可枚举集的成员询问，仍不能判定自己的相对停机问题。 | [可计算枚举集合](degrees.md#math-0029) · [资料](#source-4) |

## 词条资料

- <a id="source-1"></a>Gödel 1931 年不完备性论文；Rosser, Extensions of Some Theorems of Gödel and Church。
- <a id="source-2"></a>Tarski, The Concept of Truth in Formalized Languages。
- <a id="source-3"></a>Bishop, Foundations of Constructive Analysis，存在主张的构造内容。
- <a id="source-4"></a>Turing, On Computable Numbers；Rice, Classes of Recursively Enumerable Sets and Their Decision Problems；Rogers 的可计算性专著。
