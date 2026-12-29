# Release 纪律（简版）

> 对齐姊妹仓 kling45-workflow `docs/release.md`（正本）。本仓为 draft 仓，纪律从简，但红线不减。

## 红线

1. **无人值守禁 push / tag / release。** push 与 release 由维护者在场回合执行；看板/定时触发的无人值守回合被平台闸拦截属预期，勿绕路重试。
2. **版本单一真源** = `SKILL.md` frontmatter 的 `version:`；tag、徽章均由它派生。
3. 凭据零入库：API key 等凭据只在本机 secrets 目录与本地 `.env`，任何情况下不进对话/文档/git。提交前抽查（tracked 文件，可执行）：`git grep -niE "bearer [a-z0-9]{20,}"` 须 0 命中；散文中出现环境变量名（如 `KLING_API_KEY`）不算命中。快照自 v0.9.1 起不入库，不再涉及快照内占位符。
4. `docs/official-snapshots/` 是 DOC 证据链，**自 v0.9.1 起不入库**（版权考量，2026-12-29 拍板）：本地保留，`fetch.sh` 提供与文件一一对应的官方 URL 重抓命令。
5. **kling40-workflow 每张改动卡合入 main 前，须有一张 verifybot 验收卡 PASS；无验收卡不得发布。**

## 版本节奏

| 变更性质 | 动作 |
|---|---|
| SKILL.md 实质修订（章节/口径/管线变更） | bump 版本（破坏性 +1.0，功能 +0.1，纯修复 +0.0.1）→ tag |
| 官方快照更新（DOC 证据链刷新） | 本地更新 + 刷新 fetch.sh 对应条目与抓取日期（不入库）；若引发 SKILL.md 口径修正则一并 bump |
| README / release.md 文案 | 不强制发版 |

## 推送前检查（jacky 在场回合）

1. [ ] `git status` 干净，本次工作已并入 main；
2. [ ] 凭据抽查通过（见红线 3）；
3. [ ] 版本真源与 tag 意图一致；
4. [ ] verifybot 验收卡 PASS（见红线 5），方执行 tag / release；
5. [ ] **每版 release 后**：维护者将审核包送外部 LLM 评审；外审发现项在下一版以返修卡闭环，评审原文附任务卡评论。
