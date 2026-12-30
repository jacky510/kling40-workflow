# Changelog

All notable changes to kling40-workflow. Version single source: `SKILL.md` frontmatter (`version:`).

> **历史冻结声明（2026-12-29 v0.10.2 起；v0.11.0 统一表述）**：已发布条目与 release notes **原文不可改，只允许追加带日期的 errata**——历史条目中的数值为当时口径，现行值以 `SKILL.md` 为准（与 `docs/release.md`「版本节奏」节同一表述）。

## [0.13.0] — 2026-12-30

### Changed — 第八轮外审返修（fetch.sh 第三方可用 / AGENTS 双路径 / 本地自检脚本 / §5 参数化补完）；0 灵感值，未实测未生成

- **fetch.sh 第三方可用**（`docs/official-snapshots/fetch.sh`）：① **part1 本地缺失由退出码 4 阻断降级为警告**——part1 不可重抓（URL 与 full 相同），维护者丢了也无法重抓，不得让第三方新 clone 永久卡死；12 份可重抓件齐全即算成功；② **keep_local() 语义反转**：elements-api / multi-elements / llms-index 三份派生/整理件**仅本地已存在时才保留**（保护已有人工整理成果），本地缺失（第三方新 clone）→ **直接写入重抓件**——此前第三方永远得不到这三件；③ **--apply TOCTOU 防护**：--apply 与差异报告分两次运行、各自重新下载，有上次 manifest.tsv 时逐件核对本次下载 raw sha256 == 上次记录值，不一致即中止（exit 5）不替换；无上次 manifest（首次运行/新 clone）跳过并提示；④ **HTML 兜底检测只查文件头 512 字节**（原全文扫描会把含 HTML 代码示例的 API 文档误判）；⑤ **manifest.tsv 落盘前按 UTC 时间戳另存历史副本**（`manifest.<UTC>.tsv`），不覆盖历史；⑥ **计数核对注释订正**：ROWS = 11 × fetch_new + 2 × PART + 1 组合件 = 14 行，14−2=12 通过（原「13 行」算错）。README 双语同步（part1 警告不阻断 / 全新 clone 12 件 / GNU coreutils·GNU sed 依赖注明）。
- **AGENTS.md 双路径开头**：新增「路径一：用本仓做视频 / 路径二：改本仓」开头——路径一只含读 SKILL.md、按 4 道门走、付费提交前用户批准预算与产物落点，**不含任何内部维护概念**；补**环境准备**（Python/ffmpeg/Pillow、kling CLI 登录、`kling who_am_i` 查区域）、**测试命令**（`python tests/smoke_test.py` 与 `bash tools/selfcheck.sh`）、**产物落点**三节。§1 过时表述订正：「模板与 QC 工具继承自该仓」→「已于 v0.12.0 vendored 入本仓（来源 kling45-workflow @ 25e3086）」。**公开文件去内部称呼**：「verifybot」「任务卡」等词从公开文件移除（改「独立验收」「改动卡」）——涉及 AGENTS.md / CLAUDE.md / `docs/release.md` / SKILL.md / 中文模板 / 工具与冒烟测试注释；CHANGELOG 与历史 release-notes 的冻结条目保留原文（历史叙述例外）。
- **CLAUDE.md 改一行 `@AGENTS.md` 引用**（Claude Code 引用语法），消除双副本漂移。
- **README MCP 推荐句改口**（双语同步）：「宿主支持 MCP 时优先 Kling MCP 工具」→「**MCP 路径 [UNVERIFIED]**——Rule 0 提交前检查依赖 CLI 日志，验证前请使用 CLI」。
- **video_qc `upscale_allowed` 语义说明 + 中立别名**：SKILL Step 7 与 video_qc 文件头写明「kling40 内 `upscale_allowed` = 可进入 Step 8/12 推进管线，**与 4.5 的 draft→upscale 升档无关**」；qc-verdict 输出新增语义中立别名 **`proceed_allowed`**（与 upscale_allowed 恒同值，冒烟 4 处精确断言同步）。
- **CHANGELOG「删除腿 = 0」表述订正（errata，历史冻结政策内）**：v0.12.0 条目「上游 39 腿逐腿核对全部保留（未发现 45 学说特有断言，删除腿 = 0）」**表述过强**——实测复核（上游 25e3086 与本仓各跑一遍、PASS 标签逐条比对）：上游 39 腿标签在本仓逐一在位、零删除，数字无误；但 leg 23 等腿内断言文本随环境变量/前缀适配**同步改写**，「全部保留」应读作「用例腿集合保留 + 判定等价」，**非逐字节照搬**。已发布条目按冻结政策不回改，`tests/smoke_test.py` 头部同款表述同步订正，以此 errata 为准。
- **§4/§5 参数化补完**：§5 第 4 段 "where every character is at t=0" → subject/asset 措辞；+DIALOGUE 段标注可选（对齐 Step 10 无对白分支）；+IDENTITY RE-ANCHORS 行改「按下方四分型模板写」；「人数锁」统一为「**主体锁**」（适配表 4 处 + 标注纪律行）；座次图/防特征混合触发条件改「**同类锚定素材 ≥2**」（两张人脸/两款产品/两个非人主体），产品行注明手/局部仅在作为独立锚定素材位时才计主体；中文世界圣经模板「皮克斯式渲染」换无品牌名描述（对齐 §3）。
- **新增 `tools/selfcheck.sh`**（v0.13.0 起，替代原拟的 GitHub Action CI——维护者拍板：发布顺序 commit→push 在前，CI 只能事后发现泄漏类问题且单人节奏下拖慢发布；CI 待仓进入稳定维护期再议）：一条命令跑完全部机械检查——① 冒烟套件（`python tests/smoke_test.py`）；② 泄漏 grep（大小写不敏感，无 PCRE 环境回退 grep -E + grep -v；裸名/昵称族（jacky510 白名单）/邮箱/内网主机名/内部卡号/本机路径）；③ 镜像清单一致性自检（release.md ①② 两段）。release.md 发布步骤 ① 同步改「运行 selfcheck.sh 全绿才可 commit」。
- **P2 与文档面**：双语 README「documents battle-tested / 实战检验」→「audited / review-hardened / 经八轮外审加固」（三处）；宿主能力矩阵补证据等级标注（自 45 搬运、未逐宿主复测 [UNVERIFIED]）；Quick start 五人 30s 一镜到底示例旁加未验证最难场景警示（双语）；ROADMAP「Current」更新至 v0.13.0、「Done」混入的 v0.11.0 内容（fetch.sh 落盘安全 / §5 参数化）拆分归位；SKILL §9 Related 的 kling45 版本统一 **v1.2.1 @ 25e3086**。
- 版本 +0.1（selfcheck.sh 新增属功能变更 + §5 参数化补完属结构变更）；banner 双份随版重生成（`?v=v0.13.0` 同步两处）。

[0.13.0]: https://github.com/jacky510/kling40-workflow/releases/tag/v0.13.0

## [0.12.1] — 2026-12-29