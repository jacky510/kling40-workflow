# Release 纪律（简版）

> 对齐姊妹仓 kling45-workflow `docs/release.md`（正本）。本仓为 draft 仓，纪律从简，但红线不减。

## 红线

1. **无人值守禁 push / tag / release。** push 与 release 由维护者回合执行；看板/定时触发的无人值守回合被平台闸拦截属预期，勿绕路重试。
2. **版本单一真源** = `SKILL.md` frontmatter 的 `version:`；tag、徽章均由它派生。
3. 凭据零入库：API key 等凭据只在本机 secrets 目录与本地 `.env`，任何情况下不进对话/文档/git。提交前抽查（tracked 文件，可执行）：`git grep -niE "bearer [a-z0-9]{20,}"` 须 0 命中；散文中出现环境变量名（如 `KLING_API_KEY`）不算命中。快照自 v0.9.1 起不入库，不再涉及快照内占位符。
4. `docs/official-snapshots/` 是 DOC 证据链，**自 v0.9.1 起不入库**（版权考量，2026-12-29 拍板）：本地保留，`fetch.sh` 提供与文件一一对应的官方 URL 重抓命令；完整性清单见 SKILL §9（仅公开哈希/字节数）。
5. **每张改动卡合入 main 前，须有一张验收卡 PASS；无验收卡不得发布。**

## 版本节奏

| 变更性质 | 动作 |
|---|---|
| SKILL.md 实质修订（章节/口径/管线变更） | bump 版本（破坏性 +1.0，功能 +0.1，纯修复 +0.0.1）→ tag |
| 官方快照更新（DOC 证据链刷新） | 本地更新 + 刷新 fetch.sh 对应条目与抓取日期（不入库）；若引发 SKILL.md 口径修正则一并 bump |
| README / release.md 文案 | 不强制发版 |

> **版本规则备忘（自 v0.9.4 起）**：新增章节或重编号步骤 → 次版本号 **+0.1**；纯文字/口径修订仍 +0.0.1。

> **历史冻结政策（统一表述，v0.11.0；与 CHANGELOG 头部声明同一口径）**：已发布 notes（release notes 与 CHANGELOG 已发布条目）**原文不可改，只允许追加带日期的 errata**；历史条目中的数值为当时口径，现行值以 `SKILL.md` 为准。

## 结构完整性对照（2026-12-29 起）

- **每次发布前**（发布步骤 ① 前置检查之一）执行全仓 tracked 文件清单比对：`git ls-files` 输出与姊妹仓 `kling45-workflow` 清单并排比对；缺失的标准件（AGENTS.md / CLAUDE.md / LICENSE / README / CHANGELOG / templates / tools / tests 等）逐项列出，并逐项注明「**有意省略（原因）**」或「**待补**」。
- **有意省略项也必须出现在对照结果里并注明策略，不得静默缺失**（例：`docs/official-snapshots/*.md` 快照不入库——本地保留 + `fetch.sh` 重抓）。
- **verifybot 验收卡固定追加一条判据：全仓清单对照**（不限于卡面改动范围）——验收时执行 `git ls-files` 与姊妹仓清单并排输出，缺失标准件逐项列出核对。
- **首次对照结论（v0.11.0 时点）**：kling45 的 `templates/`、`tools/`（QC/拼装等多工具）、`examples/`、`tests/`、`fonts/` 在本仓缺失，策略 = **待 vendoring**（实测前从 kling45 搬入最小实测集，另立小卡，本仓 §7 已如实声明「尚不存在」）；`AGENTS.md`/`CLAUDE.md` 本版定稿并**已落盘**（2026-12-29 维护者回合按 worker 附卡定稿落盘，内容零改动；同步清单与自检 ① 均含其正名）；`LICENSE` 本仓缺失（README 徽章标 MIT）→ **待补**（维护者拍板后补文件）；kling45 的 `ROADMAP*` 与 `docs/pipeline*`/`docs/pitfalls*` 专题页为姊妹仓特有结构，非标准件缺口，暂不设策略。
- **v0.12.0 对照结论（2026-12-29）**：上条「待 vendoring / 待补」标准件已全部落库——`tools/` 五件（每文件 provenance 头注明来源 commit）、`templates/` 六件、`fonts/`（含 README）、`tests/smoke_test.py`、`LICENSE`、`ROADMAP.md`/`ROADMAP.zh-CN.md`（新建）；`examples/` 仍**有意省略**（待实测产出物策展）；`docs/official-snapshots/*.md` 仍不入库（`fetch.sh` 重抓，策略不变）。

> **私有备份备忘**：`docs/private-notes-ip-probes.md`（版权探针实测，不入库）为单点风险——需维护者**私有备份**（实际备份操作与路径由维护者自持，不在公开仓写路径）。

## 公开仓镜像流程（2026-12-29 起，双仓分工）

- **私有开发仓**（本仓，全 git 历史，origin→archive）= 唯一开发正本；**公开镜像仓**（干净单 commit 种子 + 逐版提交；本机路径由维护者自持，不入库）= 发布镜像。
- **同步文件清单**：`.gitignore`、`AGENTS.md`、`CLAUDE.md`、`SKILL.md`、`README.md`、`README.zh-CN.md`、`CHANGELOG.md`、`LICENSE`、`ROADMAP.md`、`ROADMAP.zh-CN.md`、`docs/**`、`assets/banner-*.gif`、`tools/`（generate_banner.py + 五件 vendored 工具）、`templates/**`、`fonts/**`、`tests/**`——**排除** `docs/official-snapshots/*.md`（快照不入库）与一切未跟踪件。
- **清单一致性自检**：同步清单必须覆盖两仓全部 tracked 文件；可执行自检（在任一仓根执行，两段各 0 行输出为过；新增 tracked 文件时同批更新本清单与下述命令，否则维护者回合照清单同步会回滚或遗漏门面——2026-12-29 实证）：

