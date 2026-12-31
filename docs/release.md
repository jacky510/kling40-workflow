# Release 纪律（简版）

> 对齐姊妹仓 kling45-workflow `docs/release.md`（正本）。本仓为 draft 仓，纪律从简，但红线不减。

## 红线

1. **无人值守禁 push / tag / release。** push 与 release 由维护者回合执行；看板/定时触发的无人值守回合被平台闸拦截属预期，勿绕路重试。
2. **版本单一真源** = `SKILL.md` frontmatter 的 `version:`；tag、徽章均由它派生。
3. 凭据零入库：API key 等凭据只在本机 secrets 目录与本地 `.env`，任何情况下不进对话/文档/git。提交前抽查（tracked 文件，可执行）：`git grep -niE "bearer [a-z0-9]{20,}"` 须 0 命中；散文中出现环境变量名（如 `KLING_API_KEY`）不算命中。快照自 v0.9.1 起不入库，不再涉及快照内占位符。
4. `docs/official-snapshots/` 是 DOC 证据链，**自 v0.9.1 起不入库**（版权考量，2026-12-29 拍板）：本地保留，`fetch.sh` 提供与文件一一对应的官方 URL 重抓命令；完整性清单见 SKILL §9（仅公开哈希/字节数）。
5. **每张改动卡合入 main 前，须有一张验收卡 PASS；无验收卡不得发布。**
6. **发布前泄露扫描零命中（2026-12-30 起，硬门）**：公开镜像同步（及每次发布）前必须跑敏感串扫描（命令见下节「泄露扫描命令」），**零命中才可发布**；官方文档快照（`docs/official-snapshots/`，Kling 官方公开内容，不入库）豁免。命中即改写为与项目无关的通用示例；已发布 notes / CHANGELOG 历史条目受历史冻结政策约束，只允许追加带日期 errata，不改原文。（v0.17.0 返修起，该扫描已并入 `tools/selfcheck.sh` 泄漏⑤——维护者回合一条命令拦下，pattern 串与下节逐字节同步；本节命令仍是红线 6 的正本口径。）

## 泄露扫描命令（2026-12-30 起，随红线 6 执行）

```bash
# 敏感串扫描（零命中=通过；-I 跳过二进制；pattern 一律自排除写法，避免本文件自命中）：
git grep -n -I -i -E "年[会]|真英[雄]|年终评[选]|安[检]|办公[楼]|SEAGA[TE]|金色长卷[发]|锁子[甲]|方框眼[镜]|I can do this all da[y]|今天评年度真英[雄]|V[P][^a-zA-Z]|DEV[1][^0-9]|five characte[r]s|the other four portrait[s]|four unanchored face[s]|\bTho[r]\b|\bIron Ma[n]\b|\bCaptain Ameri[c]a\b|\bBlack Wido[w]\b|\bWand[a]\b|\bLok[i]\b" -- . ':!docs/official-snapshots'
```

