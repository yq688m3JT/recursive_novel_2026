# 概率、策略与价值模型

**领域**　计算机科学。词条名称与定义长期保留，是否进入正文可选。下方各组给出词条共享的使用条件、可检验现象、角色解释及作者边界。表中“参照”是阅读或对照关系，演绎与归约另见[理论关系图](relations.md)。

先定义样本空间、状态、转移与观察方式，再决定是否有奖励和行动者。魔女把一次策略收敛误读成找到了客观善恶；改变时域或价值主体会改变排序。准确的局部后果分析是邪恶研究的条件，奖励函数的来源仍需经验和规范前提。参考 Bellman《Dynamic Programming》、Sutton 与 Barto《Reinforcement Learning》、Solomonoff《A Formal Theory of Inductive Inference》、Hutter《Universal Artificial Intelligence》。

## 1　贝叶斯推断等问题


**先备或对照**　[贝叶斯推断](decision.md#cs-0166)。列候选模型与观测协议，同一回答可能由两个机制产生。后验再高也不会纳入先验族中没有的价值主体。

| 实体 | 中文名 | English / 别名 | 定义、成立范围与可用结论 | 现场用法或角色误判（PROPOSED） | 参照 |
|---|---|---|---|---|---|
| <a id="cs-0166"></a>CS-0166 | 贝叶斯推断 | Bayesian inference | 用似然修正先验得到后验，须有非零的观测证据概率。 | 看到一次真答后提升模型权重，须核对不同候选对该观测的似然。 | [后验概率](decision.md#cs-0168) · [资料](#source-2) |
| <a id="cs-0167"></a>CS-0167 | 先验概率 | Prior probability | 看到当前证据之前对假设或参数的概率赋值。 | 她原先给“这人有意拒绝”的可能性为零，后续普通条件化也救不回它。 | [后验概率](decision.md#cs-0168) · [资料](#source-2) |
| <a id="cs-0168"></a>CS-0168 | 后验概率 | Posterior probability | 给定证据后的条件概率，候选模型以外的解释不会自动出现。 | 她以为高后验就能关闭调查；候选之外的动机仍可能存在。 | [先验概率](decision.md#cs-0167) · [资料](#source-2) |
| <a id="cs-0169"></a>CS-0169 | 最大似然估计 | Maximum likelihood estimation | 在给定模型族中选择使观察数据似然最大的参数。 | 她用历史动作拟合参数，似然最高的解释仍可能把两种人格合并。 | [贝叶斯推断](decision.md#cs-0166) · [资料](#source-2) |
| <a id="cs-0190"></a>CS-0190 | 索洛蒙诺夫归纳 | Solomonoff induction | 对可计算生成机制按程序长度进行通用混合的理想归纳，一般不可计算。 | 短程序先验偏好简短解释，理想混合不能作为她手头可执行的预测器。 | [柯尔莫哥洛夫复杂度](complexity.md#cs-0155) · [资料](#source-4) |
| <a id="cs-0191"></a>CS-0191 | AIXI | AIXI | 在通用环境混合下选择最大期望回报的理想智能模型，不能直接工程运行。 | 理想智能仍接收外给奖励，不能替她决定应否否定一种价值。 | [索洛蒙诺夫归纳](decision.md#cs-0190) · [资料](#source-4) |

## 2　马尔可夫决策过程等问题


**先备或对照**　[状态转移](automata.md#cs-0109)。写出改变行动后的分布，并记录哪些状态未被看见。能预测一个人重复行动不等于知道那个人想实现什么。

| 实体 | 中文名 | English / 别名 | 定义、成立范围与可用结论 | 现场用法或角色误判（PROPOSED） | 参照 |
|---|---|---|---|---|---|
| <a id="cs-0165"></a>CS-0165 | 马尔可夫决策过程 | Markov decision process; MDP | 由状态、动作、转移与奖励定义受控过程，决策另需回报准则。 | 她把痛觉放进状态、把施术作为动作；若记忆改变转移，就须把有关历史也纳入。 | [马尔可夫性质](decision.md#cs-0170) · [资料](#source-1) |
| <a id="cs-0170"></a>CS-0170 | 马尔可夫性质 | Markov property / 无后效性 | 给定当前状态后未来与更早历史条件独立；状态可含记忆。 | 若记录含过去的记忆，现在决定下一步仍可满足马尔可夫性。 | [马尔可夫链](decision.md#cs-0171) · [资料](#source-1) |
| <a id="cs-0171"></a>CS-0171 | 马尔可夫链 | Markov chain | 按状态转移概率演化且具马尔可夫性质的随机过程。 | 她估计门在两态间转移的概率，行动若改变概率就不能继续当作同一条链。 | [马尔可夫性质](decision.md#cs-0170) · [资料](#source-1) |
| <a id="cs-0172"></a>CS-0172 | 隐马尔可夫模型 | Hidden Markov model; HMM | 隐状态按链演化并生成观测，观测本身可有历史相关。 | 她从沉默与停手推断隐状态，两个不同隐状态可能给出同一观测。 | [隐状态](observations.md#cs-0199) · [资料](#source-1) |
| <a id="cs-0173"></a>CS-0173 | 部分可观测马尔可夫决策过程 | Partially observable MDP; POMDP | 通过含噪输出观察隐状态，可使用历史或信念状态选动作。 | 她只看到门上的灯，须依据历史维护对门闩状态的信念。 | [隐马尔可夫模型](decision.md#cs-0172) · [资料](#source-1) |
| <a id="cs-0174"></a>CS-0174 | 强化学习 | Reinforcement learning | 通过与环境交互学习优化指定回报的行为。 | 一次干预得到回报会改变下一次策略，回报来自谁的判断须单列。 | [奖励函数](decision.md#cs-0176) · [资料](#source-1) |
| <a id="cs-0175"></a>CS-0175 | 逆强化学习 | Inverse reinforcement learning | 从行为及决策模型推断可能奖励，往往有多解。 | 从守约行为反推奖励可能有许多答案，不能据拟合结果直接宣称读懂其价值。 | [奖励函数](decision.md#cs-0176) · [资料](#source-3) |
| <a id="cs-0178"></a>CS-0178 | 策略 | Policy | 把状态或观察历史映射为动作或动作分布。 | 她观察同一个人总选左门，须检查当时右门是否真的能开。 | [马尔可夫决策过程](decision.md#cs-0165) · [资料](#source-1) |
| <a id="cs-0185"></a>CS-0185 | 决策树 | Decision tree | 按可区分条件分支至决策或结果，叶子只能覆盖其定义域。 | 她的树上所有旧叶都有答案，遇到未被分类的新主体仍要重新分支。 | [策略](decision.md#cs-0178) · [资料](#source-1) |
| <a id="cs-0186"></a>CS-0186 | 可达性 | Reachability | 是否存在满足约束的轨迹到达目标；区别于必然到达。 | 有一条脱身路径，不表示所有人都能知道并选择它。 | [状态转移](automata.md#cs-0109) · [资料](#source-1) |
| <a id="cs-0187"></a>CS-0187 | 吸收态 | Absorbing state | 进入后以概率一留在该状态；不保证从所有起点到达。 | 她找到一个出不来的状态，仍要证明起点能进入那里。 | [马尔可夫链](decision.md#cs-0171) · [资料](#source-1) |
| <a id="cs-0188"></a>CS-0188 | 吸引域 | Basin of attraction | 在指定动力学下趋向给定吸引子的初态集合，随机情形须注明概率。 | 扰动初始位置后，一些轨迹离开原吸引域；不能宣称所有抵抗都会失效。 | [可达性](decision.md#cs-0186) · [资料](#source-1) |
| <a id="cs-0189"></a>CS-0189 | 策略学习 | Policy learning | 依据样本或模型调整动作选择规则。 | 她改写选择规则后，后续观察的样本也被新规则筛选过。 | [策略](decision.md#cs-0178) · [资料](#source-1) |
| <a id="cs-0192"></a>CS-0192 | 探索与利用 | Exploration and exploitation | 在收集新证据与采用当前最有利动作之间分配机会。 | 她放弃眼下有利的一步去测试模型，错过的时机就是实验代价。 | [强化学习](decision.md#cs-0174) · [资料](#source-1) |
| <a id="cs-0193"></a>CS-0193 | 逆向归纳 | Backward induction | 自有限决策树末端向前推导条件最优选择。 | 从末端向前计算前，须检查末端是否真的包含所有相关后果。 | [决策树](decision.md#cs-0185) · [资料](#source-1) |
| <a id="cs-0194"></a>CS-0194 | 遍历性 | Ergodicity | 在合适动力学、测度和可积性条件下，时间平均能代表总体平均。 | 一个角色的漫长单次经历不能无条件代表所有可能主体的分布。 | [马尔可夫链](decision.md#cs-0171) · [资料](#source-1) |

## 3　奖励函数等问题


**先备或对照**　[奖励函数](decision.md#cs-0176)。将同一段历史按有限时域、折扣或长期平均分别评价。她若只返回最后一个数，会漏掉中途真实发生的善与伤害。

| 实体 | 中文名 | English / 别名 | 定义、成立范围与可用结论 | 现场用法或角色误判（PROPOSED） | 参照 |
|---|---|---|---|---|---|
| <a id="cs-0176"></a>CS-0176 | 奖励函数 | Reward function | 给动作或转移指定即时评价，目标由建模者提供。 | 她给疼痛一个负分，主观痛觉和替别人选定的权重需分别记录。 | [价值函数](decision.md#cs-0177) · [资料](#source-1) |
| <a id="cs-0177"></a>CS-0177 | 价值函数 | Value function | 在回报准则与策略给定时表示预期累积表现。 | 一项行动的远期评价会随时域改变，不是对象自身固有属性。 | [状态价值](decision.md#cs-0179) · [资料](#source-1) |
| <a id="cs-0179"></a>CS-0179 | 状态价值 | State value | 从给定状态按指定策略继续的预期回报。 | 她对起点的估值来自后续策略；换了策略就需重新核算。 | [价值函数](decision.md#cs-0177) · [资料](#source-1) |
| <a id="cs-0180"></a>CS-0180 | 贝尔曼方程 | Bellman equation / Bellman 递推 | 将当前价值分解为即时奖励和按转移及策略平均的后继价值。 | 她把今日获益和明日损失回传，先要确保两者使用同一评价准则。 | [状态价值](decision.md#cs-0179) · [资料](#source-1) |
| <a id="cs-0181"></a>CS-0181 | 贝尔曼最优性方程 | Bellman optimality equation | 在合适的决策模型与回报条件下，以最优行动的后继价值作递推。 | 她求到局部回报最优，居民仍可能反对她选定的目标。 | [贝尔曼方程](decision.md#cs-0180) · [资料](#source-1) |
| <a id="cs-0182"></a>CS-0182 | 长期平均回报 | Long-run average reward | 长时间总奖励除以时间的极限或相应极限界，有限经历可能在平均中消失。 | 一段真实的帮助在无限平均中的贡献可趋零，这不会改写那段历史。 | [有限时域回报](decision.md#cs-0183) · [资料](#source-1) |
| <a id="cs-0183"></a>CS-0183 | 有限时域回报 | Finite-horizon return | 累计选定有限时窗内的奖励，窗外后果须另记。 | 她把观察截止点提前，后果可能转移到窗外而非消失。 | [长期平均回报](decision.md#cs-0182) · [资料](#source-1) |
| <a id="cs-0184"></a>CS-0184 | 折扣回报 | Discounted return | 按几何折扣加权未来奖励；有界奖励与折扣小于一可保证和收敛。 | 她调小折扣后更偏向眼前的结果，这反映的是准则变化。 | [贝尔曼方程](decision.md#cs-0180) · [资料](#source-1) |

## 词条资料

- <a id="source-1"></a>Bellman, Dynamic Programming；Sutton 与 Barto, Reinforcement Learning 第 2–4 章；Rabiner 的 HMM 教程；Åström 关于不完全状态观测的控制论文。遍历条件另参 Walters, An Introduction to Ergodic Theory。
- <a id="source-2"></a>Bayes 与 Price, An Essay Towards Solving a Problem in the Doctrine of Chances；Fisher, On the Mathematical Foundations of Theoretical Statistics。
- <a id="source-3"></a>Ng 与 Russell, Algorithms for Inverse Reinforcement Learning。
- <a id="source-4"></a>Solomonoff, A Formal Theory of Inductive Inference；Hutter, Universal Artificial Intelligence。
