# v0.9.1 Release Notes（外审返修 + 合规收口）

## What's new

MS Copilot 外审（2026-12-29，jacky 转交）P0×6 + P1×18 + P2 全采纳；另落地 jacky 2026-12-29 两项合规拍板（A 快照撤出公开仓 / B 版权内容泛化）。逐条裁定记录见 kanban 卡 t_91fe6161。

- 章节可信度三分口径：§0/§1/§5 为 [DOC]/[MEAS] 可安全使用；§2/§3/§4 反漂移与版权系 4.5 实证外推，4.0 上待验证。
- 编辑修复成本口径重写（官方价格页两路径实算）：生成任务含待编辑视频按 ×2 计费（4.0 720p = 6 积分/5s，比全新生成 5 积分还贵）；专用多模态编辑端点 `/v1/videos/multi-elements` = 3积分/5s@720p（约束多：5s/10s、单任务 1–2 图、prompt ≤2500 字符，多角色适用性待探针）。
- 接线写死：多角色+尾帧只能走 API omni（`last_frame` + 全部 `refer_image`；CLI omni_ref_video 无首尾帧槽位，2026-12-29 实测）；分段接力必须走 omni；新增 **Canonical commands** 节（CLI 全参数模板 / API contents JSON 样例 / inputs 日志对照样例 / 引用语法四写法对照表）。
- 流程：价格探针挪 Gate B 后（Step 6 入口执行）；Gate D = Step 7；修复挪至 Step 8 且修复片重过 Gate D；v1.0 门改两步（10s 接线 + 30s 漂移），通过标准（逐角色人工身份打分 + 人数零重复）事先写入 SKILL。
- 证据分级全面校准（P1×10 + 标注口径），全文标注重算；4.0 提示词长度上限补齐（纯 EN 26k / 纯非 EN 11k，与 Flash 同口径 [DOC omni-api L102]）。
- **合规 A**：官方快照（12 份）自本版起不入库（本地保留，证据链不丢）；`docs/official-snapshots/fetch.sh` 提供与文件一一对应的官方 URL 重抓命令（抓取日期 2026-12-28/29）。
- **合规 B**：版权规避内容改写为平台中立通用原则；实证触发词与损失细节移入不入库的 `docs/private-notes-ip-probes.md`；`docs/release.md` 内部运维措辞泛化，并新增红线——每张改动卡合入 main 前须有一张 verifybot 验收卡 PASS，无验收卡不得发布。

## Notes

- push / tag / release 留维护者在场回合执行（见 `docs/release.md`）；本版本先落本地 commit。
- 版本单一真源 = `SKILL.md` frontmatter `version:`（0.9.1）。
- 姊妹仓：kling45-workflow v1.2.0（方法论/模板/QC 工具上游）。
