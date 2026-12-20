# Tests

`fixtures/` 下每个 `invalid-*` 目录都是**故意失败**的用例，各自只破坏
一条规则，校验器对它必须返回非零退出码，以此证明校验机制真的能抓住
问题，而不是永远绿灯：

- `invalid-week/`：event_ref 重复、同类产物两个 current、manifest
  引用不存在/越界的文件。
- `invalid-digest-no-cross-review/`：正式汇总（current 且非 partial）
  没有有效的 current 交叉审阅。
- `invalid-superseded-by/`：`superseded_by` 指向不存在的同类版本。
- `invalid-iso-week/`：`week` 与周期日期不一致（非该 ISO 周的
  周一至周日）。
- `invalid-manifest-ref-escape/`：manifest 引用越出存档目录
  （文件在目录外真实存在也拒绝）。
- `invalid-manifest-ref-directory/`：manifest 引用指向目录而非文件。
- `invalid-production-fictional/`：`environment=production` 与
  `fictional=true` 同时出现。

本地运行：

```bash
pip install jsonschema
python scripts/validate.py    # 正常示例 + 逐个断言全部故意失败用例被拒绝
python scripts/validate.py --example tests/fixtures/invalid-iso-week   # 单个用例：应失败
```
