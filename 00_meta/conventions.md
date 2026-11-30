---
id: META-CONV
type: meta
title: 编码规范
src: 〔拓〕
---
# 编码规范

## 1 目录
| 路径 | 内容 | 实体前缀 |
|---|---|---|
| `00_meta/` | 规范、术语、铁律、待决项 | CON / ISS |
| `01_laws/` | 宇宙法则（物理、壁垒、逃逸、自证） | LAW |
| `02_world_tree/` | 树拓扑、物理世代、世界节点 | GEN / W |
| `03_characters/` | 角色、势力 | CH / FAC |
| `04_arcs/` | 剧情弧与节点细纲 | ARC / N |
| `05_narrative/` | 结构、叙述层级、信息权限、POV、揭示、伏笔、时间轴、模板 | S / FS / BG / TPL / K |

## 2 ID
| 前缀 | 实体 | 格式 | 例 | 定义处 |
|---|---|---|---|---|
| LAW | 宇宙法则 | LAW-nn | LAW-06 | `01_laws/LAW-nn_*.md` |
| GEN | 物理世代 | GEN-0…4, GEN-1T | GEN-1T | `02_world_tree/generations.md` |
| W | 世界节点 | W-nn[a-z] | W-03b | `02_world_tree/nodes/W-nn_*.md` |
| CH | 角色 | CH-nn | CH-01 | `03_characters/` |
| FAC | 势力 | FAC-nn | FAC-07 | `03_characters/factions.md` |
| ARC | 剧情弧 | ARC-W0…W5 / R0…R3 / X | ARC-W3 | `04_arcs/**/ARC-*.md` |
| N | 剧情节点 | N-P.n 序章 / N-A.n 第一幕 / N-0.n…N-3.n 魔女阶段 / N-Rk.n 锈环 / N-X.n 交汇 | N-1.9 | 对应 ARC 文件 `### ` 标题 |
| S | 信息条目（秘密/事实） | S-nn | S-21 | `05_narrative/info_permissions.md` |
| K | 知识级 | K0…K6 | K4 | `05_narrative/info_permissions.md` |
| CON | 铁律 | CON-nn | CON-09 | `00_meta/canon_constraints.md` |
| FS | 伏笔对 | FS-nn | FS-01 | `05_narrative/foreshadowing.md` |
| ISS | 待决项/原典冲突 | ISS-nn | ISS-05 | `00_meta/open_issues.md` |
| BG | 背景事件（不经POV发生） | BG-nn | BG-05 | `05_narrative/timeline.md` |
| TPL | 行文模板 | TPL-nn | TPL-01 | `05_narrative/chapter_templates.md` |

节点编号沿用原典：P.1 → `N-P.1`，1.9 → `N-1.9`，R2.3 → `N-R2.3`。ID 删除后不复用。

## 3 来源标记
| 标记 | 含义 | 可改性 |
|---|---|---|
| 〔原〕 | 原典明文 | 改前须查 CON，改后记 ISS |
| 〔定〕 | 作者在原典之后的裁定（2026-11-26 起），效力同〔原〕；与〔原〕冲突时〔定〕优先 | 只由作者改；改后记 ISS |
| 〔推〕 | 由原典逻辑推出，原典未明写 | 推导链断裂时重算 |
| 〔拓〕 | 本库新增设定 | 可改；改后同步 INDEX、pov_matrix、reveal_schedule |
| 〔候〕 | 候选方案，未定稿 | 作者择一后改为〔定〕 |

标记作用范围：所在行或所在表格单元；表格含"源"列时以该列为准。

## 4 方向与层号
- `L0` = Root。层号小 = 上 = 近Root。上行 = 层号减小。
- 禁止单独使用"高层/低层/底层/上面"指代位置，须附 `Lnnn`。
- `L≈nnn` = 建议值〔拓〕；`Lnnn` 无≈ = 原典定值或推导定值。
- 层号 ≠ 世界：同一层号有大量并列世界。世界唯一标识 = W-ID。

## 5 frontmatter 字段
| 字段 | 含义 |
|---|---|
| id | 实体 ID |
| type | meta / law / gen / world / char / faction / arc / narrative |
| title | 名称 |
| layer | 层号（世界节点） |
| gen | 所属世代 |
| host | 直接宿主方向上最近的具名世界 |
| arcs / nodes | 涉及的弧 / 节点 |
| pov | 可用 POV |
| k_native | 原住民默认知识级 |
| links | 强关联 ID |
| src | 主体来源标记 |

## 6 符号
| 符号 | 含义 |
|---|---|
| → | 推导 / 状态转移 / 上行 |
| ● | 确知（有证据通道） |
| △ | 推测 / 部分知 |
| ○ | 不知 |
| ✕ | 结构上不可知 |
| ⊘ | 知而遮蔽（叙述中禁止外显） |

## 7 修改协议
1. 改〔原〕：查 `canon_constraints.md` 是否违反 → 违反则新建 ISS，不直接改。
2. 改任一节点的信息释放：同步 `pov_matrix.md`、`reveal_schedule.md`。
3. 新增实体：分配新 ID → 写 frontmatter → 运行 `python 00_meta/build_index.py` 重建 INDEX 并校验悬空引用。
