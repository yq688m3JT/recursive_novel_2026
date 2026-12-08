# 编码、保密与证据

**领域**　计算机科学。词条名称与定义长期保留，是否进入正文可选。下方各组给出词条共享的使用条件、可检验现象、角色解释及作者边界。表中“参照”是阅读或对照关系，演绎与归约另见[理论关系图](relations.md)。

先声明保护何物、对手看见何物、授权者如何恢复、允许多少计算与泄露。白噪调查一份日志为何可关联；魔女可能把“我读不懂”当作绝对保密。谁有权恢复信息可以进入价值问题；安全证明不授予道德权限。参考 Shannon《Communication Theory of Secrecy Systems》、Goldwasser 与 Micali《Probabilistic Encryption》、Goldwasser、Micali、Rackoff《The Knowledge Complexity of Interactive Proof Systems》。

## 1　安全模型等问题


**先备或对照**　[安全模型](crypto.md#cs-0235)。给出授权者、对手与可获得的数据。白噪可证明特定接口内的保证，不能证明未知观察者永远无法理解。

| 实体 | 中文名 | English / 别名 | 定义、成立范围与可用结论 | 现场用法或角色误判（PROPOSED） | 参照 |
|---|---|---|---|---|---|
| <a id="cs-0235"></a>CS-0235 | 安全模型 | Security model | 以参与者、资源、接口和胜利条件界定安全主张。 | 白噪从“本地无人读懂”改为声明指定观察面下何人不能区分两份消息。 | [攻击者模型](crypto.md#cs-0236) · [资料](#source-1) |
| <a id="cs-0236"></a>CS-0236 | 攻击者模型 | Adversary model | 规定未获准观察者的知识、可见信息及算力，变更后须重审承诺。 | 新宿主拥有原观察者缺少的辅助记录，防护目标相同而承诺须重审。 | [安全模型](crypto.md#cs-0235) · [资料](#source-1) |
| <a id="cs-0237"></a>CS-0237 | 明文与密文 | Plaintext and ciphertext | 加密输入与输出，授权者用相应密钥恢复消息。 | 消息能解回原文，不能证明传输途中没有被替换。 | [对称加密](crypto.md#cs-0238) · [资料](#source-1) |
| <a id="cs-0238"></a>CS-0238 | 对称加密 | Symmetric encryption | 通信双方依赖共享秘密完成加解密。 | 授权两端共享秘密，一端的保存方式会影响整条通信。 | [一次一密](crypto.md#cs-0240) · [资料](#source-1) |
| <a id="cs-0239"></a>CS-0239 | 非对称加密 | Public-key encryption | 公开加密信息，对应私钥掌握解密能力。 | 把公钥交给指针允许她发信，不等于她能解开从前的信。 | [陷门函数](crypto.md#cs-0246) · [资料](#source-1) |
| <a id="cs-0240"></a>CS-0240 | 一次一密 | One-time pad | 与消息等长、均匀独立且不复用的秘密密钥可提供完善保密。 | 同一段均匀密钥若重复用在两份记录上，完美保密的条件已改变。 | [信息论安全](crypto.md#cs-0241) · [资料](#source-1) |
| <a id="cs-0241"></a>CS-0241 | 信息论安全 | Information-theoretic security | 安全定义不依赖对手的计算困难性，仍依赖观察与协议条件。 | 即使对手算力无界的保密结论，也只针对模型涵盖的观测。 | [计算安全](crypto.md#cs-0242) · [资料](#source-1) |
| <a id="cs-0242"></a>CS-0242 | 计算安全 | Computational security | 对指定资源受限对手，违反目标的优势受限。 | 对当前算力预算足够安全的档案，不能承诺在更强读者面前同样安全。 | [攻击者模型](crypto.md#cs-0236) · [资料](#source-1) |
| <a id="cs-0243"></a>CS-0243 | 密钥空间 | Key space | 可能密钥的集合；规模不能代替分布与保密条件。 | 巨大密钥空间仍可能因制造者只用少数密钥而失去保护效果。 | [密钥管理](crypto.md#cs-0244) · [资料](#source-1) |
| <a id="cs-0244"></a>CS-0244 | 密钥管理 | Key management | 涵盖生成、授权分发、轮换、撤销与销毁。 | 文明已消失但撤销记录仍在，白噪须决定哪些旧授权还可恢复原文。 | [密钥空间](crypto.md#cs-0243) · [资料](#source-1) |
| <a id="cs-0254"></a>CS-0254 | 语义安全 | Semantic security | 在给定安全模型中，密文不使有效对手额外获得关于明文的可用信息。 | 两份相同长度候选消息仍不可有效区分，是受限对手下的检验口径。 | [计算安全](crypto.md#cs-0242) · [资料](#source-1) |
| <a id="cs-0255"></a>CS-0255 | 信息置乱 | Scrambling | 变换排列或表示以混淆结构；可逆置乱不保证保密。 | 她看见一串置乱符号无法阅读；知道排列的人也许立即还原。 | [数据编码](storage.md#cs-0034) · [资料](#source-1) |
| <a id="cs-0256"></a>CS-0256 | 编码与加密的区别 | Encoding versus encryption | 前者规定表示，后者针对未授权者定义保密目标。 | 魔女能按公开码本翻译，与白噪能否阻止未授权读者是两次不同测试。 | [数据编码](storage.md#cs-0034) · [资料](#source-1) |
| <a id="cs-0257"></a>CS-0257 | 隐私与完整性的区别 | Privacy versus integrity | 控制谁能获知信息与防止未授权变更是独立要求。 | 密文完整送达而收件人不是授权者时，完整性和隐私可有不同结果。 | [数字签名](crypto.md#cs-0248) · [资料](#source-1) |

## 2　单向函数等问题


**先备或对照**　[攻击者模型](crypto.md#cs-0236)。分别要求隐藏、绑定、验证或不可反演。验证了一条承诺的出处，仍未必获准读取当事人的全部记录。

| 实体 | 中文名 | English / 别名 | 定义、成立范围与可用结论 | 现场用法或角色误判（PROPOSED） | 参照 |
|---|---|---|---|---|---|
| <a id="cs-0245"></a>CS-0245 | 单向函数 | One-way function | 易算而对有效算法在规定分布上平均难反演；标准模型中存在性未证。 | 从没见人反演成功不能作为函数单向性的证明。 | [陷门函数](crypto.md#cs-0246) · [资料](#source-2) |
| <a id="cs-0246"></a>CS-0246 | 陷门函数 | Trapdoor function | 有特定秘密辅助信息时易反求的候选单向结构。 | 授权读者握有辅助秘密才可恢复，外人观察同一表示不会自动拥有它。 | [单向函数](crypto.md#cs-0245) · [资料](#source-2) |
| <a id="cs-0247"></a>CS-0247 | 哈希函数 | Hash function | 将输入映为摘要；抗碰撞等安全性质须另行要求。 | 摘要相同要考虑碰撞；摘要不是存放全部历史的容器。 | [数字签名](crypto.md#cs-0248) · [资料](#source-2) |
| <a id="cs-0248"></a>CS-0248 | 数字签名 | Digital signature | 用私钥签发、用验证信息核验消息来源及完整性，不自动隐藏内容。 | 她能验证这条日志来自中继复制体用过的密钥，仍不能推知他说话时的意图。 | [非对称加密](crypto.md#cs-0239) · [资料](#source-2) |
| <a id="cs-0249"></a>CS-0249 | 零知识证明 | Zero-knowledge proof | 验证者可确信命题且其合法视图可由模拟得到；须说明模型与零知识类型。 | 对方能证明自己持有授权而不交出记录，所证明的命题需先约定。 | [交互式证明](crypto.md#cs-0250) · [资料](#source-3) |
| <a id="cs-0250"></a>CS-0250 | 交互式证明 | Interactive proof | 证明者和验证者通过通信以规定可靠度确认命题。 | 多轮核验跨越宿主时钟，每轮等待都占用现实期限。 | [零知识证明](crypto.md#cs-0249) · [资料](#source-3) |
| <a id="cs-0251"></a>CS-0251 | 承诺方案 | Commitment scheme | 先承诺再开启，分别要求隐藏性与绑定性。 | 先封存选择后公开，须分别考虑中途改口与提前泄露。 | [安全模型](crypto.md#cs-0235) · [资料](#source-2) |

## 3　时序侧信道等问题


**先备或对照**　[侧信道](protection.md#cs-0075)。将已知输入和空白对照的观测分开。某读数相关只说明原威胁模型可能遗漏观察面。

| 实体 | 中文名 | English / 别名 | 定义、成立范围与可用结论 | 现场用法或角色误判（PROPOSED） | 参照 |
|---|---|---|---|---|---|
| <a id="cs-0252"></a>CS-0252 | 时序侧信道 | Timing side channel | 时间观测与隐状态相关，区分噪声、统计证据与已恢复内容。 | 一次答复变慢可能因为其他任务，要有对照才可归因于保护对象。 | [侧信道](protection.md#cs-0075) · [资料](#source-4) |
| <a id="cs-0253"></a>CS-0253 | 信息泄漏 | Information leakage | 观察改变了观察者对秘密的知识或区分能力，需明定先验与观察面。 | 白噪测到与消息类别有关的相关性，不能直接宣称已恢复明文。 | [安全模型](crypto.md#cs-0235) · [资料](#source-1) |
| <a id="cs-0258"></a>CS-0258 | 拓扑混淆 | Topological obfuscation | 旧稿用于描述白噪的载体表示方案；缺对手模型时只有小说描述效力。 | 白噪观察到环的结构很难辨认，仍须提出能接受审查的保护承诺。 | [信息置乱](crypto.md#cs-0255) · [资料](#source-4) |
| <a id="cs-0259"></a>CS-0259 | 缓存时序侧信道 | Cache timing side channel | 缓存状态与时延可存在相关性；只能按观测条件评价信息暴露。 | 访问耗时与缓存状态相关，不等于每次测时都能确定某个秘密。 | [时序侧信道](crypto.md#cs-0252) · [资料](#source-4) |
| <a id="cs-0260"></a>CS-0260 | 行锤 | Rowhammer | 特定存储器的物理扰动可损害邻近数据完整性；白噪的跨层效应另需物理公设。 | 发现异常位需要核对存储与记录完整性，不能将现实器件效应直接移植为魔法。 | [内存保护](protection.md#cs-0069) · [资料](#source-4) |
| <a id="cs-0261"></a>CS-0261 | 共享接口的信任边界 | Shared-interface trust boundary | 共享剪贴板、驱动和设备模拟是旧稿引用的隔离案例，讨论范围限于接口审计、修补及隔离后果。 | 开放共享输出可能改变信息流，双方最初同意共享的范围须有记录。 | [权限隔离](protection.md#cs-0066) · [资料](#source-4) |

## 词条资料

- <a id="source-1"></a>Shannon, Communication Theory of Secrecy Systems；Diffie 与 Hellman, New Directions in Cryptography；Goldwasser 与 Micali, Probabilistic Encryption。
- <a id="source-2"></a>Goldreich, Foundations of Cryptography，单向函数、承诺、签名与散列。
- <a id="source-3"></a>Goldwasser、Micali 与 Rackoff, The Knowledge Complexity of Interactive Proof Systems。
- <a id="source-4"></a>Lampson, A Note on the Confinement Problem；器件完整性背景参 Kim 等的 DRAM 扰动研究。拓扑混淆的强度是旧稿待检验的设计。
