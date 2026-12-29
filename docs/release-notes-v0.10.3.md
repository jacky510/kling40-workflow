# v0.10.3 Release Notes（P2 收口：Canonical 画幅占位符化 + 历史 notes 冻结提示）

## What's new（v0.10.2 → v0.10.3）

- **P2-1**：Canonical 模板 A/B（CLI 与 API JSON）的 16:9 硬编码改 `<按交付规格>` 占位（4 处合法钉住行保留——验收门 16:9 不变）；与 §4 适配表「画幅按交付规格」完全对齐。
- **P2-2**：v0.9.3 / v0.9.4 两份历史 notes 各加 1 行顶部冻结提示（历史数值为当时口径；失效指针句逐字节未动，由声明覆盖）。

## Validation

- verifybot 独立验收 7 组判据全落位（16:9 硬编码 0 命中、按交付规格 3→6 处、三句指针句逐字节未动）。

## Notes

- 质量状态 draft；现行预算真源：SKILL.md §4——v0.10.1 起 **1,490 灵感值**（含各步主跑重跑 1 次与 imageCount 2 探针）。
- 姊妹仓：[kling45-workflow](https://github.com/jacky510/kling45-workflow)。
