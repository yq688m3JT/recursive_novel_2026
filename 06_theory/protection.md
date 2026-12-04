# 访问边界与系统表示

**领域**　计算机科学。词条名称与定义长期保留，是否进入正文可选。下方各组给出词条共享的使用条件、可检验现象、角色解释及作者边界。表中“参照”是阅读或对照关系，演绎与归约另见[理论关系图](relations.md)。

先给出保护对象、主体、授权条件和可观察面。参考 Saltzer 与 Schroeder《The Protection of Information in Computer Systems》。魔女可把神职译成访问权，身份得到授权与行为是否正当仍是两个问题。此组用于描述隔离保证、失效后果及其检验。

## 1　访问控制等问题


**先备或对照**　[访问控制](protection.md#cs-0062)。同一请求换身份再做，区分能读、能写和能授权。她获得本地写权并未获准替另一个人表达同意。

| 实体 | 中文名 | English / 别名 | 定义、成立范围与可用结论 | 现场用法或角色误判（PROPOSED） | 参照 |
|---|---|---|---|---|---|
| <a id="cs-0062"></a>CS-0062 | 访问控制 | Access control | 按主体、对象与操作作授权决定；获准观察并不获准改写。 | 她有读取标签的资格，不一定有改变标签的资格。 | [特权级](protection.md#cs-0065) · [资料](#source-1) |
| <a id="cs-0063"></a>CS-0063 | 用户态 | User mode | 受限执行环境，访问某些资源需请求受信执行者。 | 她能运行自己的法术，读取宿主时钟仍需经批准的接口。 | [内核态](protection.md#cs-0064) · [资料](#source-1) |
| <a id="cs-0064"></a>CS-0064 | 内核态 | Kernel mode | 可执行受保护系统操作的环境，仍受所在平台边界限制。 | 她在客机有管理员权限，到宿主仍是另一个权限域。 | [用户态](protection.md#cs-0063) · [资料](#source-1) |
| <a id="cs-0065"></a>CS-0065 | 特权级 | Privilege level | 硬件或运行时区分的权限层次；Ring 0/3 是特定架构例。 | 她把祭司的权柄标作高权限，随即漏掉了居民为何信他。 | [访问控制](protection.md#cs-0062) · [资料](#source-1) |
| <a id="cs-0066"></a>CS-0066 | 权限隔离 | Privilege separation | 按职责把操作放在不同信任域，限制错误影响。 | 校准模块无需私密记忆，就不给它那一部分权限。 | [访问控制](protection.md#cs-0062) · [资料](#source-1) |
| <a id="cs-0067"></a>CS-0067 | 沙盒 | Sandbox | 对代码可访问的资源与效果实施限制，须明确边界。 | 沙盒里的火焰显示正常，沙盒外的人没有感到热。 | [权限隔离](protection.md#cs-0066) · [资料](#source-1) |
| <a id="cs-0068"></a>CS-0068 | 能力安全 | Capability security | 通过难伪造的对象引用授予特定操作权；持有能力不等于理解对象。 | 交给小兵一把只开侧门的钥匙，并未批准它替人回答。 | [引用](values.md#cs-0013) · [资料](#source-1) |
| <a id="cs-0069"></a>CS-0069 | 内存保护 | Memory protection | 限制地址空间中的读写执行，不保证记录的语义正确。 | 身体可被观察，引擎内部仍受不同边界保护。 | [访问控制](protection.md#cs-0062) · [资料](#source-1) |
| <a id="cs-0072"></a>CS-0072 | 权限提升 | Privilege escalation | 执行者获得原授权范围之外的权力，须区分本层及宿主。 | 一次额外写权只在一个宿主生效，离开后不能直接沿用。 | [特权级](protection.md#cs-0065) · [资料](#source-1) |

## 2　缓冲区越界等问题


**先备或对照**　[接口](observations.md#cs-0206)。同一记录经两个接口暴露不同内容，分别追踪边界与可见结果。某处失效不保证别的世界也会接受该操作。

| 实体 | 中文名 | English / 别名 | 定义、成立范围与可用结论 | 现场用法或角色误判（PROPOSED） | 参照 |
|---|---|---|---|---|---|
| <a id="cs-0070"></a>CS-0070 | 缓冲区越界 | Out-of-bounds access / 越界访问 | 访问超出分配范围，表现取决于检查与实现。含越界访问。 | 旧术式读到字段末尾以外的值，该值不能视为受支持的世界接口。 | [内存地址](values.md#cs-0015) · [资料](#source-2) |
| <a id="cs-0071"></a>CS-0071 | 类型混淆 | Type confusion | 按错误类型解释一个值；读取得到数据仍可能指错对象。 | 她把人名解释成坐标，数字能读出也不保证能传送。 | [数据类型](values.md#cs-0001) · [资料](#source-2) |
| <a id="cs-0073"></a>CS-0073 | 虚拟化 | Virtualization | 把一套物理资源抽象成逻辑运行环境，可形成多个隔离实例。 | 她能暂停一个客体时钟，未必能解释客体感到的等待。 | [虚拟机](protection.md#cs-0074) · [资料](#source-1) |
| <a id="cs-0074"></a>CS-0074 | 虚拟机 | Virtual machine | 按约定机器模型执行的环境，托管权与客体语义知识相互独立。 | 复制虚拟机可复现实验起点，外部见证者仍保留自己的记忆。 | [虚拟化](protection.md#cs-0073) · [资料](#source-1) |
| <a id="cs-0075"></a>CS-0075 | 侧信道 | Side channel | 从预期接口外的可观测相关量得到信息，相关性须以对照验证。 | 她能看见答复的延迟，尚不知延迟来自目标还是同时运行的任务。 | [信息泄漏](crypto.md#cs-0253) · [资料](#source-2) |
| <a id="cs-0076"></a>CS-0076 | 进程注入 | Process injection | 一个运行实例的执行内容进入另一实例；序章不采用此机制。 | 她可能误以为自己是被注入的魔王进程；实际写入的只是参数与工具链，心智仍是勇者自己的。 | [进程](process.md#cs-0048) · [资料](#source-2) |
| <a id="cs-0077"></a>CS-0077 | 实现缺陷 | Implementation defect | 实现与承诺的语义或隔离条件不符；不能假定其他宿主也有相同缺陷。 | 旧宿主曾接受超出契约的输入，不能把这项异常写进新语言的规范。 | [抽象泄漏](compiler.md#cs-0092) · [资料](#source-2) |

## 词条资料

- <a id="source-1"></a>Saltzer 与 Schroeder, The Protection of Information in Computer Systems；Popek 与 Goldberg, Formal Requirements for Virtualizable Third Generation Architectures。
- <a id="source-2"></a>ISO/IEC 9899 的类型与对象访问语义；Lampson, A Note on the Confinement Problem。
