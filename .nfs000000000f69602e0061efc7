#!/usr/bin/env python3
"""天篆 CLI —— 编译、渲染、封印、验签一条龙。

用法：
    python3 tianzhuan_cli.py self   # 六项自检断言
    python3 tianzhuan_cli.py demo   # 演示：使命编译成指令册并封印验签
"""
import sys

from tianzhuan import Edict, TamperError, seal_edicts, verify_edicts

SAMPLE = "巡查 巡检台\n采集 十城\n上报 体系总控 when 2026-12-02T08:00"


def demo() -> None:
    e = Edict()
    ins = e.compile(SAMPLE)
    print("== 编译结果 ==")
    for i in ins:
        print(f"  #{i['seq']} {i['verb']} {i['object']}"
              + (f" (when {i['when']})" if i["when"] else ""))
    seal = seal_edicts(ins)
    print(f"== 指令册封印 == {seal[:16]}…")
    verify_edicts(ins, seal)
    print("== 验签 == 通过，台账与封印一致")


def self_test() -> None:
    e = Edict()
    # 1. 描述：定名与角色
    d = e.describe()
    assert d["name"] == "tianzhuan" and d["stage"] == "m1", d
    # 2. 编译：保序编号，空行不占序号
    ins = e.compile(SAMPLE + "\n\n")
    assert [i["seq"] for i in ins] == [1, 2, 3], ins
    assert ins[2]["when"] == "2026-12-02T08:00", ins[2]
    # 3. 渲染往返一致
    assert e.compile(e.render(ins)) == ins
    # 4. 未知动词拒绝
    try:
        e.compile("胡来 天下")
        raise AssertionError("未知动词未被拒绝")
    except ValueError as ex:
        assert "未知动词" in str(ex), ex
    # 5. 非法 when 拒绝
    try:
        e.compile("上报 成果 when 十一月初二")
        raise AssertionError("非法 when 未被拒绝")
    except ValueError as ex:
        assert "when" in str(ex), ex
    # 6. 封印验签：未篡改静默、篡改现形
    seal = seal_edicts(ins)
    assert verify_edicts(ins, seal) is None
    try:
        verify_edicts([dict(ins[0], object="私台")], seal)
        raise AssertionError("篡改未现形")
    except TamperError:
        pass
    print("self: 6/6 assertions passed")


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "demo"
    if mode == "self":
        self_test()
    else:
        demo()
