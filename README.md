# 人间存档 · Life Archive

[English](README.en.md)

> Life Archive is a private, multi-AI personal life-archiving protocol. Instead of asking one AI to remember you, it assigns different AIs different jobs — one orchestrates and filters for privacy, one classifies de-identified summaries, one writes the weekly journal, and one reviews the result blind. Disagreements between models are kept side by side, never silently resolved. This repository contains the protocol, prompt templates, data schemas, and a fully fictional example week. It contains no real personal data.

一套私有的多 AI 生活存档协议：不是让一个 AI 记住你，而是让几个 AI 分工制衡，互相监督着为你写一份人生档案。

## 为什么多 AI 制衡，而不是单 AI 记忆

市面上大多数「AI 记忆」工具解决的是同一个问题：把你和各家 AI 的对话统一存档、可搜索，让所有 AI 共用一份关于你的记忆。那是**记忆层**——目标是让 AI 更懂你、少重复解释。

人间存档解决的是另一个问题：**谁来记录你这一周活成了什么样，并且保证记录不被任何一个模型的偏见、幻觉或讨好带偏。**

- **单 AI 写周记的问题**：它既是素材来源、又是作者、又是裁判。它记错了没人发现，它把你的情绪写过头了没人拦，它为了文笔流畅补一个不存在的细节，你也看不出来。
- **多 AI 制衡的做法**：采集、分类、写作、审阅拆给不同的 AI。分类模型只看得到隐私过滤后的去标识化摘要；写作 AI 只依据结构化事件文件；审阅 AI 先盲审（不看写作 AI 的结论、独立分析同一批事件），再做交叉审阅。两者解释不一致的地方**并列保留**，不裁决、不合并成一个「正确答案」。
- **事件级结构化**：一周的生活先被拆成一条条事件——有 ID、有日期、有证据、有情绪标注（明确表达的和推断的分开）。缺失就标缺失，不编造；「没记录」不等于「没发生」。

一句话区别：记忆层工具让 AI 记住你；人间存档让几个 AI 互相盯着，替你存档。

## 四个角色（可替换）

角色是抽象的，括号里是参考实现，任何同类模型都可替换：

| 角色 | 职责 | 参考实现 |
|---|---|---|
| 调度方 AI | 采集、调度、隐私过滤、调用分类模型、复核、汇总、展示、运维 | Muse |
| 分类模型 | 对去标识化摘要做分类、去重、合并建议、时间线整理 | 千问 Flash / Plus |
| 写作 AI | 写周记与九维度自我观察 | ChatGPT |
| 审阅 AI | 盲审独立分析 + 交叉审阅 | Gemini |

关键约束：分类模型**只处理隐私过滤后的去标识化摘要**，永远看不到原文；写作与审阅只依据事件文件，不带入各自对话记忆里的细节。

## 每周节奏

每周一处理上一个完整的 ISO 自然周（周一至周日）：

1. **采集**：各 AI 把自己这一周与用户交互中值得存档的素材，写进各自的收件目录。
2. **预处理**：调度方做隐私过滤，分类模型对去标识化摘要分类去重、提合并建议，调度方复核定夺，产出结构化事件文件。
3. **写作与审阅**：写作 AI 基于事件文件写周记与自我观察；审阅 AI 盲审同一批事件，再交叉审阅周记。
4. **汇总与展示**：调度方汇总三方产物、标注分歧，同步到展示层；运维报告核对产物是否真的落地。

具体时刻表见 [docs/protocol.md](docs/protocol.md)，数据流与目录结构见 [docs/architecture.md](docs/architecture.md)。

## 快速开始

这是一个协议仓库，不是开箱即用的应用。最小可用路径：

1. 读 [docs/protocol.md](docs/protocol.md)，理解分工、隐私清单和事件模型。
2. 在你自己的私有存储（云盘、本地目录均可）里按 [docs/architecture.md](docs/architecture.md) 建六个目录。
3. 把 [prompts/](prompts/) 里的四个模板分别交给对应的 AI，填好占位符。
4. 先用虚构数据演练一周：[examples/fictional-week/](examples/fictional-week/) 是一份完整示例（人物、事件全部虚构），照着它的格式产出你自己的第一周。
5. 事件、清单、台账的字段定义在 [schemas/](schemas/)。

## 目录说明

```
.
├── README.md                  # 本文件
├── LICENSE                    # MIT
├── docs/
│   ├── protocol.md            # 协议：分工、周节奏、事件模型、隐私与预算规则
│   └── architecture.md        # 架构：数据流、目录结构、文件即接口
├── prompts/
│   ├── classifier.md          # 分类模型提示词模板
│   ├── weekly-writer.md       # 写作 AI（周记+自我观察）提示词模板
│   ├── blind-reviewer.md      # 审阅 AI 盲审提示词模板
│   └── cross-review.md        # 审阅 AI 交叉审阅提示词模板
├── schemas/
│   ├── event.schema.json      # 事件字段定义
│   ├── manifest.schema.json   # 每周产物清单定义
│   └── run-ledger.schema.json # 运行台账定义
└── examples/
    └── fictional-week/        # 完全虚构的示例周
        ├── events.json
        ├── weekly-journal.md
        ├── self-observation.md
        └── manifest.json
```

## 隐私原则

- **全部私有**：存档文件默认不共享、不公开；本仓库只含协议与虚构示例。
- **只发摘要，不发原文**：发给分类模型的永远是去标识化摘要。真实姓名、联系方式、精确地址、凭据、订阅链接、设备序列号、第三方可识别隐私，一律不进任何模型调用。
- **正式与测试严格分离**：演练数据永远不进正式周刊、趋势与展示层。
- **不编造**：不虚构事实、情绪与动机；不做心理诊断；不打数字评分。缺失项标注缺失，不代写。
- **费用有上限**：分类模型调用设周/月预算上限，触限即降级为调度方自处理；费用未核实写「待核算」，不编造金额。

完整清单见 [docs/protocol.md](docs/protocol.md) 的隐私过滤一节。

## 许可证

MIT，见 [LICENSE](LICENSE)。
