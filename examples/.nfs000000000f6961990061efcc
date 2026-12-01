#!/usr/bin/env python3
"""示例：把一段使命编译成天篆指令册，封印后验签。"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from tianzhuan import Edict, TamperError, seal_edicts, verify_edicts  # noqa: E402


def main() -> None:
    e = Edict()
    mission = "巡查 巡检台\n采集 十城\n入库 成果\n上报 体系总控 when 2026-12-02T08:00"
    ins = e.compile(mission)
    print("使命原文：")
    print(mission)
    print("\n编译为指令册：")
    for i in ins:
        print(f"  #{i['seq']} {i['verb']} {i['object']}"
              + (f" (when {i['when']})" if i["when"] else ""))

    seal = seal_edicts(ins)
    print(f"\n治理封印：{seal}")
    verify_edicts(ins, seal)
    print("验签：通过，指令册与封印一致。")

    # 演示篡改现形：有人封印后私改对象
    tampered = [dict(ins[0], object="别台")] + ins[1:]
    try:
        verify_edicts(tampered, seal)
    except TamperError as ex:
        print(f"篡改现形：{ex}")


if __name__ == "__main__":
    main()