```bash
# ① docs/ 外的 tracked 文件应全部在正名清单内（0 行为过）：
git ls-files | grep -v '^docs/' | grep -vE '^(\.gitignore|AGENTS\.md|CLAUDE\.md|SKILL\.md|README\.md|README\.zh-CN\.md|CHANGELOG\.md|LICENSE|ROADMAP\.md|ROADMAP\.zh-CN\.md|assets/banner-(en|zh)\.gif|tools/|fonts/|templates/|tests/)'
# ② docs/ 内 tracked 文件只允许 release-notes、release.md 与 fetch.sh（0 行为过；快照 .md 不入库）：
git ls-files docs | grep -vE '^(docs/release-notes-v[0-9.]+\.md|docs/release\.md|docs/official-snapshots/fetch\.sh)$'
# ③ 内容泄漏检查（0 行为过；2026-12-29 v0.10.1 起，v0.10.2 起大小写不敏感 + 无 -P 回退。公开 GitHub 账号 jacky510 已随发布 URL 入库，属白名单——
#    字面量一律用自排除写法 [j[a]cky(?!510)] / C:/Use[r]s/，避免本文件自命中；-P 不可用时回退 grep -E + grep -v 组合）：
git ls-files | grep -iE 'private|ip-probes'
git grep -nIPi 'j[a]cky(?!510)' || git grep -niE 'j[a]cky' | grep -vi 'j[a]cky510'
git grep -nIiE 'c:/use[r]s/|t_[0-9a-f]{6,}'
```
- 发布步骤（维护者回合执行；**顺序写死（v0.11.0）：全部前置检查 PASS → commit → push → tag → release；发布后仅允许复验确认，不得以复验替代前置拦截**）：① 私有仓验收 PASS 后，先跑完**全部前置检查**——红线 3 凭据抽查、泄漏 grep（下方 ③）、清单一致性自检（下方 ①②）、「结构完整性对照」（见下节）与门面检查（banner `?v=` 与版本真源一致）——全部通过才进入下一步 → ② 把清单文件同步进镜像仓工作树，镜像仓 `git commit`——**commit 前 `CHANGELOG.md` 底部链接即写好发布 URL（URL 可预知：`https://github.com/jacky510/kling40-workflow/releases/tag/v<版本>`；「待发布」占位废除——2026-12-29 v0.10.2 根修，CHANGELOG [0.10.1] 曾四次「待发布」即此缺陷）** → ③ `git push` → ④ `git tag v<版本>` → ⑤ `gh release create`（release notes 取对应 `docs/release-notes-v*.md`）→ ⑥ **仅复验**：重跑泄漏 grep + 重跑一遍「推送前检查」清单确认（全部通过方视为发布完成）；复验发现红 → 按返修卡闭环，不在发布步骤内原地改，更不得借复验步骤回头补前置检查。（旧步骤 ⑥「发布后替换链接」废止——链接改动随下一版 commit 自然带入，不再发布后回改已发布稿。）
- 镜像仓不得出现：快照本体、私有笔记、未跟踪实验件；每次发布前以本节清单核对一遍。

## 门面（facade）约定（2026-12-29 起）

- **双语 README**：`README.md`（英文主版）+ `README.zh-CN.md`（中文版），顶部互链、内容同构；现有中文 README 内容已并入 zh 版。
- **状态徽章粒度 = major.minor**（如 `status-v0.9 draft`）；patch 位不进徽章（对齐姊妹仓 kling45-workflow）。
- **banner 工具**：`tools/generate_banner.py`（源自 kling45-workflow @ fb57c79 / v1.2.1 的 `assets/generate_banner.py`，适配本仓 12+6b 阶段与 4 道门）；banner 版本自动取 SKILL.md frontmatter `version:`，无需手改。
- **camo 防缓存**：两语言 README 的 banner `<img src>` 必须带 `?v=<当前版本>`；**每次版本 bump 必同步更新两处 `?v=`**（见下方检查单）。

## 推送前检查（维护者回合）

1. [ ] `git status` 干净，本次工作已并入 main；
2. [ ] 凭据抽查通过（见红线 3）；
3. [ ] 版本真源与 tag 意图一致；
4. [ ] 验收卡 PASS（见红线 5），方执行 tag / release；
5. [ ] **每版 release 后**：维护者将审核包送外部 LLM 评审；**审核包 = 项目自有全部文件（v0.11.0 写死，不得再缺 assets/tools/历史 notes）**：`SKILL.md`、双语 `README*.md`、`CHANGELOG.md`、`docs/release.md`、**全部历史 `docs/release-notes-v*.md`**、`assets/` 全部（banner 等）、`tools/` 全部、`docs/official-snapshots/fetch.sh`——即镜像仓同步清单全量（快照本体与一切未跟踪件不入包）；外审发现项在下一版以返修卡闭环，评审原文附任务卡评论。
6. [ ] 双语 README banner `?v=` 与版本真源（SKILL.md frontmatter）一致；
