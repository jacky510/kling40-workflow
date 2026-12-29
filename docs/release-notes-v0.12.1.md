# Release notes — v0.12.1（2026-12-29）

> 冻结声明适用：本文件发布后原文不可改，只允许追加带日期的 errata。

## Changed — 双语 README 按 kling45-workflow 首页标准重写（六元素 + 诚实状态框架）

- `README.md` / `README.zh-CN.md` 按维护者定令对照公开姊妹仓 kling45-workflow 首页重写，六元素逐一对齐：① 一句话身份 hero；② 「不只是提示词合集」差异段；③ Three things（12+6b 步流程 + 4 门含 Rule 0 与 290 灵感值接线事故 / 类型适配表六类×三层 / 证据分级 + 快照完整性治理）；④ Quick start 双路径 + 宿主能力矩阵；⑤ 适用边界与实测参数表；⑥ 端到端验证 + 声明 + 文档表。原「核心学说速览 / 状态 / 目录 / 姊妹仓关系」内容并入新结构，无信息删除。
- **诚实纪律**：45 首页第三节「三件事，全部实测」的措辞不照抄——40 多人学说未实测，全篇采用「documents battle-tested / doctrine awaiting field validation」框架；类型适配表未实测行逐行标 [UNVERIFIED]；明写「本仓目前没有 AI 生成样片」。
- 工具直用命令全部按各工具实际 argv 签名核对（storyboard_svg / video_qc / assemble_final / title_overlay / segment_chain / smoke_test）。
- 重写中自查订正一处事实错误：4.0 分辨率实为生成时选择（720p/1080p/4K，HDR 需 1080p/4K）、无草稿→升档管线（该管线属 4.5 Preview）。

## 其他

- 版本 +0.0.1（0.12.0 → 0.12.1）；banner 双份随版重生成（`?v=v0.12.1`）；ROADMAP 双语 Status 行随版。
- **纯文档版本**：0 灵感值，零网络生成，未实测未生成；工具与模板零改动。

## 已知限制（承 v0.12.0，未变化）

- 多人锚定学说尚待 v1.0 门实测（预算 1,490 灵感值待批）；非旗舰类型标 [UNVERIFIED — doctrine 未实测]。
- video_qc 画幅 assert 未实现（SKILL §7 + ROADMAP 登记，v1.0 gate 前置项）。
