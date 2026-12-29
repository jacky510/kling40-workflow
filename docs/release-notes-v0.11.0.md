# v0.11.0 Release Notes（第八轮外审返修：fetch.sh 落盘安全 / §5 定位贯穿模板参数化 / 发布顺序 / 探针双确认降级；0 灵感值，未实测未生成）

版本 +0.1（§5 提示词架构参数化属结构变更）。SKILL.md / 双语 README / CHANGELOG / docs/release.md / fetch.sh 同批修订；banner 双份随版重生成。

## P1（Copilot 八审七项全收）

- **P1-1 fetch.sh 落盘安全重写**：下载一律到 mktemp 临时目录 + `curl -fSL`（失败即报错、跟随重定向、`-w` 解析最终状态码）→ 双哈希差异报告（对照 SKILL §9 清单）→ 报告后停止等人工确认；仅 `--apply` 显式参数下 `mv` 原子替换原件；`curl -o "$out"` 直写模式 grep 0 命中。新增内容体检：实测 klingai 对不存在路径返回 **HTTP 200 + SPA HTML 兜底页**（非 404），检出即按失败处理不落盘（证伪腿实测：BOGUS 路径 → exit 1、目录零落盘）。mktemp 的 MSYS 路径经 `cygpath -m` 转换后喂原生 curl。
- **P1-2 位置自洽**：脚本开头 `cd "$(dirname "$0")"`，任意目录可执行；「先 cd docs/official-snapshots」指引删除（脚本用法注释 + README 双语同批改）。
- **P1-3 名实统一**：「13 份可重抓」→「**12 份可重抓 + 1 份仅本地历史留存（part1）**」；脚本结束按实际生成数与清单计数核对（≠12 中止不替换，exit 3）；part1 缺失提示「历史件仅本地留存」、exit 4 不报完整成功。
- **P1-4 multi-elements 拆分**：PART A / PART B 分别下载、分别校验 HTTP 状态并分别记 manifest（URL/状态码/ETag 或 Last-Modified），各自成功后才拼接第三产物；任一段失败即停、不产正式文件；组合件 manifest 行标 PART A+B 各自 URL。
- **P1-5 探针双确认降级**：撤「恰扣 60 即双确认」——3s × imageCount 1 与 3s × imageCount 2 两次探针**都跑**（1,490 预算已含），联合解读（60 且 30 → 参考图不计费 + 输出条数线性同时成立；不一致逐项归因）；付费笔数改「**最多 6 次付费提交**（2 探针 + 2 阶段主跑 × 各最多 2 次）」。
- **P1-6 §5 定位贯穿（架构参数化）**：「one per character」→「one per subject/asset（人物=定妆照；产品=包装图；场景=环境图；非人主体=多角度参考照）」；逐拍锚定句模板按锚定对象分四型（人脸/产品/场景/非人主体）；Step 10 加无对白分支（跳过 voice table、改环境声声明）；空镜 NO SUBJECTS 消解（锚定对象=场景参考图，属第 1–2 层，≠ 无锚定）；座次图/防特征混合改按**主体数量 ≥2** 触发；§0 选档表音色路由收口「固定音色（含单人配音）→ 4.0」。
- **P1-7 发布顺序**：release.md 镜像发布步骤改「全部前置检查（含泄漏 grep + 清单一致性自检）PASS → commit → push → tag → release」；发布后仅复验确认。

## P2（五项全收）+ 附带

- 双语 README release notes 链接 v0.10.1 → v0.10.3。
- 历史冻结政策统一表述：「已发布 notes 原文不可改，只允许追加带日期的 errata」（CHANGELOG 头部 + release.md 版本节奏节两处同一口径）。
- 证据等级清单补 [EXT]、[HYPOTHESIS] 定义（SKILL + 双语 README 三处同步）。
- 验收参数矩阵四列（参数 → 服务端回显 → 可观察效果 → 无回显结论；`--hdr none` / `--keepOriginalSound false` 保持 [UNVERIFIED]）。
- 场景检测仲裁规则写死：`scene>0.3` 命中 → 人工复核确认是否真硬切（命中≠自动失败；人工确认切镜且不在分段边界 → FAIL）。
- **结构完整性对照机制**：release.md 新增该节（发布前 `git ls-files` 对照姊妹仓、缺失标准件逐项标注「有意省略/待补」；verifybot 验收卡固定追加全仓清单对照判据）；审核包定义补全（assets/、tools/、全部历史 release-notes 入包）。
- AGENTS.md / CLAUDE.md（代理工作须知，对标 kling45 结构）内容本版定稿——受保护文件写入须在场批准，落盘待批。

## 边界

不发起 kling 生成；kling45 仓不动；未 push、未 tag。
