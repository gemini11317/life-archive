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

## 快速开始（不依赖任何特定 AI）

这是一个协议仓库，不是开箱即用的应用。四个角色都是抽象的：调度、分类、写作、审阅可以由任意 AI 产品、本地模型，甚至你手动粘贴提示词来扮演；存储可以是任意私有云盘、本地目录或加密卷。最小可用路径：

1. 读 [docs/protocol.md](docs/protocol.md)（[English](docs/protocol.en.md)），理解分工、隐私清单、事件模型与就绪门。
2. 在你自己的私有存储里按 [docs/architecture.md](docs/architecture.md) 建六个目录，全部设为私有。
3. 把 [prompts/](prompts/) 里的六个模板（collector / orchestrator / classifier / weekly-writer / blind-reviewer / cross-review）分别交给扮演对应角色的 AI，填好占位符。没有自动化调度也没关系：每周一手动按协议第 2 节的顺序逐个触发，文件落盘即接力。
4. 先用虚构数据演练一周：[examples/fictional-week/](examples/fictional-week/) 是一份完整示例（人物、事件全部虚构，含盲审、交叉审阅、汇总与台账），照着它的格式产出你自己的第一周。
5. 事件、清单、台账的字段定义在 [schemas/](schemas/)；跑 `python scripts/validate.py`（需 `pip install jsonschema`）校验你的产出。

方法局限先说清：多模型盲审可以降低单一模型偏差，但不能保证结论客观正确（见协议第 10 节）。

## 目录说明

```
.
├── README.md                  # 本文件
├── LICENSE                    # MIT
├── CHANGELOG.md / CONTRIBUTING.md / SECURITY.md
├── docs/
│   ├── protocol.md / protocol.en.md        # 协议（中/英）
│   └── architecture.md / architecture.en.md # 架构（中/英）
├── prompts/                   # 六个角色提示词模板
│   ├── collector.md / orchestrator.md / classifier.md
│   └── weekly-writer.md / blind-reviewer.md / cross-review.md
├── schemas/                   # event / weekly-events / manifest / run-ledger
├── scripts/validate.py        # 校验脚本（CI 同步运行）
├── tests/                     # 故意失败用例
└── examples/fictional-week/   # 完全虚构的完整示例周
    ├── events.json / manifest.json / run-ledger.json
    ├── weekly-journal.md（v2）/ weekly-journal-v1.md（superseded）
    └── self-observation.md / blind-analysis.md / cross-review.md / digest.md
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