- 零命中（grep 退出码 1）= 通过；命中 = 改写为通用示例后复扫。
- cast-count 类旧文本（含人数措辞的角色表述旧串）同样命中=红；该族 pattern 自排除写法（末字符 `[r]` 式括号转义），本文件不自命中。
- `定妆照` 为通用制作术语（角色参考照），不在扫描范围、不整改。
- 影片角色名模式组（Th[o]r / Iron Ma[n] / Captain Ameri[c]a / Black Wido[w] / Wand[a] / Lok[i]）一律带 `\b` 词边界自排除写法：实测 `author`/`AUTHORS`/`authorization` 子串零误报 [MEAS]；若出现命中（影片角色名本体）才计红。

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
- **独立验收卡固定追加一条判据：全仓清单对照**（不限于卡面改动范围）——验收时执行 `git ls-files` 与姊妹仓清单并排输出，缺失标准件逐项列出核对。
- **首次对照结论（v0.11.0 时点）**：kling45 的 `templates/`、`tools/`（QC/拼装等多工具）、`examples/`、`tests/`、`fonts/` 在本仓缺失，策略 = **待 vendoring**（实测前从 kling45 搬入最小实测集，另立小卡，本仓 §7 已如实声明「尚不存在」）；`AGENTS.md`/`CLAUDE.md` 本版定稿并**已落盘**（2026-12-29 维护者回合按 worker 附卡定稿落盘，内容零改动；同步清单与自检 ① 均含其正名）；`LICENSE` 本仓缺失（README 徽章标 MIT）→ **待补**（维护者拍板后补文件）；kling45 的 `ROADMAP*`（已于 v0.12.0 落库）与 `docs/pipeline*`/`docs/pitfalls*` 专题页为姊妹仓特有结构，非标准件缺口，**有意省略：内容已并入本仓 SKILL §4（管线）与 §8（社区学说/坑），不另设专题页**。
- **v0.12.0 对照结论（2026-12-29）**：上条「待 vendoring / 待补」标准件已全部落库——`tools/` 五件（每文件 provenance 头注明来源 commit）、`templates/` 六件、`fonts/`（含 README）、`tests/smoke_test.py`、`LICENSE`、`ROADMAP.md`/`ROADMAP.zh-CN.md`（新建）；`examples/` 仍**有意省略**（待实测产出物策展）；`docs/official-snapshots/*.md` 仍不入库（`fetch.sh` 重抓，策略不变）。
- **穷举式对照清单（2026-12-29 起，取代按类点名写法）**：差集 = `git -C <姊妹仓路径> ls-files` 减本仓 `git ls-files`，逐项落位如下。复跑命令（两仓清单并排求差，0 输出项必须都能在下面对到策略行）：

  ```bash
  comm -23 <(git -C ../kling45-workflow ls-files | sort) <(git ls-files | sort)
  ```

  实测差集共 **27 项**（2026-12-30 复测，kling45-workflow @ `2058f9e`；2026-12-29 首测 25 项 @ `25e3086`，差额 = 姊妹仓 v1.3.0（`585757b`，2026-12-30）新增 gen-prompt 模板两件），逐项策略：
  - `assets/generate_banner.py` → 本仓落位 `tools/generate_banner.py`（已 vendored 并适配本仓，路径不同，非缺失）；
  - `docs/history/interaction-design.md` → 姊妹仓特有结构（交互设计史）——**有意省略**：本仓无对应交互设计史，相关经验已并入 SKILL §8 [EXT] 段；
  - `docs/history/interaction-flow-v7.html` → 姊妹仓特有结构（交互流程稿）——**有意省略**：同上，本仓无对应流程稿；
  - `docs/pipeline.md`、`docs/pipeline.zh-CN.md` → 姊妹仓专题页——**有意省略**：管线内容已并入本仓 SKILL.md §4（12+6b 步流程正本）；
  - `docs/pitfalls.md`、`docs/pitfalls.zh-CN.md` → 姊妹仓专题页——**有意省略**：坑与社区学说内容已并入本仓 SKILL.md §8（§5.1 [EXT] 段）；
  - `docs/style-library-draft.md` → 姊妹仓特有结构（风格库草稿）——**有意省略**：本仓风格锚定规则在 §4 适配表与 §5 Style note，无独立风格库；
  - `docs/release-notes-v1.1.8.md`、`docs/release-notes-v1.1.9.md`、`docs/release-notes-v1.2.0.md` → 姊妹仓自身版本序列；本仓有自己的 `docs/release-notes-v0.9.x–v0.12.x.md` 序列，非缺口；
  - `examples/cat10/assemble-r2.json`、`examples/cat10/cat10-r2-final.mp4`、`examples/cat10/qc-r2.json`、`examples/cat10/script.md`、`examples/cat10/storyboard.json`（5 件）→ `examples/` 整目录**有意省略**（v0.12.0 结论：待本仓实测产出物策展后再定）；
  - `examples/zhzhen45/README.md`、`examples/zhzhen45/canon-1.jpg`、`examples/zhzhen45/canon-2.jpg`、`examples/zhzhen45/first-frame.jpg`、`examples/zhzhen45/gen-prompt-45s-r1.txt`、`examples/zhzhen45/gen-prompt-45s-r2.txt`、`examples/zhzhen45/qc-freezes.json`、`examples/zhzhen45/style-test-inkwash.jpg`、`examples/zhzhen45/tail-frame.jpg`（9 件）→ 同上，`examples/` 有意省略。
  - `templates/gen-prompt-template.md`、`templates/zh/gen-prompt-template.md`（2 件）→ 姊妹仓特有结构（生成 prompt 六段式模板，v1.3.0 `585757b` 新增）——**有意省略**：本仓生成 prompt 结构由 SKILL §5（API 参数）与既有四件模板（对话动作/道具时间线/分段交接/世界观圣经）承载，暂无独立 gen-prompt 模板；若后续需复用六段式口径再评估落位。

  计数核对：1（banner）+ 2（history）+ 2（pipeline）+ 2（pitfalls）+ 1（style-library）+ 3（notes）+ 2（gen-prompt 模板）+ 14（examples）= **27**。**维护纪律**：姊妹仓新增/删除 tracked 文件时，必须同批更新本清单与项数，不得静默缺失——首次对照结论（v0.11.0）按类点名 `ROADMAP*`/`pipeline*`/`pitfalls*` 而漏列 `docs/history/`×2 与 `docs/style-library-draft.md`，即此教训（`ROADMAP*` 已于 v0.12.0 落库，不再出现在差集）。

> **私有备份备忘**：`docs/private-notes-ip-probes.md`（版权探针实测，不入库）为单点风险——需维护者**私有备份**（实际备份操作与路径由维护者自持，不在公开仓写路径）。

