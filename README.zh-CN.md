# kling40-workflow

**把任意编码 agent，变成一位 Kling 4.0 / 4.0 Flash 视频导演。** 通用型设计——除歌舞剧外全类型适用——并以最难场景淬炼成型：多人真人身份锚定，漂移杀手。

> 一条面向 AI agent 的视频制作工作流：故事 → 美术正典与参考 → 分镜 → 生成 → 版权结算 → QC → 漂移修复 → 语音 → 后期 → 合成，四道质量门层层把关，全文每条结论标注证据等级。**文档面经八轮外审加固（audited / review-hardened）**（对照官方在线文档实测、哈希校验快照、50 腿零积分冒烟套件）；**多人学说已经 2026-12-30 生产周期实跑验证**；升 v1.0 只差验收打分表归档（生产周期验收路径——见[端到端验证](#端到端验证)）。

[English](README.md) | 简体中文

![License](https://img.shields.io/badge/license-MIT-blue) ![Status](https://img.shields.io/badge/status-v0.18%20draft-orange) ![Companion](https://img.shields.io/badge/companion-kling45--workflow-blueviolet)

<p align="center"><img src="assets/banner-zh.gif?v=v0.18.0" alt="kling40-workflow — 12+1 阶段 AI 视频制作管线 · 4 道验收闸 · 赛博朋克信息流动画" width="900"></p>

从一句话创意到一部完成的 Kling 4.0 / Flash 视频。你的 agent 负责跑完全程，你只在四道闸上拍板。

[工作流正本](SKILL.md) · [变更日志](CHANGELOG.md) · [路线图](ROADMAP.zh-CN.md) · [English](README.md)

---

## 不只是又一个提示词合集

Kling 相关仓库几乎都在回答「这句话怎么写」。本仓回答的是另一个问题：

**「一个 AI agent 如何可靠地把一个想法做成一部完成的 Kling 4.0 / Flash 视频？」**

提示词只占一小部分工作量。剩下的——命令接线、身份锚定、预算纪律、版权结算、QC 门、漂移修复——才是让 agent 独立做完一部视频的所有障碍，也正是本工作流落成制度的地方。而且因为 agent 工作流最容易积累「言之凿凿的瞎话」，[SKILL.md](SKILL.md) 全文每条结论都标注证据等级：

- **[DOC]** 官方文档（klingai.com；快照可重抓、哈希校验）
- **[MEAS]** CLI 实测
- **[FIELD]** 本仓真实付费生成
- **[EXT]** 第三方社区/外部实践者经验——非官方文档、非本仓实测；依赖前先复核
- **[HYPOTHESIS]** 与社区证据一致的机制重构——非官方记载、未直接实测；按工作模型对待
- **[UNVERIFIED]** 未验证——依赖前先探针

## 三件事——文档面经八轮外审加固，学说尚待实测验证

### 1. Agent-first 的 12+6b 步流程，四道验收闸

立项 → 剧本 → 美术正典与参考 → 分镜 → 输入帧 → 生成（先跑价格探针）→ **版权结算（Step 6b，紧跟每次生成）** → QC → 漂移修复 → 语音 → 后期 → 合成（长视频按 ≤30s 分段接力）。四道验收闸——**A** 剧本审 / **B** 参考与帧审 / **D** 成片 QC / **C** 终审——把质量责任层层锁死；Gate D `--human-approved` 只能由你本人看完实际成片后授予。[SKILL.md](SKILL.md) 是给 agent 的完整操作定义。

流程里最昂贵的一课被写死为 **Rule 0（硬规则，零成本检查）**：多人身份锚定**只**存在于 `omni_ref_video`（参考图以 图片1..N 绑进提示词）与 Elements——绝不在 `image_to_video` 里，后者的 `first_image` 只是定格开场帧。我们自己的 29 秒演示正是死于此，代价 **290 灵感值**——人像被静默降格成一张静态首帧。这单真金白银的事故催生了提交前强制门（读 CLI 日志的 `提交 inputs` 行）——它现在是每一次生产提交的强制检查。

### 2. 类型适配表：六类 × 三层规则开关

同一条流程骨架；各类型的学说收进唯一一张表（[SKILL.md §4](SKILL.md)）——每个类型标清哪些规则**保留**、哪些**空转可留**（默认删）、哪些**必须关**：

| 类型 | 状态 |
|---|---|
| 多人真人剧情（旗舰样板） | 学说已在 4.5 Preview + 2026-12-30 生产周期实证（打分表归档待完成） |
| 单人真人（vlog / 口播 / 单人剧情） | [UNVERIFIED]——骨架适用，学说未实测 |
| 产品 / 广告 | [UNVERIFIED]——如「无文字」守卫在此**必须关**（包装文字正是需求） |
| 空镜 / 场景 | [UNVERIFIED]——身份层改锚场景 |
| 风格化动画 | [UNVERIFIED]——写实锁反转为风格声明 |
| 非人角色（宠物 / 吉祥物 / 机器人） | [UNVERIFIED]——主体计数含非人阵容 |

未经实测的行，我们标注出来而不是假装已验证——诚实标签是表的一部分。

### 3. 证据分级 + 快照完整性治理

- 每条结论在使用处就地标注 `[DOC] / [MEAS] / [FIELD] / [EXT] / [HYPOTHESIS] / [UNVERIFIED]`——不留无出处的口口相传；
- 官方文档快照化治理：`bash docs/official-snapshots/fetch.sh` 把 12 份可重抓的 klingai.com 快照下载到临时目录，对 manifest 输出哈希差异报告，**只有显式再跑一次 `--apply` 才替换本地文件**（另 1 份 part1 因版权考量仅本地留存，其缺失只警告不阻断）；klingai 对不存在路径返回 HTTP 200 + SPA HTML 兜底页的坑已被检出并拒绝（只扫文件头）。elements / multi-elements / llms-index 三份派生/整理件**仅本地已存在时才保留**——全新 clone 会写入全部 12 件。需 GNU coreutils / GNU sed（macOS：`brew install coreutils gnu-sed`）；
- 已发布条目与 release notes 原文冻结——订正只以带日期 errata 追加；`docs/release.md` 写死发布纪律（无人值守禁 push/tag/release；每张改动卡须有验收卡 PASS 方可落地）。

## 快速开始

### 给 agent 装（推荐）

- **有 skill 机制的宿主**（Claude Code、OpenClaw、Hermes Agent 等）：把 [SKILL.md](SKILL.md) 放进 skills 目录（Claude Code：`.claude/skills/kling40-workflow/`；OpenClaw 用同一套 Agent Skills 格式）；
- **原生读 AGENTS.md 的宿主**（OpenAI Codex、OpenCode、Cursor 等）：让 agent 直接读 [AGENTS.md](AGENTS.md)——它会桥接进 SKILL.md 与全部文档。

然后说：

> 我想做一条 30 秒真人短片：深夜大排档五个朋友，一镜到底

> ⚠ **[UNVERIFIED] 最难场景示例**：五主体 + 30 秒一镜到底 = 本仓最难场景，**4.0 上从未作为合成验证跑跑过**——学说的验证来自真实生产周期（见[端到端验证](#端到端验证)）。预期你的 agent 会先提出合规替选（硬切分镜表）再谈一镜到底。

agent 按流程走完全程、每道闸向你拍板，任何付费提交前先跑价格探针。

### 只用工具

零依赖（Python 3.10+ 标准库 + PATH 上的 [ffmpeg](https://ffmpeg.org)；`assemble_final.py render-text` 子命令另需 [Pillow](https://pypi.org/project/pillow/)）。先用零网络零积分冒烟套件验证整条工具链：

```bash
# 50 腿冒烟套件：合成数据跑遍每件工具。零网络，零积分。
python tests/smoke_test.py

# SVG 分镜稿：镜头 JSON → 可视化分镜（自动分页、运镜符号）
python tools/storyboard_svg.py shots.json -o storyboard.svg

# 成片 QC：确定性项自动判（时长/分辨率/画幅）；可选 AI 视觉判读。
# 此处退出码 2（INCOMPLETE）属预期 fail-closed 设计：人工看完实际成片并加
# --human-approved 后才是 rc=0（PASS）。
python tools/video_qc.py qc.json

# 成片后期：贴音闪避 / 片尾字卡 / 淡出 / 尾帧拼接，一条命令
python tools/assemble_final.py build assemble.json

# 片名书法字叠加：帧差检测定格点，按定格点逐字叠加（硬门：定格段数须与字数一致）
python tools/title_overlay.py cut.mp4 --chars 食 --font fonts/MaShanZheng-Regular.ttf --out titled.mp4

# 长片分段接力——本仓仅 API 路径适用（CLI 路径按学说分段边界=硬切）；
# --dry-run 只打印计划，零写入
python tools/segment_chain.py seg01-clean.mp4 --dry-run
```

五件生产工具**自 [kling45-workflow](https://github.com/jacky510/kling45-workflow) @ 25e3086 / v1.2.1 vendored 入仓**（每文件头注明来源与适配说明）；内置中文字体均为 SIL OFL 1.1 免费商用，见 [fonts/README.md](fonts/README.md)。

ffmpeg 安装：**Windows**——从 [ffmpeg.org](https://ffmpeg.org) 下载构建（或 `winget install Gyan.FFmpeg`），把 `bin` 目录手动加进 PATH，开新终端 `ffmpeg -version` 验证；**macOS**——`brew install ffmpeg`；**Linux**——本项目尚未验证，发行版包通常可用。

## 宿主能力矩阵

本项目是 agent-first 的，但宿主能力有差异：

**硬要求——你的 agent 必须能本地执行命令**（ffmpeg + 官方 kling CLI）。不能执行命令的宿主无法用本流程产出视频。

| 宿主 | skill 入口 | 本地执行命令 | 生成图片显示 |
|---|---|---|---|
| Claude Code | SKILL.md（`.claude/skills/`） | ✔ | 文件路径——本地打开看帧 |
| OpenAI Codex | AGENTS.md（原生） | ✔ | 文件路径 |
| OpenCode | AGENTS.md（原生） | ✔ | 文件路径 |
| Cursor | AGENTS.md（原生） | ✔ | 文件路径 |
| OpenClaw | SKILL.md（同一 Agent Skills 格式） | ✔ | 视宿主前端（路径或内嵌） |
| Hermes Agent | SKILL.md | ✔ | 内嵌显示（最佳） |

纯聊天、**不能本地执行命令**的宿主（如 ChatGPT 网页版）无法用本流程产出视频——最多做剧本/规划辅助。

> 证据标注：本矩阵**自 kling45-workflow 搬运，未在本仓逐宿主复测** [UNVERIFIED]——各行是待你在自己的宿主上确认的预期，不是实测结果。

工具入口：生成走官方 kling CLI。**MCP 路径 [UNVERIFIED]**——Rule 0 提交前检查依赖 CLI 日志，MCP 路径验证前请使用 CLI。

## 适用边界与实测参数

**适用**：除歌舞剧外全类型——边界写死：凡需**生成音乐**、或需**唱歌对口型**的内容不在范围内（无舞蹈的 MV、对口型唱歌均含在内）；舞蹈编排本身若无音乐生成/对口型需求，不构成排除理由（配乐一律后期）。真人剧情、广告、产品片、场景、单人 vlog、动画、非人角色——全部在范围内。

**什么时候用哪个模型**（带证据标注的完整决策表：[SKILL.md §0](SKILL.md)）：

| 你的需求 | 用 |
|---|---|
| 多角色锚定、显式画幅、一次出 720p+、事后角色修复 | **4.0** |
| 同上但 ≤20s、仅 720p、更便宜的探针/过滤二分 | **4.0 Flash** |
| 单人简单场景（**单镜** ≤30s 且无需连续运镜路线；多段硬切拼接支持任意总长） | **本仓简化路径** |
| 单人复杂 45s 长镜头编排、480p 草稿→升档低价管线 | **[kling45-workflow](https://github.com/jacky510/kling45-workflow)** |

**Kling 4.0 / Flash 实测参数**（CLI 面；类型专属工艺规则见 [SKILL.md §4](SKILL.md) 类型适配表）：

| 项 | 实测值 |
|---|---|
| 单条生成时长上限 | 4.0：3–30s · 4.0 Flash：3–20s |
| 720p 单价 | 10 灵感值/秒（带 2 张参考图的 3s 探针 = 30 灵感值） |
| 验收路径 | **生产周期验收**（SKILL §4）——真实生产实跑 + 打分表归档；不设专用合成门预算 |
| 待确认计费项 | 参考图单价与张数无关、imageCount>1 计费线性——随下一次生产/探针实扣确认 |
| 灵感值单价 | 随会员档漂移——做预算前先重探 |

> 4.0 在生成时选分辨率（720p / 1080p / 4K，HDR 需 1080p/4K），**没有草稿→升档两步管线**——那套（480p 草稿 → 1080p 正片）是 4.5 Preview 的低价路径。平台入口：可灵国际版 = [kling.ai](https://kling.ai) · 可灵中国版 = [klingai.com](https://klingai.com)；两版账号、积分池与定价相互独立——在哪个区发布，就在哪个区实测。

## 端到端验证

**现状：文档面经八轮外审加固；实测验证待做。** 具体来说——

- **今日已验证，零积分**：50 腿冒烟套件跑遍 vendored 工具链（合成数据、零网络、全 PASS）；模板解析三件套验证（发布包 `parseFlags` 复跑 / 假 `kling` argv 分词 / 假模型名活体探针）；官方文档快照哈希对 manifest 核对；每次发布跑泄漏与清单审计。
- **已用真金白银换来**：一次 **290 灵感值的错接线跑**——人像传进了 `image_to_video` 而不是 `omni_ref_video`，产出一张「冻结海报」。这一单事故直接催生了 Rule 0 与强制 `提交 inputs` 提交前检查。
- **已验证——生产周期验收路径（SKILL §4）**：多人学说的判定证据 = **2026-12-30 生产周期实跑**（真实人数、真实时长连续观察、压力拍自然发生、接线缺陷在生产中被抓出并闭环）。两步合成门（10s/30s 验证跑、写死预算）已于 v0.18.0 废止——对真实生产观察冗余。**升 v1.0 只差验收打分表归档——open human step**（用户本人 + 1 名未参与者独立打分取低、逐角色全片最差时刻 ≥4；agent 不代打分；模板 `templates/acceptance-scorecard.md`）。**本仓目前没有 AI 生成样片**；生产周期成片留私有归档（去项目化红线）。

## 文档

| 文档 | 内容 |
|---|---|
| [SKILL.md](SKILL.md) | 工作流全定义——模型事实、计费、反漂移学说、流程、验收闸（agent 操作入口；版本真源） |
| [AGENTS.md](AGENTS.md) | AGENTS.md 原生宿主的桥接文件（同一内容地图，落点 SKILL.md） |
| [CHANGELOG.md](CHANGELOG.md) / `docs/release-notes-v*.md` | 逐版本历史（已发布条目冻结；只收 errata） |
| [docs/release.md](docs/release.md) | 发布纪律：推送前检查、镜像同步清单、门面规则 |
| [templates/](templates/) | 道具时间线 / 台词动作表 / 世界观圣经（即填即用） |
| [templates/zh/](templates/zh/) | 中文版模板 |
| [tests/smoke_test.py](tests/smoke_test.py) | 零网络零积分冒烟套件（50 腿） |
| [docs/official-snapshots/fetch.sh](docs/official-snapshots/fetch.sh) | 官方文档快照重抓 + 完整性报告（12 份可重抓 + 1 份仅本地） |
| [fonts/README.md](fonts/README.md) | 内置 OFL 字体与许可出处 |
| [ROADMAP.zh-CN.md](ROADMAP.zh-CN.md) | 未来版本候选 |

## 声明

- 本项目与快手可灵（Kling）官方**无隶属关系**；「Kling」商标归其权利方所有，此处仅作描述性使用。参数为第三方独立实测，平台规则以官方为准。
- 对外发布请遵守所在平台的 AI 内容标注要求；工作流的版权结算步（Step 6b）做输出端筛查，但不替代你自身的权利尽调。
- 本仓目前**不含 AI 生成样片**；标注事实（[DOC]/[MEAS]）之外的学说均带证据等级标签——依赖前先看标签。

## License

[MIT](LICENSE)
