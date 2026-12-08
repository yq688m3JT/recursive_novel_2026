# 博弈、共识与信任

**领域**　计算机科学。词条名称与定义长期保留，是否进入正文可选。下方各组给出词条共享的使用条件、可检验现象、角色解释及作者边界。表中“参照”是阅读或对照关系，演绎与归约另见[理论关系图](relations.md)。

先说明参与者、行动集、信息、收益和故障假设。两人可以因为兑现承诺的成本而改选同盟；魔女会把遵守协议当作同意其正当性。此处解释行动约束，不替当事者给伦理授权。参考 von Neumann《Zur Theorie der Gesellschaftsspiele》、Nash《Equilibrium Points in N-Person Games》、Arrow《Social Choice and Individual Values》、Fischer–Lynch–Paterson《Impossibility of Distributed Consensus with One Faulty Process》。

## 1　博弈论等问题


**先备或对照**　[策略](decision.md#cs-0178)。列出各方能选的动作、所知信息、收益与偏离成本。成功逼迫对手改选，不能证明他认同这项安排。

| 实体 | 中文名 | English / 别名 | 定义、成立范围与可用结论 | 现场用法或角色误判（PROPOSED） | 参照 |
|---|---|---|---|---|---|
| <a id="cs-0213"></a>CS-0213 | 博弈论 | Game theory | 研究多个行动者的选择如何相互影响收益。 | 她想知道白噪为何拒绝交易，须先弄清它保护的是哪一方的收益。 | [纳什均衡](games.md#cs-0217) · [资料](#source-1) |
| <a id="cs-0214"></a>CS-0214 | 零和博弈 | Zero-sum game | 各参与者收益和恒为零，收益约定须先明确。 | 她按一方所得等于另一方所失估计对手，漏掉了两者共同保护的记录。 | [极小极大定理](games.md#cs-0216) · [资料](#source-1) |
| <a id="cs-0215"></a>CS-0215 | 非零和博弈 | Non-zero-sum game | 允许某些结果使多方同获益或同受损。 | 合作能让双方都保留历史，仍需解决哪一方有权开放读取。 | [纳什均衡](games.md#cs-0217) · [资料](#source-1) |
| <a id="cs-0216"></a>CS-0216 | 极小极大定理 | Minimax theorem | 有限双人零和博弈允许混合策略时双方极小极大值相等；宿主改规则即换了博弈。 | 魔王算出保证收益后，宿主改写胜利条件，原表中的保证不再适用。 | [混合策略](games.md#cs-0218) · [资料](#source-1) |
| <a id="cs-0217"></a>CS-0217 | 纳什均衡 | Nash equilibrium | 给定其他人策略时无人能靠单方偏离改善收益；不保证公平。 | 任何一人单独改选都无利可图，仍可能两人都不喜欢结果。 | [博弈论](games.md#cs-0213) · [资料](#source-1) |
| <a id="cs-0218"></a>CS-0218 | 混合策略 | Mixed strategy | 在纯策略上的概率分布。 | 她故意随机选路，须区分自己掷签和根本不知对方打算走哪边。 | [博弈论](games.md#cs-0213) · [资料](#source-1) |
| <a id="cs-0219"></a>CS-0219 | 不完全信息博弈 | Game of incomplete information | 有些角色的类型或收益结构不为他人所知。 | 白噪知道自己的保护对象，指针只能在不同类型之间试探。 | [信息不对称](games.md#cs-0220) · [资料](#source-1) |
| <a id="cs-0220"></a>CS-0220 | 信息不对称 | Information asymmetry | 不同主体持有的相关信息不同。 | 研究者看得到总负载，魔女知道日志是伪造的；双方掌握不同信息。 | [不完全信息博弈](games.md#cs-0219) · [资料](#source-1) |
| <a id="cs-0221"></a>CS-0221 | 机制设计 | Mechanism design | 为给定目标设计规则，同时考虑个体的激励与私有信息。 | 她改奖惩让表决结果稳定，稳定不等于赞成是真心的。 | [纳什均衡](games.md#cs-0217) · [资料](#source-2) |
| <a id="cs-0222"></a>CS-0222 | 社会选择理论 | Social choice theory | 研究个体偏好如何聚合为集体选择。 | 汇总每人的偏好次序时，制度选择的规则本身会影响结果。 | [阿罗不可能定理](games.md#cs-0223) · [资料](#source-2) |
| <a id="cs-0223"></a>CS-0223 | 阿罗不可能定理 | Arrow’s impossibility theorem | 至少三个选项、无限制偏好域、帕累托与无关选项独立等要求下，不存在还满足非独裁的社会排序规则。 | 一项表决不满足独立性时，不能把阿罗结论套成所有公平选择均不可能。 | [社会选择理论](games.md#cs-0222) · [资料](#source-2) |

## 2　分布式共识等问题


**先备或对照**　[消息传递](process.md#cs-0056)。固定故障类型与通信假设，再解释一次达成一致或超时。多数同意某条记录，未表明原记录真实或安排正当。

| 实体 | 中文名 | English / 别名 | 定义、成立范围与可用结论 | 现场用法或角色误判（PROPOSED） | 参照 |
|---|---|---|---|---|---|
| <a id="cs-0224"></a>CS-0224 | 分布式共识 | Distributed consensus | 分离节点在明定故障与网络条件下达成一致决定。 | 各副本同意了一条错误记录，算法的协议一致性仍可能成立。 | [安全性与活性](games.md#cs-0230) · [资料](#source-3) |
| <a id="cs-0225"></a>CS-0225 | 拜占庭将军问题 | Byzantine generals problem | 部分参与者可以任意背离协议时，忠诚节点如何协调。 | 两个节点转述同一消息却不同，须考虑任意失常者而非默认网络慢。 | [拜占庭容错](games.md#cs-0226) · [资料](#source-3) |
| <a id="cs-0226"></a>CS-0226 | 拜占庭容错 | Byzantine fault tolerance / BFT | 在限定恶意故障数量与通信假设下仍提供一致性等保证。 | 她只检查离线故障，尚不能声称允许恶意参与者时也能兑现保证。 | [拜占庭将军问题](games.md#cs-0225) · [资料](#source-3) |
| <a id="cs-0227"></a>CS-0227 | Paxos | Paxos | 依提案轮次和相交法定人数在崩溃故障模型中保持共识安全。 | 两个接受集合的交叠维护选择一致，不能直接比作政治正当性。 | [分布式共识](games.md#cs-0224) · [资料](#source-3) |
| <a id="cs-0228"></a>CS-0228 | Raft | Raft | 通过领导者选举与日志复制实现崩溃故障下的共识。 | 她看到领导者已更换，要查已提交日志的条件，不能把任何局部写入叫定案。 | [状态机复制](games.md#cs-0229) · [资料](#source-3) |
| <a id="cs-0229"></a>CS-0229 | 状态机复制 | State machine replication | 副本按一致顺序执行确定操作以维持相同状态。 | 同一操作序列若读本地随机源，两个副本仍可能分叉。 | [分布式共识](games.md#cs-0224) · [资料](#source-3) |
| <a id="cs-0230"></a>CS-0230 | 安全性与活性 | Safety and liveness | 区分坏事不会发生与好事终于会发生两类保证。 | 没有相互矛盾的两个决定与请求最终得到答复需要分别核查。 | [FLP 不可能性结果](games.md#cs-0231) · [资料](#source-3) |
| <a id="cs-0231"></a>CS-0231 | FLP 不可能性结果 | FLP impossibility | 全异步消息系统允许一个进程崩溃时，确定性共识不能保证所有允许执行都终止。 | 一次协商迟迟无结果不足以证明 FLP；全异步等模型假设须逐一对应。 | [分布式共识](games.md#cs-0224) · [资料](#source-3) |
| <a id="cs-0232"></a>CS-0232 | 分布式信任 | Distributed trust | 在节点和授权机制之间分配对正确行为的依赖。 | 把授权分成数份，信任转移到份额持有者和重组规则。 | [拜占庭容错](games.md#cs-0226) · [资料](#source-3) |

## 3　反馈系统等问题


**先备或对照**　[状态转移](automata.md#cs-0109)。将预测结果交给被预测者后重算反馈。只有对全部允许转移保持的性质才能当作模型不变量。

| 实体 | 中文名 | English / 别名 | 定义、成立范围与可用结论 | 现场用法或角色误判（PROPOSED） | 参照 |
|---|---|---|---|---|---|
| <a id="cs-0233"></a>CS-0233 | 反馈系统 | Feedback system | 输出经观测回到控制输入；预测一旦公布可能改变后续被预测对象。 | 她公开预测后，对方把预测当作新输入，原预测模型需要重建。 | [不变量](games.md#cs-0234) · [资料](#source-4) |
| <a id="cs-0234"></a>CS-0234 | 不变量 | Invariant | 在指定初始条件和允许转移下始终保持的性质。 | 她想证明持续剥夺，须检查每一种允许的外部干预是否保持该性质。 | [状态转移](automata.md#cs-0109) · [资料](#source-4) |

## 词条资料

- <a id="source-1"></a>von Neumann 的极小极大论文；Nash, Equilibrium Points in N-Person Games；Harsanyi 的不完全信息博弈系列。
- <a id="source-2"></a>Hurwicz, On Informationally Decentralized Systems；Arrow, Social Choice and Individual Values。
- <a id="source-3"></a>Lamport 等, The Byzantine Generals Problem；Lamport, The Part-Time Parliament；[Ongaro 与 Ousterhout 的 Raft 论文](https://raft.github.io/raft.pdf)；Fischer、Lynch 与 Paterson 的异步共识不可能性论文。
- <a id="source-4"></a>Wiener, Cybernetics；Lamport, Specifying Systems。
