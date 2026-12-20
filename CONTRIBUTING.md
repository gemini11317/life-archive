# Contributing / 参与贡献

Thanks for your interest in Life Archive. This repository is a protocol
and template set, not an application: contributions that sharpen the
protocol, schemas, prompts, examples, and validation are welcome.

感谢你关注「人间存档」。本仓库是一套协议与模板，不是应用程序；欢迎
改进协议、schema、提示词、示例与校验的贡献。

## Principles / 原则

- **Protocol first / 协议优先.** Behaviour changes start as protocol
  changes. If a contribution changes what roles may do, what files mean,
  or what gates apply, update `docs/protocol.md` /
  `docs/protocol.en.md` (and `docs/architecture*.md` where relevant) in
  the same pull request, and explain why. Code or prompts that quietly
  diverge from the protocol will not be merged.
  行为变更先从协议变更开始。若贡献改变了角色边界、文件含义或就绪门，
  请在同一 PR 中同步更新中英文协议（及相关架构文档）并说明理由；
  与协议悄悄不一致的代码或提示词不会被合并。
- **Model- and storage-agnostic / 模型与存储无关.** Do not hard-code a
  specific model vendor, cloud drive, or presentation tool as required.
  Name concrete products only as reference implementations, and keep the
  role boundaries substitutable.
  不要把某个模型厂商、云盘或展示工具写成必需；具体产品只能作为参考
  实现出现，角色边界必须可替换。
- **Examples must be fictional / 示例必须虚构.** Every example, fixture,
  and test case must use invented data, marked
  `environment=test` with `fictional=true` (or another explicit test
  marker). Never commit real journal entries, real names, contact
  details, addresses, credentials, tokens, or device identifiers — not
  even redacted excerpts of real data.
  所有示例与测试用例必须使用虚构数据，并带 `environment=test` 与
  `fictional=true`（或其他明确 test 标记）。绝不提交真实周记、真实
  姓名、联系方式、地址、凭据、令牌或设备标识——脱敏摘录也不行。

## Before you submit / 提交前

1. Run the validator and make sure it passes:
   运行校验脚本并确保通过：

   ```bash
   python scripts/validate.py
   ```

2. If you changed a schema, check `schema_version` handling: breaking
   changes bump the major version, schema `$id`s carry the version
   segment, and old data still validates against its declared version.
   若改动 schema，检查 `schema_version`：破坏性变更升主版本，schema
   `$id` 含版本段，旧数据按其声明版本仍可校验。
3. If you added an example or fixture, confirm it is fully fictional and
   correctly marked as test data. Deliberately failing cases belong with
   the validator's negative tests and must fail for the stated reason.
   若新增示例或 fixture，确认其完全虚构且 test 标记正确；故意失败的
   用例应放在校验器的负例中，并因所述原因失败。
4. Update `CHANGELOG.md` under Unreleased, and keep Chinese and English
   docs in sync for any rule change.
   在 `CHANGELOG.md` 的 Unreleased 下记录变更；规则变更须同步中英文
   文档。

## Pull request flow / PR 流程

1. Fork the repository and create a topic branch.
   Fork 仓库并创建主题分支。
2. Make focused changes: one protocol rule, schema, or doc improvement
   per PR where practical. 保持改动聚焦：尽量一个 PR 只做一件事。
3. Describe what changed, which protocol section it touches, and how you
   validated it (including the `validate.py` result).
   说明改了什么、涉及协议哪一节、如何验证（含 `validate.py` 结果）。
4. Expect review on protocol consistency, privacy impact, and
   model/storage neutrality before style.
   评审优先看协议一致性、隐私影响与模型/存储中立性，其次才是风格。

## Privacy red lines / 隐私红线

- No real personal data in code, docs, examples, issues, or PR
  descriptions. 代码、文档、示例、issue 与 PR 描述中不得出现真实个人
  数据。
- No credentials, tokens, subscription links, proxy configurations, or
  device serial numbers, ever. 绝不提交凭据、令牌、订阅链接、代理配置
  或设备序列号。
- Test/fictional data must never be presented as, or mixed into,
  production data. test/虚构数据不得冒充或混入 production 数据。
- If you accidentally commit real data, say so immediately in the PR so
  it can be purged from history; do not quietly force-push over it.
  若误提交真实数据，立即在 PR 中说明以便从历史中清除，不要悄悄
  force-push 掩盖。

For security or privacy vulnerabilities, see [SECURITY.md](SECURITY.md)
instead of opening a public issue.
安全或隐私漏洞请见 [SECURITY.md](SECURITY.md)，不要开公开 issue。
