# 编译、翻译与生命周期

**领域**　计算机科学。词条名称与定义长期保留，是否进入正文可选。下方各组给出词条共享的使用条件、可检验现象、角色解释及作者边界。表中“参照”是阅读或对照关系，演绎与归约另见[理论关系图](relations.md)。

先给出语言、目标机、绑定与操作语义。参考 Aho 等《Compilers: Principles, Techniques, and Tools》、Abelson 与 Sussman《Structure and Interpretation of Computer Programs》。魔女确信后端接受的描述已说尽对象；新世界可能连原字段都没有。新形式能扩大可操作域，不能给出所有价值的翻译。

## 1　编译器等问题


**先备或对照**　[形式语言](automata.md#cs-0107)。让同一源句经过两种后端，记下最先不同的中间结果。魔女可能只看编译通过，漏查执行者与目标绑定。

| 实体 | 中文名 | English / 别名 | 定义、成立范围与可用结论 | 现场用法或角色误判（PROPOSED） | 参照 |
|---|---|---|---|---|---|
| <a id="cs-0078"></a>CS-0078 | 编译器 | Compiler | 在保持指定语义的前提下将源程序翻译成目标表示。 | 她自己写的编译器不能把未定义的目标语言翻译出来。 | [代码生成](compiler.md#cs-0089) · [资料](#source-1) |
| <a id="cs-0079"></a>CS-0079 | 词法分析 | Lexical analysis | 把字符流切分成记号，错误分词可能令名字变成两个输入。 | 符号串中人名含分隔符，分词就可能先于施法发生歧义。 | [语法分析](compiler.md#cs-0080) · [资料](#source-1) |
| <a id="cs-0080"></a>CS-0080 | 语法分析 | Parsing | 按文法从记号构造结构；句法通过不说明实际有对象。 | 两种合法的括号结构指向不同动作，须检查实际解析结果。 | [抽象语法树](compiler.md#cs-0081) · [资料](#source-1) |
| <a id="cs-0081"></a>CS-0081 | 抽象语法树 | Abstract syntax tree | 保留运算和操作数结构，略去部分表面标点。 | 她把“移动门后的人”解析成移动门，树形结构比术式名字更能说明错误。 | [语法分析](compiler.md#cs-0080) · [资料](#source-1) |
| <a id="cs-0082"></a>CS-0082 | 中间表示 | Intermediate representation | 供分析和后端共享的程序表示；未编码的性质在变换中可能丢失。 | 一旦中间表示只保留坐标，后端就不能还原原本想找的人。 | [代码生成](compiler.md#cs-0089) · [资料](#source-1) |
| <a id="cs-0086"></a>CS-0086 | 解释器 | Interpreter / 解释执行 | 依语言规则直接求值或执行表示；与编译可组合。 | 一个世界当场求值，换宿主后同一串字符可能不再是术式。 | [编译器](compiler.md#cs-0078) · [资料](#source-1) |
| <a id="cs-0087"></a>CS-0087 | 即时编译 | Just-in-time compilation | 运行中将代码翻译成目标形式，首次执行有额外时耗。 | 常用术式第二次更快，不能把首次的编译时间全算作敌方行动。 | [静态编译](compiler.md#cs-0088) · [资料](#source-1) |
| <a id="cs-0088"></a>CS-0088 | 静态编译 | Ahead-of-time compilation | 运行前生成目标代码，跨宿主可能需要重新生成。 | 她提前编好移动术，宿主升级后原指令需要重新映射。 | [即时编译](compiler.md#cs-0087) · [资料](#source-1) |
| <a id="cs-0089"></a>CS-0089 | 代码生成 | Code generation | 把中间操作映射为目标指令；需要支持该操作的后端。 | 后端只支持推动整块物体，源代码写“移动一人”可能无对应指令。 | [中间表示](compiler.md#cs-0082) · [资料](#source-1) |
| <a id="cs-0090"></a>CS-0090 | 自举编译器 | Bootstrapping compiler | 用自身语言逐步构建可编译自己的编译器，须有种子实现。 | 她先用简陋种子编出下一版，自举没有凭空生成语言起点。 | [自举](archive_terms.md#cs-0267) · [资料](#source-1) |
| <a id="cs-0091"></a>CS-0091 | 反编译 | Decompilation | 从低层表示重建较高层结构，原命名与意图可能已丢失。 | 她还原了一段分支，却不可能只靠机器码找回变量原名。 | [中间表示](compiler.md#cs-0082) · [资料](#source-1) |
| <a id="cs-0092"></a>CS-0092 | 抽象泄漏 | Leaky abstraction | 底层细节影响按上层抽象观察到的行为。 | 她原以为传送总是瞬时，后来在不同载体上测到不同延迟。 | [接口](observations.md#cs-0206) · [资料](#source-1) |

## 2　静态类型等问题


**先备或对照**　[数据类型](values.md#cs-0001)。声明协议版本、绑定时机与可接受的类型。通过检查仍可能使用旧版本给出的坐标。

| 实体 | 中文名 | English / 别名 | 定义、成立范围与可用结论 | 现场用法或角色误判（PROPOSED） | 参照 |
|---|---|---|---|---|---|
| <a id="cs-0083"></a>CS-0083 | 静态类型 | Static typing | 执行前检查表达式允许的类型关系。 | 她在施法前拒绝以人名作距离，却还可能传进错误单位的数字。 | [类型检查](compiler.md#cs-0085) · [资料](#source-1) |
| <a id="cs-0084"></a>CS-0084 | 动态类型 | Dynamic typing / 动态解释的类型约束 | 在运行中依值的实际类型检查操作能否执行。 | 异常只在那个特殊目标实际出现时发生；前几次运行不能排除它。 | [类型检查](compiler.md#cs-0085) · [资料](#source-1) |
| <a id="cs-0085"></a>CS-0085 | 类型检查 | Type checking | 判定程序是否满足所用类型规则；并不验证行动动机。 | 类型正确的目标仍可能是另一个同名者。 | [数据类型](values.md#cs-0001) · [资料](#source-1) |
| <a id="cs-0093"></a>CS-0093 | 动态链接 | Dynamic linking | 运行或加载时绑定外部实现；更换接口版本会改变调用。 | 相同术名在新宿主被绑定到另一实现，须查实际链接目标。 | [接口协议](compiler.md#cs-0100) · [资料](#source-2) |
| <a id="cs-0100"></a>CS-0100 | 接口协议 | Interface protocol | 约定请求、表示、次序与应答；相同词形可有不同协议。 | 有收发格式还须有时序约定，否则有效答复也可能被当成迟到。 | [行为契约](observations.md#cs-0207) · [资料](#source-2) |
| <a id="cs-0101"></a>CS-0101 | 模块化 | Modularity | 把系统划成有边界与契约的组件，替换实现须维护约定。 | 她替换翻译模块，旧接口外泄的细节可能仍被调用者依赖。 | [接口协议](compiler.md#cs-0100) · [资料](#source-2) |

## 3　状态快照等问题


**先备或对照**　[状态快照](compiler.md#cs-0094)。只恢复保存范围内的状态，再询问一位边界外的见证人。她会以为已经回到原先一刻，对方却记得这次重启。

| 实体 | 中文名 | English / 别名 | 定义、成立范围与可用结论 | 现场用法或角色误判（PROPOSED） | 参照 |
|---|---|---|---|---|---|
| <a id="cs-0094"></a>CS-0094 | 状态快照 | State snapshot | 某时刻对指定边界内状态的记录；外部主体不会随之自动复原。 | 她保存快照时漏了已送出的消息，恢复后对方仍拿着它。 | [检查点](compiler.md#cs-0095) · [资料](#source-2) |
| <a id="cs-0095"></a>CS-0095 | 检查点 | Checkpoint | 可用于恢复或继续执行的保存点，须有一致性条件。 | 恢复点须覆盖正在共同写入的双方，否则账本的两侧会不一致。 | [状态快照](compiler.md#cs-0094) · [资料](#source-2) |
| <a id="cs-0096"></a>CS-0096 | 回滚 | Rollback | 恢复到先前记录的状态，仍需处理外部已产生的效果。 | 她回滚一次请求，知情者仍记得那次许诺。 | [检查点](compiler.md#cs-0095) · [资料](#source-2) |
| <a id="cs-0097"></a>CS-0097 | 持久化 | Persistence | 使数据跨执行周期保留；持续存在不等于永远可读。 | 结束进程后仍找得到记录，不保证下个世界读得懂编码。 | [状态快照](compiler.md#cs-0094) · [资料](#source-2) |
| <a id="cs-0098"></a>CS-0098 | 垃圾回收 | Garbage collection | 按可达性等规则回收存储，不衡量对象对他人的意义。 | 她回收“不可达”对象，外界是否仍在等那个人不在可达图内。 | [引用计数](compiler.md#cs-0099) · [资料](#source-3) |
| <a id="cs-0099"></a>CS-0099 | 引用计数 | Reference counting | 统计持有引用的数量；环可使无外部可达对象仍计数非零。 | 内部互相引用的两个孤立对象不会自动计数为零。 | [引用](values.md#cs-0013) · [资料](#source-3) |
| <a id="cs-0106"></a>CS-0106 | 优雅终止 | Graceful termination | 执行者在退出前完成必要交接与清理；仅作觉者行为的角色类比。 | 她称觉者的放下为正常退出，仍要看他之后怎样行动。 | [进程](process.md#cs-0048) · [资料](#source-2) |

## 4　存储程序架构等问题


**先备或对照**　[指令与数据](compiler.md#cs-0103)。改变供给指令的带宽，观察吞吐是否随之改变。数据可以被解释为指令，但并非所有人都有权替换解释器。

| 实体 | 中文名 | English / 别名 | 定义、成立范围与可用结论 | 现场用法或角色误判（PROPOSED） | 参照 |
|---|---|---|---|---|---|
| <a id="cs-0102"></a>CS-0102 | 存储程序架构 | Stored-program architecture | 指令可作为存储内容被处理，取指方式由机器约定。 | 魔王将可读取的下一步操作放进记忆，才有机会写出可改的术式。 | [指令与数据](compiler.md#cs-0103) · [资料](#source-1) |
| <a id="cs-0103"></a>CS-0103 | 指令与数据 | Instructions and data / 代码与数据同源 | 同一比特串可依解释上下文成为命令或数据，亦称代码与数据同源。 | 同一记号被抄在登记表或交给执行器，会产生不同效果。 | [存储程序架构](compiler.md#cs-0102) · [资料](#source-1) |
| <a id="cs-0104"></a>CS-0104 | 冯·诺依曼瓶颈 | Von Neumann bottleneck | 处理与存储之间传输限制性能，算力充足也可能等待数据。 | 处理器已空闲而术式仍卡在取数，增加算术单元无助于这次等待。 | [存储程序架构](compiler.md#cs-0102) · [资料](#source-1) |
| <a id="cs-0105"></a>CS-0105 | 存算一体 | Computing in memory / 非冯·诺依曼存算一体 | 在存储附近或其内部计算，减少传输；非冯·诺依曼并不等于超图灵。 | 她在记录所在处完成局部处理，不能因此获得远处记录的访问权。 | [冯·诺依曼瓶颈](compiler.md#cs-0104) · [资料](#source-1) |

## 词条资料

- <a id="source-1"></a>Aho 等, Compilers: Principles, Techniques, and Tools；Harper, Practical Foundations for Programming Languages；von Neumann, First Draft of a Report on the EDVAC。
- <a id="source-2"></a>Levine, Linkers and Loaders；Gray 与 Reuter, Transaction Processing: Concepts and Techniques。分别查链接、日志及恢复。
- <a id="source-3"></a>McCarthy, Recursive Functions of Symbolic Expressions and Their Computation by Machine；Collins, A Method for Overlapping and Erasure of Lists。
