import unittest
from tianzhuan import Edict, TamperError, seal_edicts, verify_edicts

class T(unittest.TestCase):
    def test_multiline_compile_preserves_order(self):
        e = Edict()
        ins = e.compile("巡查 巡检台\n采集 十城 \n\n入库 成果")
        self.assertEqual([i["seq"] for i in ins], [1, 2, 3])          # 空行不占序号
        self.assertEqual([i["verb"] for i in ins], ["巡查", "采集", "入库"])
        self.assertEqual([i["object"] for i in ins], ["巡检台", "十城", "成果"])

    def test_unknown_verb_rejected(self):
        e = Edict()
        with self.assertRaises(ValueError) as cm:
            e.compile("胡来 天下")
        self.assertIn("未知动词", str(cm.exception))

    def test_empty_object_rejected(self):
        e = Edict()
        with self.assertRaises(ValueError) as cm:
            e.compile("体检")
        self.assertIn("对象为空", str(cm.exception))

    def test_render_roundtrip(self):
        e = Edict()
        text = "生长 金匮\n上报 体系总控 when 2026-11-02T08:00\n体检 全域"
        ins = e.compile(text)
        self.assertEqual(e.render(ins), text)                          # 往返一致
        # 反向：先编译再渲染再编译，仍得同一指令序列
        again = e.compile(e.render(ins))
        self.assertEqual(again, ins)

    def test_when_validated(self):
        e = Edict()
        ok = e.compile("上报 成果 when 2026-11-02")
        self.assertEqual(ok[0]["when"], "2026-11-02")
        with self.assertRaises(ValueError):
            e.compile("上报 成果 when 十一月初二")

    def test_describe_stage(self):
        d = Edict().describe()
        self.assertEqual(d["name"], "tianzhuan")
        self.assertEqual(d["stage"], "m1")

    def test_seal_deterministic(self):
        e = Edict()
        ins = e.compile("巡查 巡检台\n入库 成果")
        self.assertEqual(seal_edicts(ins), seal_edicts(e.compile("巡查 巡检台\n入库 成果")))

    def test_seal_sensitive_to_every_field(self):
        e = Edict()
        base = e.compile("上报 成果 when 2026-11-02")
        self.assertNotEqual(seal_edicts(base), seal_edicts(e.compile("上报 成果")))
        self.assertNotEqual(seal_edicts(base), seal_edicts(e.compile("上报 成果 when 2026-11-03")))
        self.assertNotEqual(seal_edicts(base), seal_edicts(e.compile("入库 成果 when 2026-11-02")))

    def test_verify_ok_silent(self):
        e = Edict()
        ins = e.compile("生长 金匮\n体检 全域")
        seal = seal_edicts(ins)
        self.assertIsNone(verify_edicts(ins, seal))                  # 未篡改静默通过

    def test_verify_tamper_object_raises(self):
        e = Edict()
        ins = e.compile("入库 成果")
        seal = seal_edicts(ins)
        tampered = [dict(ins[0], object="私果")]
        with self.assertRaises(TamperError):
            verify_edicts(tampered, seal)

    def test_verify_tamper_seq_raises(self):
        e = Edict()
        ins = e.compile("巡查 巡检台\n入库 成果")
        seal = seal_edicts(ins)
        tampered = [dict(ins[0]), dict(ins[1], seq=3)]               # 改序号也算篡改
        with self.assertRaises(TamperError):
            verify_edicts(tampered, seal)

    def test_verify_wrong_seal_raises(self):
        e = Edict()
        ins = e.compile("体检 全域")
        with self.assertRaises(TamperError):
            verify_edicts(ins, seal_edicts(e.compile("体检 别域")))

    def test_verify_append_delete_detected(self):
        e = Edict()
        ins = e.compile("巡查 巡检台")
        seal = seal_edicts(ins)
        grown = ins + e.compile("生长 金匮")                          # 封印后私增指令
        with self.assertRaises(TamperError):
            verify_edicts(grown, seal)

    def test_seal_empty_edict(self):
        e = Edict()
        ins = e.compile("\n\n")
        self.assertEqual(ins, [])
        self.assertIsNone(verify_edicts([], seal_edicts([])))

if __name__ == "__main__":
    unittest.main()
