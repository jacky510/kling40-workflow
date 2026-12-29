# kling40-workflow

**Kling 4.0 / 4.0 Flash 多人真人写实短片管线（v0.9.3，draft 质量状态）。** 完整工作流定义见 [SKILL.md](SKILL.md)。

- **状态**：Draft——§0/§1/§5（模型事实/计费/提示词架构）为 [DOC]/[MEAS] 背书可安全使用；§2/§3/§4 反漂移与版权部分系 4.5 实证外推到 4.0，v1.0 前须通过正确接线的多角色实测。
- **证据分级**：全文每条结论标注 [DOC]（官方文档）/ [MEAS]（CLI 实测）/ [FIELD]（真实生成跑）/ [UNVERIFIED]（未验证）。

## 姊妹仓关系

- 上游：**kling45-workflow**（v1.2.0）@ `~/Projects/kling45-workflow`——方法论（12 阶段 / 4 质量门管线）、模板（§6）、QC 工具均继承自该仓，本仓是其在 Kling 4.0 / Flash 上的适配草稿。
- 4.5 Preview 长镜头单角色管线 → kling45-workflow；4.0 多角色身份锚定管线 → 本仓。
- 本仓发布纪律对齐上游 `docs/release.md`（简版）：无人值守禁 push/tag/release，push 与 release 须 jacky 在场回合执行。

## 目录

- `SKILL.md` — 工作流正本（版本真源 = frontmatter `version:`）
- `docs/official-snapshots/` — 12 份 klingai.com 官方文档快照（DOC 证据链，抓取于 2026-12-28/29）。**自 v0.9.1 起不入库**（本地保留）；重抓脚本 `docs/official-snapshots/fetch.sh`，URL 与文件一一对应
- `docs/private-notes-ip-probes.md` — 版权探针私有实测笔记（不入库，本地保留）
