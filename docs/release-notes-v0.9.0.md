# v0.9.0 Release Notes（首发）

## What's new

kling40-workflow 首次公开发布：**可灵 4.0 / 4.0 Flash 多人真人写实短片生产工作流**（AI agent 技能文档，MIT）。

- 12 步流程 + 4 道质量门（A 剧本 / B 参考帧 / D 成片 QC / C 终审），改编自姊妹仓 kling45-workflow（4.5 Preview 长镜头管线）并适配 4.0 能力面。
- 核心学说：**Rule 0 接线规则**——多人身份锚定只存在于 omni_ref_video（refer_image 图片N/@id）与 Elements；`image_to_video` 的 first_image/keyframe 是像素帧/时间帧，不是身份参考（官方手册 L116 明令 + 本仓 290 灵感值事故实证）。
- 需求→选档决策表：超 20 秒 / 超 720p / 多人固定音色，占一条落 4.0，全不占落 Flash；身份锚定两档都完整，不构成选档理由。
- 官方七段式提示词架构 + case 9② 旗舰扩展段（ACTION TIMING / PHYSICS / LIGHTING / AUDIO / CHARACTER ACTING / STYLE / QUALITY / POSITIVE CONSTRAINTS）+ 关键帧三模板（首帧/首尾帧/尾帧）端点映射。
- 版权过滤学说：输出端扫描概率性、3s 探针二分法、知名商标台词规避原则（实测触发词与损失细节自 v0.9.1 起撤出公开仓，见私有笔记）。
- 全文证据分级标注：[DOC] 官方文档 / [MEAS] CLI 实测 / [FIELD] 真实生成 / [UNVERIFIED] 待探针——DOC 与 MEAS 冲突时 DOC 胜（2026-12-29 修正三处 4.5 Preview 旧实测口径）。
- 官方文档快照（`docs/official-snapshots/`）支撑 DOC 证据链，关键结论可回读快照原文核对（自 v0.9.1 起快照不入库，重抓脚本 `fetch.sh` 与官方 URL 一一对应）。

## Validation

- §0/§1/§5（模型事实/计费/提示词架构）：[DOC]+[MEAS] 背书，可安全使用。
- §2/§3/§4 反漂移与版权章节：一个项目周期（2026-12-28 五人会议室喜剧，4.5 Preview）实证外推到 4.0 + 一次接线事故复盘，强假设级。
- 待办（v1.0 门）：正确接线的 omni_ref_video 多角色实测、Flash 汇率与首帧探针、版权抽签概率积累。

## Notes

- 质量状态为 draft；v1.0 前须通过上述实测门。
- 姊妹仓：[kling45-workflow](https://github.com/jacky510/kling45-workflow)（4.5 Preview 单人长镜头管线，方法论/模板/QC 工具上游）。
- 本仓发布流程见 `docs/release.md`；版本单一真源 = `SKILL.md` frontmatter `version:`。
