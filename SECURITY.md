# Security Policy / 安全政策

## Privacy boundary / 隐私边界

Life Archive is designed around a simple boundary: raw material and full
evidence stay in the owner's private storage; only privacy-filtered,
de-identified summaries may reach a classifier model; archive files are
private by default and are not shared; test/fictional data never enters
production digests or the presentation layer. The full checklist is in
section 5 of [docs/protocol.en.md](docs/protocol.en.md)
([中文版](docs/protocol.md)).

「人间存档」的边界很简单：原始素材与完整证据只留在所有者的私有存储
中；只有隐私过滤后的去标识化摘要可以到达分类模型；存档文件默认私有、
不共享；test/虚构数据永不进 production 汇总与展示层。完整清单见
[docs/protocol.md](docs/protocol.md) 第 5 节
（[English](docs/protocol.en.md)）。

## What this repository does and does not enforce / 协议保护与技术强制的区别

This repository is a **protocol and template set**. It provides rules,
schemas, prompt templates, fictional examples, and a validation script
that checks file structure and markers.

本仓库是一套**协议与模板**：提供规则、schema、提示词模板、虚构示例，
以及检查文件结构与标记的校验脚本。

It does **not** provide, and must not be mistaken for providing:

它**不提供**以下能力，也不应被误认为提供：

- Permission enforcement or access control over your files or accounts.
  对你的文件或账号的权限强制与访问控制。
- Encryption at rest or in transit for your archive.
  存档的静态或传输加密。
- Any guarantee that a model provider will not retain, log, or train on
  data you send it. 任何关于模型供应商不会留存、记录或用你发送的数据
  训练的保证。
- Any guarantee that an AI following these prompts will never leak,
  fabricate, or misclassify. Prompt and protocol rules reduce risk; they
  are not a sandbox. 任何关于遵循这些提示词的 AI 永不泄漏、编造或误
  分类的保证。提示词与协议规则降低风险，但不是沙箱。

In other words, the protocol protects you only to the extent that the
participants follow it and your deployment enforces the rest. **Actual
security depends on the deployer's storage** (who can read the private
directories, backups, sharing settings, encryption) **and on the model
providers chosen** (their data-retention and training policies, region,
and account security). Review both before putting real material into any
deployment, and keep credentials, tokens, and precise identifiers out of
material sent to any model, per the protocol's privacy checklist.

换句话说，协议的保护程度取决于参与者是否遵守，以及部署者是否把其余
部分真正强制执行。**实际安全取决于部署者的存储**（谁能读私有目录、
备份、共享设置、加密）**与所选模型供应商**（数据留存与训练政策、
地区、账号安全）。在任何部署中放入真实素材前，请先审这两者，并按协议
隐私清单把凭据、令牌与精确标识挡在发给任何模型的内容之外。

The validator (`scripts/validate.py`) checks schema conformance and
test/fictional markers. Passing validation means files are well-formed
and correctly marked; it does not mean the contents are safe to share.

校验脚本（`scripts/validate.py`）检查 schema 符合性与 test/虚构标记。
校验通过只说明文件格式正确、标记无误，不代表内容可以安全共享。

## Reporting a vulnerability or privacy issue / 报告漏洞或隐私问题

Please report security vulnerabilities and privacy issues **privately**
through GitHub Security Advisories for this repository ("Security" tab →
"Report a vulnerability"), rather than in a public issue.

安全漏洞与隐私问题请通过本仓库的 GitHub Security Advisories **私下**
报告（「Security」标签页 →「Report a vulnerability」），不要开公开
issue。

- Do **not** paste real personal data, credentials, tokens, or excerpts
  of a real archive into a public issue, pull request, or discussion —
  and avoid including them in a private report too; describe the shape
  of the problem with fictional data instead.
  不要在公开 issue、PR 或讨论中粘贴真实个人数据、凭据、令牌或真实
  存档摘录；私下报告中也尽量避免，改用虚构数据描述问题形态。
- Include: the affected file or protocol section, what an attacker or a
  careless deployment could expose, and a fictional reproduction if
  possible. 请附：受影响的文件或协议章节、可能暴露什么、以及尽可能的
  虚构复现。
- If you find real personal data committed anywhere in this repository,
  report it privately the same way so it can be removed from history.
  若发现仓库中任何位置误提交了真实个人数据，同样私下报告，以便从
  历史中清除。

## Demo data is fictional / 演示数据为虚构

All example data in this repository — including everything under
`examples/` and any fixture used by the validator, including deliberately
failing cases — is fictional, invented for demonstration, and marked
`environment=test` with `fictional=true` or an equivalent explicit test
marker. Any resemblance to real people or events is coincidental. Demo
data must never be treated as, or merged into, a production archive.

本仓库全部示例数据——包括 `examples/` 下的一切，以及校验器使用的
fixture（含故意失败用例）——均为虚构、为演示而编造，并带
`environment=test` 与 `fictional=true` 或等效的明确 test 标记。如与
真实人物或事件雷同，纯属巧合。演示数据不得被当作或并入 production
存档。
