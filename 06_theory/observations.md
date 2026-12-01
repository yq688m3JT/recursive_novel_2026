# 系统行为与可观察性

**领域**　计算机科学。词条名称与定义长期保留，是否进入正文可选。下方各组给出词条共享的使用条件、可检验现象、角色解释及作者边界。表中“参照”是阅读或对照关系，演绎与归约另见[理论关系图](relations.md)。

先声明动作标签、环境上下文、能看到的输出和实验范围。魔女能用新实验区分两套旧模型；即使二者永远不能被某接口区分，也不能据此认证两个人拥有相同的意识与历史。此区分是研究具体主体价值的前置。参考 Milner《Communication and Concurrency》、Hoare《An Axiomatic Basis for Computer Programming》、Plotkin《A Structural Approach to Operational Semantics》。

## 1　观测等价等问题


**先备或对照**　[输入输出行为](observations.md#cs-0198)。为两种内部机制设计一个能产生不同可见结果的干预。没有这种观测时保留两种解释，别借同一输出宣布同一人格。

| 实体 | 中文名 | English / 别名 | 定义、成立范围与可用结论 | 现场用法或角色误判（PROPOSED） | 参照 |
|---|---|---|---|---|---|
| <a id="cs-0195"></a>CS-0195 | 观测等价 | Observational equivalence | 在指定观察者和允许的上下文中不可区分；更换上下文可能分开。 | 两人给同样答复，增加一个受诺人旁听的条件后可能出现不同选择。 | [行为等价](observations.md#cs-0202) · [资料](#source-1) |
| <a id="cs-0196"></a>CS-0196 | 黑箱模型 | Black-box model | 只按给定输入输出来刻画系统；不能直接读取内部。 | 她能调用装置的外壳按钮，不能从按钮数量推出内部只有几个状态。 | [输入输出行为](observations.md#cs-0198) · [资料](#source-2) |
| <a id="cs-0197"></a>CS-0197 | 白箱模型 | White-box model | 显式使用内部机制或结构，仍可能缺参数或标错语义。 | 她取得电路图，仍须查传感器究竟绑到了哪一个人。 | [黑箱模型](observations.md#cs-0196) · [资料](#source-2) |
| <a id="cs-0198"></a>CS-0198 | 输入输出行为 | Input–output behavior | 可施加的输入与可记录输出之间的关系。 | 相同输入输出表能拿来替换部件，不能作为每段经历的完整记录。 | [黑箱模型](observations.md#cs-0196) · [资料](#source-1) |
| <a id="cs-0199"></a>CS-0199 | 隐状态 | Latent state | 影响演化而观察者不能直接读取的变量。 | 沉默可能由两种隐状态引起；一次沉默无法替她选出其一。 | [可观测性](observations.md#cs-0200) · [资料](#source-2) |
| <a id="cs-0200"></a>CS-0200 | 可观测性 | Observability | 系统已知时能否从有限或持续输出恢复内部状态，依模型及实验条件。 | 知道系统动力学时，连续读数能否还原内部变量取决于传感器。 | [隐状态](observations.md#cs-0199) · [资料](#source-2) |
| <a id="cs-0201"></a>CS-0201 | 可辨识性 | Identifiability | 不同参数或模型能否由可得数据区分。 | 不同参数在所有获准实验上给出同一分布时，继续拟合同样数据不能判别。 | [隐状态](observations.md#cs-0199) · [资料](#source-2) |
| <a id="cs-0202"></a>CS-0202 | 行为等价 | Behavioral equivalence | 按指定行为判据视为相同的一族关系，须给出具体判据。 | 她先说清按何种动作判等，才有理由报告两段行为相同。 | [迹等价](observations.md#cs-0203) · [资料](#source-1) |
| <a id="cs-0203"></a>CS-0203 | 迹等价 | Trace equivalence | 可产生相同的可观测执行序列集，可能忽略分支结构。 | 一次能重放相同的动作串，内部是否保留不同的可选分支仍未知。 | [双模拟](observations.md#cs-0204) · [资料](#source-1) |
| <a id="cs-0204"></a>CS-0204 | 双模拟 | Bisimulation | 两侧匹配状态均能逐步匹配对方相应动作及后继；强弱版本对内部动作处理不同。 | 可逐步匹配对方的行动及后继，不能由此把两份承诺合并。 | [迹等价](observations.md#cs-0203) · [资料](#source-1) |

## 2　抽象数据类型等问题


**先备或对照**　[程序语义](observations.md#cs-0209)。界定调用者允许看到的效果。移除在这个契约下不可见的动作，不保证外部某个主体并未受到影响。

| 实体 | 中文名 | English / 别名 | 定义、成立范围与可用结论 | 现场用法或角色误判（PROPOSED） | 参照 |
|---|---|---|---|---|---|
| <a id="cs-0205"></a>CS-0205 | 抽象数据类型 | Abstract data type | 按操作和可观测性质规定类型，可有多种内部实现。 | 登记簿换了存储结构仍可按名查询；外界可依约定检验替换结果。 | [行为契约](observations.md#cs-0207) · [资料](#source-1) |
| <a id="cs-0206"></a>CS-0206 | 接口 | Interface | 对外暴露的操作及其约定，隐藏实现不能消除资源代价。 | 她拿到读接口，没有从接口定义里取得写权。 | [抽象数据类型](observations.md#cs-0205) · [资料](#source-1) |
| <a id="cs-0207"></a>CS-0207 | 行为契约 | Behavioral contract | 以先决条件、后置条件等约束可观察行为。 | 她验证“请求成功则物已交给收件人”，还要检查“成功”的前提是否满足。 | [接口](observations.md#cs-0206) · [资料](#source-1) |
| <a id="cs-0208"></a>CS-0208 | 死代码消除 | Dead-code elimination | 在明定语义与可观察效果下移除不影响程序行为的代码。 | 若哭声不在允许的可观测效果中，它可能被错误列作可删行为。 | [程序语义](observations.md#cs-0209) · [资料](#source-1) |
| <a id="cs-0209"></a>CS-0209 | 程序语义 | Program semantics | 程序表示如何对应执行、数学对象或逻辑性质。 | 她把一段术式读成表达式，宿主可能把它当作待存储的数据。 | [操作语义](observations.md#cs-0210) · [资料](#source-3) |
| <a id="cs-0210"></a>CS-0210 | 操作语义 | Operational semantics | 用演化或求值规则给出程序行为。 | 把一步施术展开为连续的状态变化，可找到它最先失败在哪里。 | [程序语义](observations.md#cs-0209) · [资料](#source-3) |
| <a id="cs-0211"></a>CS-0211 | 指称语义 | Denotational semantics | 把表达式映射到数学语义域中的对象。 | 两段术式具有相同函数值，实际等待时间是否可忽略取决于语义域。 | [程序语义](observations.md#cs-0209) · [资料](#source-3) |
| <a id="cs-0212"></a>CS-0212 | 公理语义 | Axiomatic semantics | 用断言和推理规则说明程序满足的性质。 | 前后条件能说明药已送达，不能证明收件人同意服用。 | [形式证明](logic.md#math-0008) · [资料](#source-3) |

## 词条资料

- <a id="source-1"></a>Milner, Communication and Concurrency；Liskov 与 Zilles, Programming with Abstract Data Types；Hoare, An Axiomatic Basis for Computer Programming。
- <a id="source-2"></a>Kalman, On the General Theory of Control Systems；Ljung, System Identification: Theory for the User。
- <a id="source-3"></a>Plotkin, A Structural Approach to Operational Semantics；Scott 与 Strachey, Toward a Mathematical Semantics for Computer Languages；Hoare 论公理语义。
