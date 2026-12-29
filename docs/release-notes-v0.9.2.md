# v0.9.2 Release Notes（verifybot 复验返修 F-A~F-F）

> 补记说明：本文件于 v0.9.3 返修（卡 t_f2ccfcbf）时补齐——0.9.2 为纯修复版，CHANGELOG 已披露、当时未单独立 release notes。逐条裁定记录见 kanban 卡 t_d438b7a1 / 验收卡 t_e7ab182d。

## What's new

verifybot 独立复验 6 项发现全部返修：

- **F-A（P1）**：§4 Canonical commands 块取值与槽位修正——`hdr=none`、`imageCount=1`（语义=每请求视频条数 1–4）、`elements` 改 JSON 数组、伪 `inputs:` 行改真实 CLI 槽位 `--image` 并补续行 `\`。（注：本版参数语法仍有残留缺陷——生成参数为裸 `name=value`，会落入已发布 CLI 解析器的 `positional`，于 v0.9.3 补 `--` 前缀修正。）
- **F-B（P2）**：§1 HDR 增量单价写反订正：**1080p +¥0.3/s · 4K +¥0.5/s**（源 docs/official-snapshots/kling-pricing-video.md L62）。
- **F-C（P2）**：fetch.sh 可复现性收口——part1 不可重抓（重抓=全文覆盖历史部分抓取）并跳过；multi-elements 改 PART A+B 拼接；§9 索引注明 manual 为 HTML 包裹版 / elements 为人工整理版。
- **F-D（INFO）**：0.9.1 条目「证据分级×10」→×11；「observed (n=1 per probe)」表述订正。
- **F-E（INFO）**：release.md 红线 3 写回可执行凭据抽查命令 `git grep -niE "bearer [a-z0-9]{20,}"`。
- **F-F（INFO）**：§1 标题抓取日期统一 2026-12-28/29。

## Notes

- push / tag / release 留维护者在场回合执行（见 `docs/release.md`）；本版本落本地 commit（e4723aa）。
- 版本单一真源 = `SKILL.md` frontmatter `version:`（0.9.2）。
