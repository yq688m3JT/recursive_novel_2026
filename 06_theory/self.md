# 自引用、递归与自举

**领域**　计算机科学。词条名称与定义长期保留，是否进入正文可选。下方各组给出词条共享的使用条件、可检验现象、角色解释及作者边界。表中“参照”是阅读或对照关系，演绎与归约另见[理论关系图](relations.md)。

先约定程序编号、解释语义及可用存储。魔王可把程序当数据，魔女能让策略表含有自身指向；两者都不能由自指证明价值或创造超图灵能力。参考 Kleene《Introduction to Metamathematics》、von Neumann《Theory of Self-Reproducing Automata》、Rogers《Theory of Recursive Functions and Effective Computability》。

## 1　自引用等问题


**先备或对照**　[指令与数据](compiler.md#cs-0103)。检查程序指向的是源文本、编号还是语义。能把自己输出或改写，不证明理解自身目标。

| 实体 | 中文名 | English / 别名 | 定义、成立范围与可用结论 | 现场用法或角色误判（PROPOSED） | 参照 |
|---|---|---|---|---|---|
| <a id="cs-0127"></a>CS-0127 | 自引用 | Self-reference | 表达式、程序或结构借表示指向自身。 | 她把自己的记录编号写入记录，地址正确不代表写全了自己。 | [Kleene 递归定理](self.md#cs-0134) · [资料](#source-1) |
| <a id="cs-0133"></a>CS-0133 | 不动点 | Fixed point | 映射作用后对象不变；程序的行为不动点不要求源码逐字相同。 | 两段策略的代码不同，却可能计算相同部分函数。 | [Kleene 递归定理](self.md#cs-0134) · [资料](#source-1) |
| <a id="cs-0134"></a>CS-0134 | Kleene 递归定理 | Kleene’s recursion theorem / 递归定理、克莱尼递归定理 | 对可接受编号及全可计算的程序变换 f，有指标 e 使 e 与 f(e) 计算同一部分函数。别名：递归定理、克莱尼递归定理。 | 她构造能含自身编号的策略，递归定理没有说明她必须采用这一策略。 | [不动点](self.md#cs-0133) · [资料](#source-1) |
| <a id="cs-0135"></a>CS-0135 | Quine | Quine | 不靠读取自身源文件等外部输入而输出自身源码的程序；不是自知定理。 | 法术打印完整源码，旁人据此仍无法知道施术者为什么写它。 | [自引用](self.md#cs-0127) · [资料](#source-1) |
| <a id="cs-0139"></a>CS-0139 | 自修改代码 | Self-modifying code | 运行过程改写以后会执行的表示，仍受同一计算模型约束。 | 脚本改掉下一条指令，仍然是在原宿主的可执行集合内运行。 | [指令与数据](compiler.md#cs-0103) · [资料](#source-3) |
| <a id="cs-0140"></a>CS-0140 | 元循环解释器 | Metacircular evaluator | 以被解释语言或紧密相关语言实现其求值器，须有宿主执行。 | 她拿自己的语言写解释器，需要某处先执行这个解释器。 | [自解释程序](self.md#cs-0141) · [资料](#source-3) |
| <a id="cs-0141"></a>CS-0141 | 自解释程序 | Self-interpreter | 用语言本身解释该语言的程序表示。 | 工具能解释自身语法，不意味它能判定自身一切输入的运行结果。 | [解释器](compiler.md#cs-0086) · [资料](#source-3) |
| <a id="cs-0143"></a>CS-0143 | 反射机制 | Reflection in programming | 执行中检查或调整自身表示与行为，权限由运行时定义。 | 引擎列出可见方法，只列出此权限下暴露的那一部分。 | [自引用](self.md#cs-0127) · [资料](#source-3) |

## 2　递归函数等问题


**先备或对照**　[可计算函数](automata.md#cs-0123)。问构造在什么域上有定义、是否终止、与谁在什么输入上不同。嵌套得再深也不会自动得到神谕。

| 实体 | 中文名 | English / 别名 | 定义、成立范围与可用结论 | 现场用法或角色误判（PROPOSED） | 参照 |
|---|---|---|---|---|---|
| <a id="cs-0128"></a>CS-0128 | 递归函数 | Recursive function | 数理逻辑中以递归等有效构造得到的函数；须注明全或部分。 | 她用递归关系定义较大输入的值，需说清是否对所有所需输入有值。 | [可计算函数](automata.md#cs-0123) · [资料](#source-1) |
| <a id="cs-0129"></a>CS-0129 | 原始递归函数 | Primitive recursive function | 由初始函数经合成和原始递归生成，均为全函数。 | 按自然数逐级迭代可保证终止，却不能表达一切全可计算函数。 | [递归函数](self.md#cs-0128) · [资料](#source-1) |
| <a id="cs-0130"></a>CS-0130 | 一般递归函数 | General recursive function | 在相应递归刻画中加入无界搜索，须区分部分与全的一般递归函数。 | 扩展搜索可能永远找不到见证，不能再沿用原始递归的终止保证。 | [原始递归函数](self.md#cs-0129) · [资料](#source-1) |
| <a id="cs-0131"></a>CS-0131 | 递归调用栈 | Recursive call stack | 一次次尚未返回的递归调用所占的帧；优化会改变实际占用。 | 她等待一千层调用逐级返回，实际内存取决于后端是否保留每一帧。 | [调用栈](control.md#cs-0029) · [资料](#source-1) |
| <a id="cs-0132"></a>CS-0132 | 递归深度 | Recursion depth | 一条活动调用链的嵌套层数；与宿主层数和计算阶分别计数。 | 当前栈深可以测量，不能由这个数反推出宇宙的宿主层号。 | [递归调用栈](self.md#cs-0131) · [资料](#source-1) |
| <a id="cs-0142"></a>CS-0142 | 对角化 | Diagonalization | 令构造对象在其枚举的对应位置与各项不同，用于不可枚举或不可判定论证。 | 她按第 n 个对象的第 n 位取反，必须先给出枚举和比较的确切含义。 | [对角线论证](logic.md#math-0012) · [资料](#source-1) |

## 3　自复制自动机等问题


**先备或对照**　[状态转移](automata.md#cs-0109)。区分建造说明、复制说明的载体和可用环境。复制成功后仍须辨别承诺随哪一个个体延续。

| 实体 | 中文名 | English / 别名 | 定义、成立范围与可用结论 | 现场用法或角色误判（PROPOSED） | 参照 |
|---|---|---|---|---|---|
| <a id="cs-0136"></a>CS-0136 | 自复制自动机 | Self-reproducing automaton | 在指定环境规则与原料下生成自身结构的副本。 | 副本可依环境原料组装，不能据此确定原主体已随复制延续。 | [冯·诺依曼自复制自动机](self.md#cs-0137) · [资料](#source-2) |
| <a id="cs-0137"></a>CS-0137 | 冯·诺依曼自复制自动机 | Von Neumann self-reproducing automaton | 区分可执行建造描述、复制描述与控制器的构造模型。 | 建造时把说明当指令，繁殖时把同一说明当待复制的数据。 | [自复制自动机](self.md#cs-0136) · [资料](#source-2) |
| <a id="cs-0138"></a>CS-0138 | 细胞自动机 | Cellular automaton | 格点按局部邻域规则更新，是否通用取决于规则。 | 她改动一格观察局部传播，规则简单不意味着所有长程行为都有捷径。 | [状态转移](automata.md#cs-0109) · [资料](#source-2) |

## 词条资料

- <a id="source-1"></a>Kleene, Introduction to Metamathematics；Rogers, Theory of Recursive Functions and Effective Computability。栈帧与尾位置另查 SICP。
- <a id="source-2"></a>von Neumann, Theory of Self-Reproducing Automata。
- <a id="source-3"></a>SICP 第 4、5 章；Smith, Reflection and Semantics in a Procedural Language。
