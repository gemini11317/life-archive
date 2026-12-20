# Tests

- `fixtures/invalid-week/` 是**故意失败**的用例：event_ref 重复、同类产物两个
  current、manifest 引用不存在的文件。校验器对它必须返回非零退出码，
  以此证明校验机制真的能抓住问题，而不是永远绿灯。

本地运行：

```bash
pip install jsonschema
python scripts/validate.py                       # 正常示例：应全部通过
python scripts/validate.py --example tests/fixtures/invalid-week   # 应失败
```
