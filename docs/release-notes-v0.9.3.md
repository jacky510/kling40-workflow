# v0.9.3 Release Notes（本地预置稿，随发布使用）

> **历史冻结提示（v0.10.3 加注）**：历史冻结 + 单一真源——已发布文件一律不再回改；本文件内数值为发布时口径（本稿 730 灵感值为 v0.9.3 时代上限），现行值以 SKILL.md 为准。

## What's new（v0.9.1 → v0.9.3 累计）

v0.9.0 首发后经 **MS Copilot 外审（32 条发现）+ 七轮独立复验（追加 16 项）** 全部闭环，全程 0 灵感值 / 0 生成调用。

### v0.9.1 — Copilot 外审返修
- P0×6：章节口径修正（§0/§1/§5 为 [DOC]/[MEAS] 主背书，§2/§3/§4 反漂移与版权部分标注为 4.5 实证外推）；Step 12 去「4.0-exclusive」；编辑修复成本口径按官方价格页实算（编辑=输入视频公式 ¥0.6/s×output×2，不必然比重生成便宜）；多角色+尾帧/分段接力接线写死 omni 端点（API 含 last_frame 槽位，CLI omni_ref_video 无首尾帧槽位 [MEAS]）；新增 **Canonical commands** 节（CLI 全参数模板 + API contents 样例 + 引用语法对照表）
- P1×18：证据分级降级 11 处（[HYPOTHESIS]/[EXT]/[UNVERIFIED on 4.0]/[FIELD on 4.5]）；流程 8 项（探针挪 Gate B 后、Gate D=Step 7、API/CLI ID 互通 [UNVERIFIED] 入探针清单、v1.0 门改两步 10s 接线+30s 漂移且事先写死通过标准、GUARD LINE 清理等）
- 合规（拍板）：12 份官方快照撤出公开仓（fetch.sh 入库可复现）；§3/§8 版权规避内容改写为平台中立原则，具体探针数据撤至不入库私有笔记

### v0.9.2 — 验收返修 F-A~F-F
- Canonical commands 可执行化（hdr=none/imageCount=1/elements JSON/--image 槽位）；HDR 增量单价 1080p/4K 互换订正；fetch.sh 可复现性（part1 不可覆盖）；证据分级 ×11；凭据抽查命令写回；§1 日期统一；版本收口

### v0.9.3 — G-1 + 归因订正 + manual 全量重抓
- **G-1（P1）**：Canonical 块 10 生成参数补 `--` 前缀——修前三件套实证照抄会 prompt 污染/elements 静默丢弃/画幅回落 auto；修后发布包真实 parseFlags 复跑 positional=[]、flags 10/10
- manual 快照 **50000 字符截断缺陷修复**：curl 全量重抓 82883 B/1169 行 LF（sha256 30e24d79…，重抓两次逐字节一致），补齐 §7.2/§8/§9/§10 共 253 行，覆盖率 86.8%→100%；§7 行号引用复核未位移
- fetch.sh 归因三轮订正（包装层 vs 截断 vs 行尾三因分离，以字节级实测坐实）；part1/elements-api 截断事实落档

## Validation

- 七轮独立复验全部闭环（每轮含证伪腿；不采信实现方自述，交叉使用发布包源码复跑 / `kling omni_ref_video --help` 实时声明 / 三腿 sha256 互证）
- 未验证欠账（v1.0 门，需烧值待批准）：omni_ref_video 10s 接线探针（~100 灵感值）→ 30s 漂移探针（`--imageCount 2` 双条 ≈600 灵感值：60 输出秒 × 10 灵感值/s，与门内 30s×2 主跑一致）——三项合计 30（3s 探针）+ 100 + 600 = **730 灵感值**，与 SKILL.md §4 停止规则上限可对账，通过标准已预先写死（逐角色身份人工打分 + 人数零重复）；Flash 汇率/首帧探针；API 与 CLI 账号 ID 互通性

## Notes

- 质量状态仍为 draft（v1.0 门=上述实测）；姊妹仓 [kling45-workflow](https://github.com/jacky510/kling45-workflow) v1.2.0。
- 完整变更明细见 [CHANGELOG.md](CHANGELOG.md)；发布纪律见 [docs/release.md](docs/release.md)。
