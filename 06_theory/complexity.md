# 复杂性、算法信息与学习极限

**领域**　计算机科学。词条名称与定义长期保留，是否进入正文可选。下方各组给出词条共享的使用条件、可检验现象、角色解释及作者边界。表中“参照”是阅读或对照关系，演绎与归约另见[理论关系图](relations.md)。

先指定输入编码、机器、规模与资源计量。锈环预测一个有界实例或魔女发现一段短生成程序，不是一般判定器或普适压缩器。与恶的认识仅是有限观察成本及表示损失的联系。参考 Cook《The Complexity of Theorem-Proving Procedures》、Radó《On Non-Computable Functions》、Kolmogorov《Three Approaches to the Quantitative Definition of Information》、Rissanen《Modeling by Shortest Data Description》。

## 1　时间复杂度等问题


**先备或对照**　[图灵机](automata.md#cs-0118)。先固定机器和输入长度，记录时间或空间中哪项不足。BB 的单个巨大值不能升级成随 n 统一求值的装置。

| 实体 | 中文名 | English / 别名 | 定义、成立范围与可用结论 | 现场用法或角色误判（PROPOSED） | 参照 |
|---|---|---|---|---|---|
| <a id="cs-0144"></a>CS-0144 | 时间复杂度 | Time complexity | 以输入规模衡量算法时间，须指明最坏、平均或其他口径。 | 锈环预报必须在门关闭前送到，渐近更快也可能赶不上小实例的期限。 | [渐近复杂度](complexity.md#cs-0146) · [资料](#source-1) |
| <a id="cs-0145"></a>CS-0145 | 空间复杂度 | Space complexity | 输入规模给定时所用工作存储的增长。 | 她有时间重算却放不下中间记录，改进内存与改进时间是两种方案。 | [渐近复杂度](complexity.md#cs-0146) · [资料](#source-1) |
| <a id="cs-0146"></a>CS-0146 | 渐近复杂度 | Asymptotic complexity | 研究规模趋大时的增长规律，不直接给一次部署时长。 | 她以增长率挑算法，真实载体与常数仍要在现场核算。 | [时间复杂度](complexity.md#cs-0144) · [资料](#source-1) |
| <a id="cs-0147"></a>CS-0147 | 多项式时间 | Polynomial time | 运行时间由输入长度的某个固定次数多项式界定。 | 多项式过程也可能耗尽当前预算，尤其在输入编码很长时。 | [时间复杂度](complexity.md#cs-0144) · [资料](#source-1) |
| <a id="cs-0148"></a>CS-0148 | 指数时间 | Exponential time | 运行时间随输入长度呈指数尺度，精确上界须指明。 | 指数增长只说明随规模的趋势，小规模特例仍可迅速解出。 | [多项式时间](complexity.md#cs-0147) · [资料](#source-1) |
| <a id="cs-0149"></a>CS-0149 | P | Polynomial time class | 确定性图灵机多项式时间可判定的语言。 | 先把任务写成判定问题，查是否存在随编码长度多项式的确定性算法。 | [多项式时间](complexity.md#cs-0147) · [资料](#source-1) |
| <a id="cs-0150"></a>CS-0150 | NP | Nondeterministic polynomial time | 是实例具有多项式长度证据并可在多项式时间验证的判定问题类。 | 能很快核验一份见证不表示已经知道怎样很快找到它。 | [P](complexity.md#cs-0149) · [资料](#source-1) |
| <a id="cs-0151"></a>CS-0151 | NP 完全性 | NP-completeness | 属于 NP 且在标准多项式多一归约下对 NP 困难。 | 若只对几个困难样例取得成功，不能宣布掌握 NP 完全类的通用捷径。 | [NP 困难性](complexity.md#cs-0152) · [资料](#source-1) |
| <a id="cs-0152"></a>CS-0152 | NP 困难性 | NP-hardness | 所有 NP 问题可按指定多项式归约转到它，不要求它属于 NP。 | 她把任意 NP 问题归约到某任务，这仍不保证目标解能多项式核验。 | [NP 完全性](complexity.md#cs-0151) · [资料](#source-1) |
| <a id="cs-0153"></a>CS-0153 | 算法下界 | Algorithmic lower bound | 证明给定模型中解决问题的所有算法至少需要某量资源。 | 某次方案失败只约束该方案，不能充当对所有算法的下界证明。 | [时间复杂度](complexity.md#cs-0144) · [资料](#source-1) |
| <a id="cs-0154"></a>CS-0154 | 计算不可约性 | Computational irreducibility | 对给定过程缺乏通用预测捷径的主张，须限定过程与任务；局部输出仍可能容易。 | 宿主可能不得不模拟很久才得到特定细节，仍能准确预报某些不变量。 | [算法下界](complexity.md#cs-0153) · [资料](#source-2) |
| <a id="cs-0158"></a>CS-0158 | Busy Beaver 函数 | Busy Beaver function / 忙碌海狸、BB(50000) | 取给定规模会停机机器的最大产出或步数。须固定版本；随规模的函数不可计算。 | 她持有五万个工作状态这一固定口径的能力标志，不会自动取得下一种规模的答案。 | [停机问题](logic.md#math-0011) · [资料](#source-3) |

## 2　柯尔莫哥洛夫复杂度等问题


**先备或对照**　[数据编码](storage.md#cs-0034)。写明数据生成源和表示方式。样本像随机噪声可能因为缺了密钥或模型，不是已证明不可计算。

| 实体 | 中文名 | English / 别名 | 定义、成立范围与可用结论 | 现场用法或角色误判（PROPOSED） | 参照 |
|---|---|---|---|---|---|
| <a id="cs-0155"></a>CS-0155 | 柯尔莫哥洛夫复杂度 | Kolmogorov complexity | 固定通用描述机下输出对象的最短程序长度，一般不可计算。 | 她用很短一段程序重放整串输出，不能因此声称已经找到最短程序。 | [算法信息论](complexity.md#cs-0156) · [资料](#source-3) |
| <a id="cs-0156"></a>CS-0156 | 算法信息论 | Algorithmic information theory | 以有效描述和程序长度研究单个对象的信息与随机性。 | 一个对象的最短描述与整批样本的分布熵回答不同问题。 | [柯尔莫哥洛夫复杂度](complexity.md#cs-0155) · [资料](#source-3) |
| <a id="cs-0157"></a>CS-0157 | 最小描述长度 | Minimum description length; MDL | 比较模型编码加上模型下数据编码的总长，依赖编码族。 | 她选压缩总长最小的解释，改码本后模型排序可能改变。 | [柯尔莫哥洛夫复杂度](complexity.md#cs-0155) · [资料](#source-3) |
| <a id="cs-0159"></a>CS-0159 | 伪随机数生成器 | Pseudorandom generator; PRNG | 以短种子扩展成较长序列；密码学版本须对限定区分器不可区分。 | 锈环的输出对某观察者像噪声；知道种子的人却可能重现它。 | [随机性与不可计算性之间的区别](complexity.md#cs-0160) · [资料](#source-4) |
| <a id="cs-0160"></a>CS-0160 | 随机性与不可计算性之间的区别 | Randomness versus uncomputability | 随机变量、有限样本与算法随机无限序列有不同定义；噪声不给出指定集合的正确答案。 | 抛掷一次测量产生不可预期的一位，不会按需给出停机集的一位。 | [可计算枚举集合](degrees.md#math-0029) · [资料](#source-3) |
| <a id="cs-0162"></a>CS-0162 | KL 散度 | Kullback–Leibler divergence | 在 P 下取对数似然比 log(P/Q) 的期望，可无限大且不对称。 | 同一分布变动换个比较方向得到不同值；不能把散度直接当空间距离。 | [贝叶斯推断](decision.md#cs-0166) · [资料](#source-5) |
| <a id="cs-0163"></a>CS-0163 | 最大熵原理 | Maximum entropy principle | 在满足已知约束的分布中选择熵最大者，所选约束决定结果。 | 她知道平均能量后取最大熵模型，漏掉真实约束仍会选错分布。 | [信息熵](physics.md#phys-0003) · [资料](#source-5) |
| <a id="cs-0164"></a>CS-0164 | 模拟退火 | Simulated annealing | 依温度日程允许暂时接受劣解的随机优化，有限时间不保证全局最优。 | 偶尔接受更差候选能走出局部陷阱，一段有限搜索不能保证已经最优。 | [策略](decision.md#cs-0178) · [资料](#source-5) |

## 3　逆向图灵测试等问题


**先备或对照**　[输入输出行为](observations.md#cs-0198)。保存辨别者可以提出的问题及其成功率。通过指定交互不能推出观察者与被观察者都没有意识。

| 实体 | 中文名 | English / 别名 | 定义、成立范围与可用结论 | 现场用法或角色误判（PROPOSED） | 参照 |
|---|---|---|---|---|---|
| <a id="cs-0161"></a>CS-0161 | 逆向图灵测试 | Reverse Turing test / 反向图灵测试 | 交换辨别者与被辨别者的角色，结果依赖测试任务与观察者。 | 她冒充另一个施术者通过测试，只证明测试者这一次没区分出来。 | [输入输出行为](observations.md#cs-0198) · [资料](#source-4) |

## 词条资料

- <a id="source-1"></a>Cook, The Complexity of Theorem-Proving Procedures；Arora 与 Barak, Computational Complexity: A Modern Approach。
- <a id="source-2"></a>Wolfram, A New Kind of Science，第 12 章；下界主张须给定过程与计算任务。
- <a id="source-3"></a>Kolmogorov, Three Approaches to the Quantitative Definition of Information；Rissanen, Modeling by Shortest Data Description；Radó, On Non-Computable Functions。
- <a id="source-4"></a>Blum 与 Micali, How to Generate Cryptographically Strong Sequences of Pseudorandom Bits；Turing, Computing Machinery and Intelligence，反向辨别是旧稿变体。
- <a id="source-5"></a>Kullback 与 Leibler, On Information and Sufficiency；Jaynes, Information Theory and Statistical Mechanics；Kirkpatrick 等, Optimization by Simulated Annealing。
