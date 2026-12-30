# Release notes — v0.13.0（2026-12-30）

**第八轮外审返修：fetch.sh 第三方可用 / AGENTS 双路径 / 本地自检脚本 / §5 参数化补完。纯文档/脚本活，0 灵感值，未实测未生成。**

## fetch.sh 第三方可用（六项）

- **part1 缺失降级为警告**：不再以退出码 4 阻断 --apply——part1 不可重抓（官方 URL 与 full 相同），维护者丢了也永久无法重抓，不得让第三方新 clone 永久卡死；12 份可重抓件齐全即算成功。
- **keep_local() 语义反转**：elements-api（人工整理版）/ multi-elements（PART A+B 拼接件）/ llms-index（本地形态件）三份派生/整理件**仅本地已存在时才保留**；本地缺失（第三方新 clone）→ 直接写入重抓件——此前第三方永远得不到这三件。
- **--apply TOCTOU 防护**：--apply 与差异报告分两次运行、各自重新下载；有上次 manifest.tsv 时逐件核对本次下载 raw sha256 == 上次记录值，不一致中止（exit 5）不替换；无上次 manifest 时跳过并提示。
- **HTML 兜底检测只查文件头 512 字节**：原全文扫描会把含 HTML 代码示例的 API 文档误判。
- **manifest.tsv 按时间戳另存历史副本**：落盘前把上一份另存为 `manifest.<UTC>.tsv`，不覆盖历史。
- **计数核对注释订正**：ROWS = 11 fetch_new + 2 PART + 1 组合 = 14 行，14−2=12 通过（原「13 行」算错）。
- README 双语同步：part1 警告不阻断 / 全新 clone 得到全部 12 件 / 需 GNU coreutils·GNU sed（macOS: brew install coreutils gnu-sed）。

## AGENTS/CLAUDE

- **AGENTS.md 双路径开头**：路径一「用本仓做视频」（读 SKILL.md、按 4 道门走、付费提交前用户批准预算、产物落用户项目目录——不含内部维护概念）；路径二「改本仓」（版本规则/历史冻结/发布纪律/镜像流程）；补环境准备（ffmpeg、kling CLI 登录、`kling who_am_i` 查区域）、测试命令（`python tests/smoke_test.py` + `bash tools/selfcheck.sh`）、产物落点三节。§1 订正：「模板与 QC 工具继承自该仓」→「已于 v0.12.0 vendored 入本仓（来源 kling45-workflow @ 25e3086）」。
- **公开文件去内部称呼**：「verifybot」「任务卡」等词从公开文件移除（改「独立验收」「改动卡」；CHANGELOG 与历史 release-notes 冻结条目保留原文）。
- **CLAUDE.md 改一行 `@AGENTS.md` 引用**，消除双副本漂移。

## README / 语义

- MCP 推荐句改口：「MCP 路径 [UNVERIFIED]——Rule 0 提交前检查依赖 CLI 日志，验证前请使用 CLI」（双语）。
- 「documents battle-tested / 实战检验」→「audited / review-hardened / 经八轮外审加固」（双语三处）。
- 宿主能力矩阵补证据等级标注（自 45 搬运未逐宿主复测 [UNVERIFIED]）；Quick start 五人 30s 一镜到底示例旁加未验证最难场景警示。
- video_qc `upscale_allowed` 语义写死（= 可进入 Step 8/12，与 4.5 升档无关）+ 语义中立别名 `proceed_allowed`（恒同值）。

## §5 参数化补完

- "where every character is at t=0" → subject/asset 措辞；+DIALOGUE 标注可选（对齐 Step 10 无对白分支）；+IDENTITY RE-ANCHORS 行改「按下方四分型模板写」；「人数锁」统一「主体锁」；触发条件改「同类锚定素材 ≥2」（两张人脸/两款产品/两个非人主体），产品行注明手/局部计主体口径；中文世界圣经模板「皮克斯式渲染」换无品牌名描述。

## errata（历史冻结政策内）

- v0.12.0 CHANGELOG 条目「上游 39 腿逐腿核对全部保留（未发现 45 学说特有断言，删除腿 = 0）」表述过强——实测复核：上游 39 腿 PASS 标签在本仓逐一在位、零删除（数字无误），但腿内断言文本随环境变量/前缀适配同步改写，「全部保留」应读作「用例腿集合保留 + 判定等价」，非逐字节照搬。已发布条目不回改，`tests/smoke_test.py` 头部同款表述同步订正。

## 工具与治理

- **新增 `tools/selfcheck.sh`**：一条命令跑完全部机械前置检查（冒烟套件 + 泄漏 grep 大小写不敏感含无 PCRE 回退 + 镜像清单一致性自检），维护者 commit/push 前手动跑；替代原拟 GitHub Action CI（发布顺序 commit→push 在前，CI 只能事后发现泄漏类问题；CI 待稳定维护期再议）。release.md 发布步骤 ① 同步改「selfcheck.sh 全绿才可 commit」。
- 结构完整性清单「暂不设策略」四族（history ×2 / pipeline ×2 / pitfalls ×2 / style-library ×1）改为「有意省略：内容已并入 SKILL §4/§8（或注明原因）」；ROADMAP「Current」更新、「Done」混入的 v0.11.0 内容拆分归位；SKILL §9 Related 的 kling45 版本统一 v1.2.1 @ 25e3086。
- 版本 +0.1（selfcheck.sh 属功能变更 + §5 参数化补完属结构变更）；banner 双份随版重生成（`?v=v0.13.0`）。
