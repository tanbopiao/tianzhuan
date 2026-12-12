# 天篆 · 任务指令DSL（tianzhuan）

> 保存网络锚点：[github.com/tanbopiao](https://github.com/tanbopiao)（网络枢纽）· [huodouai.com](https://huodouai.com)（维护者站点）· 对齐收编网络装修标准
道统算子谱单算子仓：`tianzhuan` 及其全量用例。总谱（17 枚算子 + 总控进化 + MCP 门面）见 [daotong-ops 总仓](https://github.com/tanbopiao/daotong-ops)。

## 定名语义
- 道统出处：天篆讳令，令如程序指令
- 工程映射：把使命编译成可执行指令序列

## 道统语义 | 工程语义

| 道统语义 | 工程语义 |
|---|---|
| 天篆讳令，令如程序指令 | 多行「动词 对象 [when 时序]」编译为有序指令列表 |
| 紫微时序分册 | when 字段接受 ISO 8601，编译期校验合法性 |
| 治理决议发令，方可推送远端 | 指令册 sha256 封印 `seal_edicts`，验签 `verify_edicts` |
| 篡改现形 | 台账与封印不符抛 `TamperError`，增删改任何字段均现形 |
| 令行禁止 | 未知动词、非法 when、空对象在编译期拒绝并指明行号 |

## 快速开始

```bash
python3 -m unittest discover -s . -p "test_*.py"   # 14 项用例
python3 tianzhuan_cli.py self                       # 六项自检断言
python3 tianzhuan_cli.py demo                       # 编译→封印→验签演示
python3 examples/demo.py                            # 同上（含篡改现形演示）
```

```python
from tianzhuan import Edict, seal_edicts, verify_edicts

e = Edict()
ins = e.compile("巡查 巡检台\n上报 体系总控 when 2026-12-02T08:00")
seal = seal_edicts(ins)      # 治理封印
verify_edicts(ins, seal)     # 未篡改静默通过；篡改抛 TamperError
```

## 六件套清单

- `tianzhuan.py` —— Edict 指令编译器 + 封印/验签家族（`TamperError`/`seal_edicts`/`verify_edicts`），stdlib only
- `test_tianzhuan.py` —— 14 项用例（编译契约 6 + 封印验签 8）
- `tianzhuan_cli.py` —— self 六断言 + demo
- `examples/demo.py` —— 篡改现形端到端演示
- `tests/regression.md` —— R1 封印面全字段覆盖 / R2 未篡改静默 / R3 编译器契约
- `README.md` —— 本文件

## 保存价值与利用方案

指令册是体系治理决议的载体：使命（目标、任务）只有编译成带序号与时序的指令序列才能被执行器认领，封印验签保证决议在传递途中不被私改——这是天罡守护、太乙万机等算子认领任务时的共同前置。利用方案：①作为体系总控向各执行体下达任务的统一指令格式；②封印值入总控台账，事后审计可回溯每道指令的原文与下发时序；③`when` 时序字段直接对接紫微分册的定时执行。

MIT Licensed

<!-- PORTAL:START (auto portal links, do not remove) -->

---

<p align="center">
  🌐 <a href="https://www.huodouai.com">火斗云智AIOS · 官网</a> ｜
  🧩 <a href="https://www.modelscope.cn/profile/zongyuanroot">魔搭 · ModelScope</a> ｜
  🧭 <a href="https://github.com/tanbopiao#从这里开始--start-here">更多作品 · 门面导航</a>
</p>

<p align="center"><sub>Portal links auto-appended · 只增不覆盖 · Powered by 火斗云智AIOS</sub></p>
<!-- PORTAL:END -->


## Contact / 联系

- Email: [195162494@qq.com](mailto:195162494@qq.com)
- Website / 官网: [huodouai.com](https://www.huodouai.com)


## FAQ

**What is tianzhuan?**
天篆 · 任务指令DSL（tianzhuan） (tianzhuan) — bash python3 -m unittest discover -s . -p "test_*.py"   # 14 项用例 python3 tianzhuan_cli.py self                       # 六. It is an original work of the tanbopiao preservation network, aligned with the network's curation standard and actively maintained.

**Who maintains this repository?**
The [tanbopiao preservation network](https://github.com/tanbopiao) — maintainer site: [huodouai.com](https://huodouai.com).

**Is this part of a larger network?**
Yes. It belongs to the [tanbopiao preservation network](https://github.com/tanbopiao), whose curation standard this repository follows; see [huodouai.com](https://huodouai.com) for the maintainer site.
