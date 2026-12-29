# kling40-workflow

**Kling 4.0 / 4.0 Flash 通用 AI 视频制作工作流——除歌舞剧外全类型适用（写实剧情/广告/产品/场景/单人 vlog…），以多人真人身份锚定这一最难场景为样板学说。v0.12.0，draft 质量状态。**

[English](README.md) | 简体中文

![License](https://img.shields.io/badge/license-MIT-blue) ![Status](https://img.shields.io/badge/status-v0.12%20draft-orange) ![Companion](https://img.shields.io/badge/companion-kling45--workflow-blueviolet)

<p align="center"><img src="assets/banner-zh.gif?v=v0.12.0" alt="kling40-workflow — 12+1 阶段 AI 视频制作管线 · 4 道验收闸 · 赛博朋克信息流动画" width="900"></p>

把任意编码 agent 变成 Kling 4.0 / 4.0 Flash 视频导演：故事 → 美术正典与参考 → 分镜 → 生成 → 版权结算 → QC → 漂移修复 → 语音 → 后期 → 合成，四道质量门层层把关，全文每条结论标注证据等级。

**范围说明**：歌舞剧是唯一不适用的类型——边界写死：凡需**生成音乐**、或需**唱歌对口型**的内容不在范围内（无舞蹈的 MV、对口型唱歌均含在内）；舞蹈编排本身若无音乐生成/对口型需求，不构成排除理由（配乐一律后期）。其余类型全部在范围内。多人真人身份锚定仍是**旗舰学说**（本工作流淬炼出的最难场景），但不再等于仓的边界。

[工作流正本](SKILL.md) · [变更日志](CHANGELOG.md) · [发布说明](docs/release-notes-v0.10.3.md) · [English](README.md)

---

## 不只是提示词合集

本仓回答的问题是：**agent 如何可靠地把一个想法变成一部完成的 Kling 4.0 / Flash 视频？** 提示词只占一小部分；其余——命令接线、身份锚定、预算纪律、版权结算、QC 门——才是本工作流落成制度的地方。[SKILL.md](SKILL.md) 全文每条结论标注证据等级：

- **[DOC]** 官方文档（klingai.com，抓取于 2026-12-28/29）
- **[MEAS]** CLI 实测
- **[FIELD]** 真实生成跑
- **[EXT]** 第三方社区/外部实践者经验——非官方文档、非本仓实测；依赖前先复核
- **[HYPOTHESIS]** 与社区证据一致的机制重构——非官方记载、未直接实测；按工作模型对待
- **[UNVERIFIED]** 未验证——依赖前先探针

## 核心学说速览

### Rule 0——接线规则（硬规则，零成本检查）

多人身份锚定**只**存在于 `omni_ref_video`（全能参考；image_1..N 以 图片1..N 绑进提示词）与 Elements。`image_to_video` 是单主体首帧动画命令：人像传进 `first_image` 会变成定格开场帧，`keyframe_1..10` 是时间轴节点——**不是**身份参考。官方手册明言：参考素材必须走 `/omni-video/kling-4.0` 端点，不能进专用图生端点。我们自己的 29 秒演示（290 灵感值）正是死于此——所以提交前检查（读 CLI 日志的 `提交 inputs` 行）是强制门。

### 三层身份锚定

1. **参考图**——每角色一张正面定妆照，提示词内逐人绑定（「保持图片1相同的面容、发型与服装」）；
2. **逐拍锚定**——每个时间戳节拍点名说话人并重锚参考；
3. **（可选，最强 [UNVERIFIED — 层级排序未实测]）Elements**——经 Open-Platform API 一次性注册角色后按 id 绑定。三层按可用性启用（CLI-only 项目用第 1–2 层）。

### 选型路由

| 你的需求 | 用 |
|---|---|
| 多角色锚定、显式画幅、一次出 720p+、事后角色修复（视频编辑） | **4.0** |
| 同上但 ≤20s、仅 720p、更便宜的探针/过滤二分 | **4.0 Flash** |
| 单人简单场景（短 vlog / 简单运镜；**单镜** ≤30s 且无需连续运镜路线——多段硬切拼接支持任意总长） | **本仓简化路径** |
| 单人复杂长镜头编排（45s 单长镜）、480p 草稿→升档低价管线 | **[kling45-workflow](https://github.com/jacky510/kling45-workflow)** |

带证据标注的完整决策表：[SKILL.md §0](SKILL.md)。单人归属三处统一（本表、姊妹仓经验法则、SKILL §0）：单人简单场景（单镜 ≤30s 且无需连续运镜路线）可走本仓简化路径——多段硬切拼接支持任意总长；单镜 >30s 或需连续运镜路线走 kling45-workflow。

## 快速开始

1. **Clone** 本仓（或把 agent 的技能加载器指向它）；
2. **读 [SKILL.md](SKILL.md)**——完整操作定义（版本真源 = frontmatter `version:`）。适用于 Claude Code / Codex / Cursor / Gemini CLI / Hermes Agent / 任何具技能能力的 agent；
3. **重抓官方文档**：`bash docs/official-snapshots/fetch.sh`——任意目录可执行（脚本自定位）；默认模式下载到临时目录并输出哈希差异报告，**替换本地快照须再显式跑一次 `--apply`**；清单 = 12 份可重抓 klingai.com 快照 + 1 份仅本地历史留存（part1，不可重抓；因版权考量不入库，完整性哈希见 SKILL.md §9）；
4. **按 12 步流程走**（SKILL.md §4）：立项 → 剧本 → 美术正典 → 分镜 → 输入帧 → 生成（先跑价格探针）→ 版权结算（Step 6b）→ QC → 漂移修复 → 语音 → 后期 → 合成，过 **A**（剧本）→ **B**（参考/帧）→ **D**（成片 QC）→ **C**（终审）四道门。Gate D `--human-approved` 只能由你本人看完实际成片后授予。

## 状态

- **状态**：Draft——§0/§1（模型事实/计费）以 [DOC]/[MEAS] 为主背书可安全使用（个别推断已就地标注；§1 版权经济学为 [FIELD on 4.5]，不在此 safe 标签覆盖内）；§5 内官方七段骨架可安全使用，自加段落与 §5.1 按各自标注（[FIELD on 4.5]/[EXT]）继承等级；§2/§3/§4 反漂移与版权部分系 4.5 实证外推到 4.0，v1.0 前须通过正确接线的多角色实测；非旗舰类型按同一骨架使用并标 [UNVERIFIED — doctrine 未实测]（SKILL §4 类型适配表）。
- **v1.0 验收门**：一次正确接线的 `omni_ref_video` 多角色实测通过 SKILL.md §4 写死的验收门（评分/评审/压力剧本参数写死/预算上限 1,490 灵感值（含各步主跑重跑 1 次与两项门内探针 3s × imageCount 2 + 3s × imageCount 1——**两项都跑、结果联合解读**；全门最多 6 次付费提交），全部事先冻结）。
- **发布纪律**：无人值守禁 push/tag/release；每张改动卡须有验收卡 PASS 方可落地。

## 目录

- `SKILL.md` — 工作流正本（版本真源 = frontmatter `version:`）
- `README.md` — 本页英文版
- `CHANGELOG.md`、`docs/release-notes-*.md` — 逐版本历史
- `docs/release.md` — 发布纪律（含门面约定：双语 README / 徽章粒度 / camo `?v=` 规则）
- `tools/` — 生产工具，**自 [kling45-workflow](https://github.com/jacky510/kling45-workflow) @ 25e3086 / v1.2.1 vendored 入仓**（分镜 SVG / QC 三层 / 后期字幕 / 拼装 / API 路径分段接力；每文件头注明来源与适配说明），另有 `tools/generate_banner.py`（README banner 生成器，改编自 kling45-workflow @ fb57c79；纯 Pillow；版本自动取 SKILL.md frontmatter）
- `templates/` — 道具时间线 / 台词动作表 / 世界观圣经（EN+zh；世界圣经按 SKILL §4 扩展了非人物主体锚定字段）
- `fonts/` — 中文渲染 OFL 字体（马善政 / 霞鹜文楷，见 `fonts/README.md`）
- `tests/smoke_test.py` — 零网络零积分冒烟套件（`python tests/smoke_test.py`）
- `LICENSE` — MIT · `ROADMAP.md` / `ROADMAP.zh-CN.md` — 路线图
- `docs/official-snapshots/fetch.sh` — 重抓脚本：12 份可重抓官方文档快照 + 1 份仅本地历史留存（快照本体仅本地保留；临时目录下载 + 差异报告，`--apply` 才替换）

## 姊妹仓关系

- 上游：**[kling45-workflow](https://github.com/jacky510/kling45-workflow)**——本仓继承其方法论（11+1 阶段 / 4 质量门管线）、模板（§6）与 QC 工具（自 v0.12.0 起 vendored 入本仓，来源 @ 25e3086）；该仓是 4.5 Preview 长镜头单角色管线。
- 经验法则（与上方选型表、SKILL §0 三处统一）：单人复杂长镜（4.5 Preview）→ kling45-workflow；单人简单场景与 4.0 通用视频制作（多人身份锚定为旗舰场景）→ 本仓。
