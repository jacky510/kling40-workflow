# kling40-workflow — 代理工作须知（Agent Working Guide）

> **先选路径**：你要**用本仓做视频**（→ 路径一），还是要**改本仓本身**（→ 路径二）？两条路径共用同一份操作正本 `SKILL.md`。

## 路径一：用本仓做视频（生成工作流）

1. **读 `SKILL.md`**——模型事实/计费/反漂移学说/管线/验收门的单一操作正本（版本单一真源在其 frontmatter）。
2. **按 12+6b 步流程走，4 道门不可跳**：A 剧本审（Step 2）→ B 参考帧审（Step 5）→ D 成片 QC（Step 7）→ C 终审（Step 12）——不得即兴改步序、不得跳门。
3. **每次付费提交前，把预算报给用户并获批准**；Rule 0 提交前检查依赖 CLI 日志（读 `提交 inputs` 行），探针先行（SKILL §1 已测锚点 + §4 生产核验项）。
4. 产物落点见下方「产物落点」——全部落**用户项目目录**，不写进本仓。

（本路径不含任何内部维护概念——镜像/版本/发布纪律只属路径二。）

## 路径二：改本仓（维护）

- **版本规则**：版本单一真源 = `SKILL.md` frontmatter `version:`；tag、徽章、banner `?v=` 均由它派生。新增章节或重编号步骤 → 次版本 **+0.1**；纯文字/口径修订 → **+0.0.1**。
- **历史冻结**：已发布 notes（release notes 与 CHANGELOG 已发布条目）**原文冻结，只允许追加带日期的 errata**；现行值以 `SKILL.md` 为准。
- **发布纪律**：`docs/release.md`——发布前跑 `tools/selfcheck.sh`（冒烟 + 泄漏 grep + 镜像清单自检）全绿才可 commit；无人值守禁 push / tag / release（平台闸拦截属预期，勿绕路重试）。
- **镜像流程**：本仓（draft 仓，全 git 历史）= **唯一开发正本**；公开镜像仓 = 干净单 commit 种子 + 逐版提交的**发布镜像**，同步文件清单与发布步骤以 `docs/release.md`「公开仓镜像流程」为准——本页不复制清单，防漂移。
- **独立验收**：每张改动卡合入 main 前必须有一张**独立验收卡 PASS**（无验收卡不得发布）；验收卡固定追加一条判据——**全仓清单对照**（`git ls-files` 与姊妹仓清单并排输出，见 `docs/release.md`「结构完整性对照」节）。外审闭环流程：每版发布后维护者送审核包（= 项目自有全部文件）给外部 LLM 评审 → 发现项下一版以返修卡闭环 → 独立验收 → 终审 → 发布；评审原文附改动卡评论。

## 环境准备

- **Python 3.10+** 与 **ffmpeg**（安装指引见 README「Quick start」；`ffmpeg -version` 验证）。
- **Pillow**（仅 `assemble_final.py render-text` 子命令需要）：`pip install pillow`。
- **kling CLI** 安装并登录官方账号；**`kling who_am_i` 查当前账号区域**——kling.ai（国际）与 klingai.com（中国区）账号、积分池、定价相互独立（SKILL §0/§1），在哪个区发布就在哪个区实测。

## 测试

```bash
python tests/smoke_test.py     # 50 腿零网络零积分冒烟套件（50-leg smoke suite）
bash tools/selfcheck.sh        # 一条命令跑完全部机械检查（冒烟 + 泄漏 grep + 镜像清单自检）
```

## 产物落点

- 分镜 SVG（`tools/storyboard_svg.py -o`）、QC 报告（qc 配置 `outdir`）、字幕/拼装成片（`tools/assemble_final.py` 输出参数）——**一律落用户项目 build 目录**（各工具参数指定），本仓只留代码与文档；本仓 `assets/` 仅 README banner（发布面，随版重生成）。

## 1. 仓定位（一句话）

Kling 4.0 / 4.0 Flash 通用 AI 视频制作工作流（除歌舞剧外全类型；多人真人身份锚定为旗舰学说）——方法论上游是姊妹仓 **kling45-workflow**（4.5 Preview 长镜头单角色管线；**模板与 QC 工具已于 v0.12.0 vendored 入本仓（来源 kling45-workflow @ 25e3086），见 SKILL.md §7**）。

## 5. 证据分级纪律（速览）

每条结论必须带标签：**[DOC]** 官方文档 · **[MEAS]** CLI 实测 · **[FIELD]** 本仓真实生成跑 · **[EXT]** 第三方社区经验 · **[HYPOTHESIS]** 机制重构（未实测） · **[UNVERIFIED]** 未验证（依赖前先探针）。**DOC 与 MEAS 冲突时 DOC 胜**（MEAS 侧标注为 CLI 面局限，见 SKILL.md §0 supersession notice）。定义详见 SKILL.md 头部与双语 README。

## 6. 开发禁区

- `docs/official-snapshots/*.md` 快照**不入库、不回改**（版权考量，本地保留）——例外只有 `fetch.sh`（重抓脚本；落盘安全口径：临时目录下载 + 差异报告 + `--apply` 才原子替换）。
- 凭据 / 内部卡号 / 人名不入任何 tracked 文件与 commit message（发布前跑 `tools/selfcheck.sh` 泄漏 grep）。
- 0 灵感值纪律：文档/脚本返修卡禁发起任何 kling 生成；计费操作只按 SKILL.md §1 已测锚点与 §4 生产核验项执行。
