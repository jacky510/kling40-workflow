# v0.9.4 Release Notes（第四轮外审返修 + verifybot 七轮复验）

## What's new（v0.9.3 → v0.9.4）

- **第四轮外部评审 32+3 条发现全闭环**（P0-2/3/4 + P1×8 + P2×6 + 合规两项），另经 verifybot 七轮独立复验追加闭环 16 项（含 G-1 Canonical 命令可执行化、F-1 预算口径对齐、§5.1 出处标注精度）。全程 0 灵感值 / 0 生成调用。
- **Canonical commands 重写**：拆模板 A（默认，仅参考图，无占位符）/ 模板 B（Elements，[UNVERIFIED — 依赖 API/CLI 账号 ID 互通]）；节头标注 `[MEAS-parse only]`——仅验证参数可解析，服务端接受度列入 10s 实测门；「正确 inputs 日志」样例标注为推断样例。
- **CLI 分段边界=硬切**写死（Step 4 分镜即定切点；尾帧抽帧接力仅 API 路径）；多角色+尾帧只能走 API omni 端点（CLI 无首尾帧槽位 [MEAS]）。
- **API 路径降级为参考**并补齐六细节（端点/轮询/鉴权/图片托管/积分池/voice 绑定）；`v1.0 验收只覆盖 CLI + 参考图路径`。
- **v1.0 acceptance gate 八要素写死**：评分（1–5，每时间点 ≥4）/ 双评审取低 / 剧本预存档含压力拍 / 30s `--imageCount 2` 双过 / 五检查项 / 零 IP / 仅 CLI+参考图 / 停止规则（各限重跑 1 次，总上限 730 灵感值）。
- **快照方案补强**：快照不入库 + fetch.sh 增至 13 份（补 voice-customization）；§9 新增 13 行 sha256 完整性清单；行号引用锚点化说明；elements-api 人工整理版定性；part1/voice 标不可复现。
- **§5.1 外部实践学说**（[EXT]）：4.0 多参考选角五规则、提示词顺序与 ≤8000 tokens 预算、4.5 不迁移技巧清单、跨代一句话学说——出处标注经两轮精度返修，全部可核到官方原文行号。
- **定位扩展（jacky 令）**：仓定位从「多人真人写实短片」扩为「除歌舞剧外全类型视频制作」；多人身份锚定保留为旗舰学说。双语 README（EN 主版 + zh-CN）重写。
- **公开仓门面**：动态 GIF banner 双份（12+6b 阶段 / 4 道闸，工具改编自 kling45-workflow 并注明来源）、status-v0.9 draft 徽章、camo `?v=` 防缓存入发布检查单。

## Validation

- verifybot 七轮独立复验全部闭环（发布包真实 parseFlags 三件套、13/13 快照 sha256 独立重算、证伪腿 12 项改前基线全红等）。
- 未验证欠账（v1.0 门，烧值待批准）：omni_ref_video 10s 接线探针（~100 灵感值，含服务端参数接受度与 inputs 真实格式确认）→ 30s×2 漂移探针（~600 灵感值）；Flash 汇率/首帧探针。

## Notes

- 质量状态 draft；公开仓为干净单历史镜像（开发历史留存私有存档，2026-12-29 合规拍板）。
- 姊妹仓：[kling45-workflow](https://github.com/jacky510/kling45-workflow)（4.5 Preview 单人长镜头管线）。
