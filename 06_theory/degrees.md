# 相对计算与跳跃

**领域**　数学与逻辑。词条名称与定义长期保留，是否进入正文可选。下方各组给出词条共享的使用条件、可检验现象、角色解释及作者边界。表中“参照”是阅读或对照关系，演绎与归约另见[理论关系图](relations.md)。

输入取自然数或等价的有效编码。先说明可统一调用的集合及归约，分别核算实际时间、带宽和未知编码。魔女可能把高阶响应看成最高权限；新的度至多使特定原问题可问。绝对邪恶的哲学完备性与这里的困难性仅结构相似。参考 Post《Recursively Enumerable Sets of Positive Integers and Their Decision Problems》、Sacks《On the Degrees Less Than 0′》、Lerman《A Framework for Priority Arguments》、Sacks《Higher Recursion Theory》。

## 1　图灵归约等问题


**先备或对照**　[神谕图灵机](degrees.md#math-0022)。注明可统一询问的集合与组合协议。她得到两个答案仍未必会把新问题归约到这两个接口。

| 实体 | 中文名 | English / 别名 | 定义、成立范围与可用结论 | 现场用法或角色误判（PROPOSED） | 参照 |
|---|---|---|---|---|---|
| <a id="math-0021"></a>MATH-0021 | 图灵归约 | Turing reducibility | A ≤T B 指带 B 神谕的机器能统一决定 A 的成员关系。 | 她要用旧神谕判断新问题，须给出读得懂且能执行的翻译步骤。 | [神谕图灵机](degrees.md#math-0022) · [资料](#source-1) |
| <a id="math-0022"></a>MATH-0022 | 神谕图灵机 | Oracle Turing machine | 可向指定集合询问成员关系的图灵机，神谕作为已给资源。 | 能统一问集合 A 的成员关系，与手握 A 的十个答案不同。 | [图灵机](automata.md#cs-0118) · [资料](#source-1) |
| <a id="math-0023"></a>MATH-0023 | 相对可计算性 | Relative computability | 相对于特定神谕所能计算的函数或判定的集合。 | 她说“能算”时要指出相对哪一个可调用的信息源。 | [神谕图灵机](degrees.md#math-0022) · [资料](#source-1) |
| <a id="math-0024"></a>MATH-0024 | 图灵等价 | Turing equivalence | A 与 B 互相图灵可归约。 | 两种编码可互算仍有巨大时间差，紧急场景不能互换预算。 | [图灵归约](degrees.md#math-0021) · [资料](#source-1) |
| <a id="math-0025"></a>MATH-0025 | 图灵度 | Turing degree / 计算阶（作品接口口径） | 集合按相互可归约形成的等价类。 | 一个界面可有多个物理实现，度只评价其能统一判定的问题。 | [图灵等价](degrees.md#math-0024) · [资料](#source-1) |
| <a id="math-0026"></a>MATH-0026 | 图灵度偏序 | Turing degrees as a partial order | 归约在等价类上诱导的序，不要求任意两度可比。 | 某两种能力无法排列先后，不必在能力表里强分上下。 | [图灵度](degrees.md#math-0025) · [资料](#source-1) |
| <a id="math-0027"></a>MATH-0027 | 不可比较图灵度 | Incomparable Turing degrees | 两者任何一方都不能计算另一方。 | 锈环拥有 A 的查询却不能代替指针回答任意 C 问题，反向也一样。 | [图灵度偏序](degrees.md#math-0026) · [资料](#source-1) |
| <a id="math-0028"></a>MATH-0028 | 图灵度的并 | Join of Turing degrees | 由两集合有效直和的度给出，是两度的最小共同上界。 | 必须能在同一计算中访问两列；单在桌上放着两个载体不够。 | [有效直和](degrees.md#math-0040) · [资料](#source-1) |
| <a id="math-0034"></a>MATH-0034 | 中间图灵度 | Intermediate Turing degree | 此处特指严格介于 0 与 0′ 之间的度；不能任选两个就拼成 0′。 | 原始 P 的度低于停机度，某些可问问题依然超出普通算法。 | [图灵度](degrees.md#math-0025) · [资料](#source-1) |
| <a id="math-0035"></a>MATH-0035 | 图灵跳跃 | Turing jump | 把度 a 映到相对该度的停机问题的度 a′，严格更高。 | 从 a 到 a′ 需要新的相对停机信息；两套旧接口互改不提供它。 | [相对停机问题](degrees.md#math-0036) · [资料](#source-1) |
| <a id="math-0036"></a>MATH-0036 | 相对停机问题 | Relativized halting problem | 给定带 A 神谕的机器与输入，问是否停机，所得集合度为 a′。 | 她试图用原神谕预测所有带该神谕的程序，会遇到新层的停机问题。 | [神谕图灵机](degrees.md#math-0022) · [资料](#source-1) |
| <a id="math-0039"></a>MATH-0039 | 0′、0″、0‴ | Finite jumps of zero | 从可计算度逐次取相对停机度；零撇不解决零双撇。 | 每多一撇改变的是相对可判问题，光速和带宽没有因此改变。 | [图灵跳跃](degrees.md#math-0035) · [资料](#source-1) |
| <a id="math-0040"></a>MATH-0040 | 有效直和 | Effective join | 用可计算配对把带编号集合的成员信息放入可分别查询的列中。 | 保留列编号才能从合并结果还原两份信息，混在一起不保证可分。 | [图灵归约](degrees.md#math-0021) · [资料](#source-1) |
| <a id="math-0041"></a>MATH-0041 | ω 跳跃 | Omega jump | 将普通度的各有限跳跃作有效直和，统一编码所有有限列。 | 逐个有限跳跃可用与同一接口按编号询问任意有限跳跃有区别。 | [有效直和](degrees.md#math-0040) · [资料](#source-3) |
| <a id="math-0042"></a>MATH-0042 | 超限图灵跳跃 | Transfinite Turing jump | 沿有效序数记号在后继取跳跃、极限依基本序列合并；须说明构造。 | 到极限阶段须给出合列办法，不能只说此前已经升级很多次。 | [递归序数](degrees.md#math-0043) · [资料](#source-3) |

## 2　可计算枚举集合等问题


**先备或对照**　[可计算枚举集合](degrees.md#math-0029)。在同一表示下区分可枚举、可判定和度。特定分裂能恢复原度，换一对任意集合不保证成立。

| 实体 | 中文名 | English / 别名 | 定义、成立范围与可用结论 | 现场用法或角色误判（PROPOSED） | 参照 |
|---|---|---|---|---|---|
| <a id="math-0029"></a>MATH-0029 | 可计算枚举集合 | Computably enumerable set; c.e. set | 有算法枚举其所有成员，不保证能判定非成员。 | 某对象终于被列出来可作成员见证，迟迟未列出不能作非成员证据。 | [可识别性](automata.md#cs-0126) · [资料](#source-1) |
| <a id="math-0030"></a>MATH-0030 | Post 问题 | Post’s problem | 是否存在严格介于可计算度和停机度之间的可枚举度？ | 寻找中间能力要指定可枚举度，不能简单把计算延迟取平均。 | [中间图灵度](degrees.md#math-0034) · [资料](#source-1) |
| <a id="math-0031"></a>MATH-0031 | 优先方法 | Priority method | 按优先次序协调可能相互干扰的构造要求并控制损伤。 | 一项构造满足高优先要求后可能破坏低优先要求，需论证最终安定。 | [Friedberg—Muchnik 定理](degrees.md#math-0032) · [资料](#source-2) |
| <a id="math-0032"></a>MATH-0032 | Friedberg—Muchnik 定理 | Friedberg–Muchnik theorem | 存在两个不可比较的可计算枚举度，因而存在中间可枚举度。 | 知道存在不可比的中间度，不意味着已读出这具载体是哪一种度。 | [优先方法](degrees.md#math-0031) · [资料](#source-2) |
| <a id="math-0033"></a>MATH-0033 | Sacks 分裂定理 | Sacks splitting theorem | 任一不可计算可枚举集可分为两个不交可枚举部分，其度均严格低于原度；两部的并恢复原度。 | 她要选停机集的特定分裂；任选两组困难问答，不能保证并恰好为 0′。 | [可计算枚举集合](degrees.md#math-0029) · [资料](#source-2) |

## 3　算术层级等问题


**先备或对照**　[序数](foundations.md#math-0049)。说明量词层级或序数记号，再谈迭代范围。她把记号写得更长，没有取得额外物理信息源。

| 实体 | 中文名 | English / 别名 | 定义、成立范围与可用结论 | 现场用法或角色误判（PROPOSED） | 参照 |
|---|---|---|---|---|---|
| <a id="math-0037"></a>MATH-0037 | 算术层级 | Arithmetical hierarchy | 按算术公式中无界数变量量词交替等因素分类可定义关系。 | 她写“今后始终如此”时，须追查其谓词是否可判定、量词究竟有几层。 | [Σₙ 与 Πₙ](degrees.md#math-0038) · [资料](#source-1) |
| <a id="math-0038"></a>MATH-0038 | Σₙ 与 Πₙ | Sigma and Pi classes | 在算术层级中依前束量词首块与交替分层；补集交换相应两类。 | 交换存在与全称量词可能改变层级，不能把所有“无限未来”都交给一撇。 | [算术层级](degrees.md#math-0037) · [资料](#source-1) |
| <a id="math-0043"></a>MATH-0043 | 递归序数 | Computable ordinal | 某可计算良序所表示的序数。 | 序数有可计算良序表示时，才进入相应有效递归讨论。 | [Kleene 的序数记号系统](degrees.md#math-0046) · [资料](#source-3) |
| <a id="math-0044"></a>MATH-0044 | Church—Kleene 序数 ω₁^CK | Church–Kleene ordinal | 所有可计算序数的上确界，自身不是可计算序数。 | 能给每个已选记号取后继，不等于能提供这条界限本身的可计算良序。 | [递归序数](degrees.md#math-0043) · [资料](#source-3) |
| <a id="math-0045"></a>MATH-0045 | 超算术层级 | Hyperarithmetical hierarchy | 沿可计算序数迭代有效运算所得的层级，超算术集合等价于轻脸 Δ¹₁。 | 超算术对象仍然有明确的数学研究框架，不是宇宙本质已经脱离数学的证据。 | [超限图灵跳跃](degrees.md#math-0042) · [资料](#source-3) |
| <a id="math-0046"></a>MATH-0046 | Kleene 的序数记号系统 | Kleene’s O | 为可计算序数提供有效构造记号的系统；判断任意自然数是否为合法记号并非普通可判定。 | 她写下一个像记号的整数，需要合法性条件才能沿它做递归。 | [递归序数](degrees.md#math-0043) · [资料](#source-3) |

## 词条资料

- <a id="source-1"></a>Turing, Systems of Logic Based on Ordinals；Post, Recursively Enumerable Sets of Positive Integers and Their Decision Problems；Rogers 的可计算性专著。
- <a id="source-2"></a>Friedberg 关于不可比可枚举度的论文；Lerman, A Framework for Priority Arguments，§4.3 的 Sacks 分裂定理。
- <a id="source-3"></a>Kleene, On Notation for Ordinal Numbers；Sacks, Higher Recursion Theory。
