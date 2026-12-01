# 热、信息、预算与量子态

**领域**　物理与信息。词条名称与定义长期保留，是否进入正文可选。下方各组给出词条共享的使用条件、可检验现象、角色解释及作者边界。表中“参照”是阅读或对照关系，演绎与归约另见[理论关系图](relations.md)。

先指明系统、环境、单位、可用能量和观测模型。同一设备的一次擦除、一次读取与归属痛苦的道德判断有不同依据。锈环能测热耗，魔女可能把不可逆当成不可疗愈；历史真实不能靠热谱认证。资料：Shannon《A Mathematical Theory of Communication》、Landauer《Irreversibility and Heat Generation in the Computing Process》、Bennett《Logical Reversibility of Computation》、Reeb–Wolf、Lloyd（链接见科学边界）、Nielsen 与 Chuang《Quantum Computation and Quantum Information》。

## 1　熵等问题


**先备或对照**　[熵](physics.md#phys-0001)。指定边界、热浴、资源或概率分布，分别记物理成本与历史影响。热谱不能单独复原语义或裁定道德。

| 实体 | 中文名 | English / 别名 | 定义、成立范围与可用结论 | 现场用法或角色误判（PROPOSED） | 参照 |
|---|---|---|---|---|---|
| <a id="phys-0001"></a>PHYS-0001 | 熵 | Thermodynamic entropy | 热力学状态量，统计表述须给定态与宏观约束；不同于道德损失。 | 她测到封闭容器的熵变化，记录里没有标明谁的生活因此受损。 | [热力学第二定律](physics.md#phys-0002) · [资料](#source-1) |
| <a id="phys-0002"></a>PHYS-0002 | 热力学第二定律 | Second law of thermodynamics | 孤立系统宏观总熵不减，局部熵可随与环境交换而下降。 | 一处恢复秩序可能靠向环境排热，不能把局部秩序直接称作善。 | [熵](physics.md#phys-0001) · [资料](#source-1) |
| <a id="phys-0003"></a>PHYS-0003 | 信息熵 | Shannon entropy | 离散分布上负对数概率的期望，按底选单位；与消息价值无必然关系。 | 锈环估的是消息分布的平均不确定性，不能用位数衡量一封信对收件人的意义。 | [香农信息论](physics.md#phys-0004) · [资料](#source-1) |
| <a id="phys-0004"></a>PHYS-0004 | 香农信息论 | Shannon information theory | 给定信源与信道模型后刻画压缩与可靠传输的界限。 | 通过信道送回足够多的位，尚需授权与码本才能理解一段历史。 | [信息熵](physics.md#phys-0003) · [资料](#source-1) |
| <a id="phys-0005"></a>PHYS-0005 | 互信息 | Mutual information | 两个随机变量联合分布相对边缘独立乘积的散度，依赖不等于因果。 | 热谱与记录有关联，恢复具体记录的能力还取决于可观测量。 | [信息熵](physics.md#phys-0003) · [资料](#source-1) |
| <a id="phys-0006"></a>PHYS-0006 | 兰道尔原理 | Landauer’s principle | 典型等温复位一个等概比特在理想条件下耗散热下限 kBT ln2；环境与初态影响口径。 | 擦除在规定条件下有热代价，不能据此宣布旧痛感永远无法平复。 | [热力学第二定律](physics.md#phys-0002) · [资料](#source-2) |
| <a id="phys-0007"></a>PHYS-0007 | 可逆计算 | Reversible computation | 输出状态可逆推出输入的逻辑演化，不保证物理装置零耗散。 | 逻辑操作可逆不代表现实时间可以倒转或已受的伤没有发生。 | [Bennett 可逆计算](physics.md#phys-0008) · [资料](#source-2) |
| <a id="phys-0008"></a>PHYS-0008 | Bennett 可逆计算 | Bennett’s reversible computation | 保留中间历史、复制输出并反算清除临时记录，代价涉及存储和时间。 | 她保留历史再反算清空辅助位，若中途丢掉辅助记录，恢复条件就不同。 | [可逆计算](physics.md#phys-0007) · [资料](#source-2) |
| <a id="phys-0009"></a>PHYS-0009 | 贝肯斯坦上限 | Bekenstein bound | 合适条件下有限能量与尺度限制系统熵容量；不能直接算出树深五千层。 | 有限容量约束可保存的可区别状态，不能把理论上界当作每层实际分配量。 | [熵](physics.md#phys-0001) · [资料](#source-2) |
| <a id="phys-0010"></a>PHYS-0010 | 计算速度的物理极限 | Physical limits of computation | 给定能量等条件约束可区分状态演化速率，极限不是设备实际性能。 | 锈环同时读得动多少记录，还要核算吞吐和传输，不能只看质量。 | [Margolus–Levitin 界](physics.md#phys-0011) · [资料](#source-2) |
| <a id="phys-0011"></a>PHYS-0011 | Margolus–Levitin 界 | Margolus–Levitin bound | 量子态演化到正交态的最短时间受高于基态的平均能量限制。 | 两态可多快变得正交有能量条件，不能据此说每一步高级程序都以该速度执行。 | [量子态](physics.md#phys-0013) · [资料](#source-2) |
| <a id="phys-0012"></a>PHYS-0012 | 火用 | Exergy / Exergy | 相对指定环境达到平衡时可提取的最大有用功；废热总量不能直接折为可用功。 | 整个世界很热却没有可用温差，锈环仍可能拿不到足够的净功。 | [热力学第二定律](physics.md#phys-0002) · [资料](#source-1) |
| <a id="phys-0021"></a>PHYS-0021 | 哈密顿可逆性 | Hamiltonian reversibility / 哈密顿时间演化 | 在适当光滑性与存在条件下哈密顿流可逆；与所有观测记录可实际恢复不同。 | 微观流可逆与宏观观察者能精确反演一段历史分别需要不同资料。 | [可逆计算](physics.md#phys-0007) · [资料](#source-1) |
| <a id="phys-0025"></a>PHYS-0025 | 布朗运动 | Brownian motion | 微粒受环境热涨落呈随机运动；采用宏观碰撞箱的世界可未实现相应自由度。 | 末梢没实现布朗运动时，她不能靠热涨落完成一次本地随机试验。 | [热力学第二定律](physics.md#phys-0002) · [资料](#source-1) |

## 2　量子态等问题


**先备或对照**　[量子态](physics.md#phys-0013)。注明制备、测量和能访问的辅助系统。魔女把数学上可写的算子当作已建成的设备时，仍缺实现依据。

| 实体 | 中文名 | English / 别名 | 定义、成立范围与可用结论 | 现场用法或角色误判（PROPOSED） | 参照 |
|---|---|---|---|---|---|
| <a id="phys-0013"></a>PHYS-0013 | 量子态 | Quantum state | 以态向量或密度算符等描述制备与测量统计。 | 她掌握了制备说明，单次测量结果仍不等于态向量本身。 | [量子测量](physics.md#phys-0015) · [资料](#source-3) |
| <a id="phys-0014"></a>PHYS-0014 | 量子叠加 | Quantum superposition | 相对于选定基底，纯态可为基态的线性组合。 | 不同基底会改变展开方式；“同时有许多项”不等于可分别读出所有答案。 | [量子态](physics.md#phys-0013) · [资料](#source-3) |
| <a id="phys-0015"></a>PHYS-0015 | 量子测量 | Quantum measurement | 由指定测量给出结果分布与条件态变化，不可一次读取所有振幅。 | 她改了测量方案后，结果分布与被测对象后续状态都可能改变。 | [量子态](physics.md#phys-0013) · [资料](#source-3) |
| <a id="phys-0016"></a>PHYS-0016 | 量子纠缠 | Quantum entanglement | 复合态不能表示为局域态的可分混合；本身不能传递可控超光速信号。 | 两端结果有关联，还需要实际通信才能利用关联交换可控信息。 | [量子态](physics.md#phys-0013) · [资料](#source-3) |
| <a id="phys-0017"></a>PHYS-0017 | 退相干 | Decoherence | 系统与环境关联使选定基中的相干项在约化描述中受抑。 | 她看不见相干条纹，仍要检查是否只是没有访问环境记录。 | [量子纠缠](physics.md#phys-0016) · [资料](#source-3) |
| <a id="phys-0018"></a>PHYS-0018 | 幺正演化 | Unitary evolution | 封闭量子系统由保持内积的幺正变换演化；非计算算子的可写性不保证可实现。 | 翻转答案位的算子可逆，提供不可计算答案的物理响应仍须另立公设。 | [量子态](physics.md#phys-0013) · [资料](#source-3) |
| <a id="phys-0019"></a>PHYS-0019 | 量子纠错 | Quantum error correction | 将逻辑信息编码到较大空间，在可纠正噪声条件下恢复。 | 损坏超过选用码的可纠正范围时，保留编码不能担保无损恢复。 | [量子纠缠](physics.md#phys-0016) · [资料](#source-3) |
| <a id="phys-0020"></a>PHYS-0020 | 无克隆定理 | No-cloning theorem | 不存在对任意未知纯态均能完美复制的统一量子操作。 | 锈环不能只因拥有一份未知量子态，就复制任意多份交给观察者。 | [量子叠加](physics.md#phys-0014) · [资料](#source-3) |

## 3　混沌动力学等问题


**先备或对照**　[输入输出行为](observations.md#cs-0198)。记录初值精度、采样条件和时延。一次无法复现的扰动不提供指定的外部答案。

| 实体 | 中文名 | English / 别名 | 定义、成立范围与可用结论 | 现场用法或角色误判（PROPOSED） | 参照 |
|---|---|---|---|---|---|
| <a id="phys-0022"></a>PHYS-0022 | 混沌动力学 | Chaotic dynamics | 确定系统可对初值敏感而长期预测困难，不提供指定不可计算答案。 | 初值差在后来变大只说明预测敏感，不保证她能让它朝所需方向放大。 | [李雅普诺夫指数](physics.md#phys-0023) · [资料](#source-1) |
| <a id="phys-0023"></a>PHYS-0023 | 李雅普诺夫指数 | Lyapunov exponent | 刻画相邻轨道微小偏差的渐近增长率，局部扰动不保证得到指定大尺度结果。 | 估出正指数后还要给初值误差与有效时窗，不能据此规划无限期结果。 | [混沌动力学](physics.md#phys-0022) · [资料](#source-1) |
| <a id="phys-0024"></a>PHYS-0024 | 奈奎斯特采样 | Nyquist–Shannon sampling theorem | 理想带限信号按满足采样条件的频率可重建；监控周期另受提交与响应延迟限制。 | 上层每隔一段时间采样，不表示两次采样之间一定没有其他监视或响应。 | [香农信息论](physics.md#phys-0004) · [资料](#source-1) |

## 词条资料

- <a id="source-1"></a>Callen, Thermodynamics and an Introduction to Thermostatistics；Shannon 的信息与采样论文；Strogatz, Nonlinear Dynamics and Chaos；Einstein 1905 年关于悬浮微粒运动的论文。
- <a id="source-2"></a>Landauer 与 Bennett 的擦除、可逆计算论文；Bekenstein 熵界、Margolus–Levitin 正交演化速度界，另见[科学边界](../00_meta/science_basis.md)。
- <a id="source-3"></a>Nielsen 与 Chuang, Quantum Computation and Quantum Information；Wootters 与 Zurek, A Single Quantum Cannot Be Cloned；Shor 的量子纠错论文。
