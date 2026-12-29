# kling40-workflow

> 对标姊妹仓 `kling45-workflow` 的 AGENTS.md 结构（2026-12-29 v0.11.0 补齐）。本仓任何操作必须遵循 `SKILL.md`（12+6b 步流程、4 道门：A 剧本 / B 参考帧 / D 成片 QC / C 终审）——不得即兴改步序、不得跳门。

## 1. 仓定位（一句话）

Kling 4.0 / 4.0 Flash 通用 AI 视频制作工作流（除歌舞剧外全类型；多人真人身份锚定为旗舰学说）——方法论上游是姊妹仓 **kling45-workflow**（4.5 Preview 长镜头单角色管线；模板与 QC 工具继承自该仓，见 SKILL.md §7）。

## 2. 双仓镜像工作流

- 本仓（draft 仓，全 git 历史）= **唯一开发正本**；公开镜像仓 = 干净单 commit 种子 + 逐版提交的**发布镜像**。
- 同步文件清单、清单一致性自检、发布步骤（**全部前置检查 PASS → commit → push → tag → release**）一律以 `docs/release.md`「公开仓镜像流程」为准——本页不复制清单，防漂移。
- 无人值守禁 push / tag / release（平台闸拦截属预期，勿绕路重试）。

## 3. 版本纪律

- **版本单一真源** = `SKILL.md` frontmatter `version:`；tag、徽章、banner `?v=` 均由它派生。
- 版本规则：新增章节或重编号步骤 → 次版本 **+0.1**；纯文字/口径修订 → **+0.0.1**；发布（push/tag/release）走维护者回合。

## 4. 验收与外审闭环

- **每张改动卡合入 main 前必须有一张 verifybot 验收卡 PASS**（2026-12-29 常设纪律；无验收卡不得发布）。
- 验收卡固定追加一条判据：**全仓清单对照**——`git ls-files` 与姊妹仓清单并排输出，缺失标准件逐项核对（见 `docs/release.md`「结构完整性对照」节），不限于卡面改动范围。
- 外审闭环流程：每版发布后维护者送审核包（= 项目自有全部文件）给外部 LLM 评审 → 发现项下一版以返修卡闭环 → verifybot 验收 → 终审 → 发布；评审原文附任务卡评论。

## 5. 证据分级纪律（速览）

每条结论必须带标签：**[DOC]** 官方文档 · **[MEAS]** CLI 实测 · **[FIELD]** 本仓真实生成跑 · **[EXT]** 第三方社区经验 · **[HYPOTHESIS]** 机制重构（未实测） · **[UNVERIFIED]** 未验证（依赖前先探针）。**DOC 与 MEAS 冲突时 DOC 胜**（MEAS 侧标注为 CLI 面局限，见 SKILL.md §0 supersession notice）。定义详见 SKILL.md 头部与双语 README。

## 6. 开发禁区

- `docs/official-snapshots/*.md` 快照**不入库、不回改**（版权考量，本地保留）——例外只有 `fetch.sh`（重抓脚本；落盘安全口径：临时目录下载 + 差异报告 + `--apply` 才原子替换）。
- 已发布 notes（release notes 与 CHANGELOG 已发布条目）**原文冻结，只允许追加带日期的 errata**；现行值以 SKILL.md 为准。
- 凭据 / 内部卡号 / 人名不入任何 tracked 文件与 commit message（发布前跑 `docs/release.md` 的泄漏 grep）。
- 0 灵感值纪律：文档/脚本返修卡禁发起任何 kling 生成；计费操作只按 SKILL.md §1/§4 写死的门与预算执行。