## 公开仓镜像流程（2026-12-29 起，双仓分工）

- **私有开发仓**（本仓，全 git 历史，origin→archive）= 唯一开发正本；**公开镜像仓**（干净单 commit 种子 + 逐版提交；本机路径由维护者自持，不入库）= 发布镜像。
- **同步文件清单**：`.gitignore`、`AGENTS.md`、`CLAUDE.md`、`SKILL.md`、`README.md`、`README.zh-CN.md`、`CHANGELOG.md`、`LICENSE`、`ROADMAP.md`、`ROADMAP.zh-CN.md`、`docs/**`、`assets/banner-*.gif`、`tools/`（generate_banner.py + selfcheck.sh + 五件 vendored 工具）、`templates/**`、`fonts/**`、`tests/**`——**排除** `docs/official-snapshots/*.md`（快照不入库）与一切未跟踪件。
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
# ④ 裸名/昵称族 + 邮箱/内网主机名残留（0 行为过；2026-12-29 增补：② 只挡 j[a]cky 一种拼写变体，换昵称/
#    邮箱/内网主机名形态即漏过——v0.12.1 验收窗口实测：release-notes 曾含裸名句，②③ 全 0 命中）。
#    本条换族兜底；字面量一律自排除写法避免本文件自命中；-P 不可用时按 ② 的回退写法拆分逐族跑。
#    主机名走 $COMPUTERNAME 动态取值——本机真名不落库即被扫到（空值时跳过该行）：
git grep -nIPi 'j[a]cky(?!510)|j[a]ckie|j[a]ke|j[a]cks|j[a]ky|use[r]s[/\\]j[a]c|[a-z0-9._%+-]+@[a-z0-9-]+\.[a-z]{2,}'
[ -n "$COMPUTERNAME" ] && git grep -nIiF "$COMPUTERNAME"
```
- **自检坐标纪律（2026-12-29 起，写死）**：上述全部自检（泄漏 ①②③④ 与清单一致性 ①②）**一律对当前 HEAD / 工作区态执行，不得拿历史 commit 坐标跑**——验收/发布若拿旧坐标跑自检，会漏掉验收之后新提交件的泄漏（实证：v0.12.1 验收窗口内，release-notes 的裸名泄漏正是在 v0.12.0 验收坐标**之后**由并行卡引入——旧坐标上扫 0 行、工作区态扫出 1 行）。若因故只能在旧坐标上跑，须在发布记录中标注该坐标，并在发布前补跑一次最新 HEAD。
- 发布步骤（维护者回合执行；**顺序写死（v0.11.0）：全部前置检查 PASS → commit → push → tag → release；发布后仅允许复验确认，不得以复验替代前置拦截**）：① 私有仓验收 PASS 后，**先运行 `bash tools/selfcheck.sh`（v0.13.0 起，维护者拍板：一条命令跑完全部机械检查——冒烟套件 + 泄漏 grep ①②③④⑤ + 镜像清单一致性自检 ①②），全绿才可 commit**；随后人工过一遍「结构完整性对照」（见下节）与门面检查（banner `?v=` 与版本真源一致）→ ② 把清单文件同步进镜像仓工作树，镜像仓 `git commit`——**commit 前 `CHANGELOG.md` 底部链接即写好发布 URL（URL 可预知：`https://github.com/jacky510/kling40-workflow/releases/tag/v<版本>`；「待发布」占位废除——2026-12-29 v0.10.2 根修，CHANGELOG [0.10.1] 曾四次「待发布」即此缺陷）** → ③ `git push` → ④ `git tag v<版本>` → ⑤ `gh release create`（release notes 取对应 `docs/release-notes-v*.md`）→ ⑥ **仅复验**：重跑泄漏 grep + 重跑一遍「推送前检查」清单确认（全部通过方视为发布完成）；复验发现红 → 按返修卡闭环，不在发布步骤内原地改，更不得借复验步骤回头补前置检查。（旧步骤 ⑥「发布后替换链接」废止——链接改动随下一版 commit 自然带入，不再发布后回改已发布稿。）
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
5. [ ] **每版 release 后**：维护者将审核包送外部 LLM 评审；**审核包 = 项目自有全部文件（v0.11.0 写死，不得再缺 assets/tools/历史 notes）**：`SKILL.md`、双语 `README*.md`、`CHANGELOG.md`、`docs/release.md`、**全部历史 `docs/release-notes-v*.md`**、`assets/` 全部（banner 等）、`tools/` 全部、`docs/official-snapshots/fetch.sh`——即镜像仓同步清单全量（快照本体与一切未跟踪件不入包）；外审发现项在下一版以返修卡闭环，评审原文附改动卡评论。
6. [ ] 双语 README banner `?v=` 与版本真源（SKILL.md frontmatter）一致；
