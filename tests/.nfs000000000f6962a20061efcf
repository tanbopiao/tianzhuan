# 回归册 · tianzhuan

## R1 封印面须覆盖全字段
封印指纹必须覆盖指令的 seq、verb、object、when 全部字段：任何一处增删改（含改序号、改 when、封印后私增指令）都须验签现形抛 TamperError。回归：test_seal_sensitive_to_every_field、test_verify_tamper_seq_raises、test_verify_append_delete_detected。

## R2 验签未篡改须静默
verify_edicts 对与封印一致的指令册必须静默通过（返回 None），不生成事件、不抛异常；只有篡改才现形。回归：test_verify_ok_silent、test_seal_empty_edict。

## R3 编译器契约回归
未知动词与非法 when（非 ISO 8601）须在编译期拒绝并指明行号；空行不占序号；render 往返与编译结果一一对应。回归：test_unknown_verb_rejected、test_when_validated、test_render_roundtrip、test_multiline_compile_preserves_order。
