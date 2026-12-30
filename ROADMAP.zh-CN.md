[English](ROADMAP.md) | 简体中文

# 路线图

状态：v0.13.0——理论框架完整（仓自包含）；实测验证待做。

## 已达成

- **v0.9 → v0.10.3——六轮外审闭环**：管线学说（12 阶段 + Step 6b、4 道门）、类型适配表、证据分级标注、历史冻结治理（已发布 notes 原文不可改，只允许追加带日期的 errata；现行口径单一真源 = `SKILL.md`）。
- **v0.11.0——定位贯穿 §5 + fetch.sh 落盘安全**：参考图 one per subject/asset（人物=定妆照 / 产品=包装图 / 场景=环境图 / 非人主体=多角度参考照）；座次图/防特征混合按**主体数量 ≥2** 触发（不按类型一刀切）；无对白分支（环境声声明）；探针双确认降级（最多 6 次付费提交）；`fetch.sh` 落盘安全（临时目录下载、双哈希、HTML 兜底页检出、`--apply` 原子替换）+ §5 模板参数化（主体/素材分型、逐拍锚定句模板）。
- **v0.12.x——仓自包含化 + 诚实 README**：五件生产工具自 kling45-workflow @ 25e3086 vendored 入仓（每文件带 provenance 头 + 逐文件适配说明；`segment_chain.py` **按 Step 12 现行口径改写而非照抄**——CLI 分段边界=硬切、尾帧抽帧接力仅 API 路径）；模板六件 vendored（世界圣经新增**非人物主体锚定字段**）；OFL 字体入仓（`fonts/`）；冒烟套件适配后本地全绿（42 腿）；MIT `LICENSE`；双语路线图（本文件）；双语 README 按姊妹仓首页六元素标准重写并采用诚实状态框架。
- **v0.13.0——第八轮外审闭环**：`fetch.sh` 第三方可用（part1 缺失降级为警告；派生/整理件**仅本地已存在时保留**——全新 clone 也能拿齐 12 件；`--apply` TOCTOU 哈希核对；HTML 检测只扫文件头；manifest 按时间戳另存历史副本）；AGENTS.md 双路径开头（用本仓做视频 / 改本仓）+ 环境/测试/产物三节；公开文件去内部称呼；README MCP 推荐句改 [UNVERIFIED]；video_qc `upscale_allowed` 语义说明 + 语义中立别名 `proceed_allowed`；§5 参数化补完（subject/asset 措辞、+DIALOGUE 标可选、IDENTITY RE-ANCHORS 改四分型模板、「人数锁」统一「主体锁」、触发条件改「同类锚定素材 ≥2」）；`tools/selfcheck.sh`——一条命令跑完全部机械前置检查（冒烟 + 泄漏 grep + 镜像清单自检）。

## 当前

- v0.13.0：运行时不再依赖姊妹仓检出；全部机械前置检查收进一条命令（`tools/selfcheck.sh`）。质量状态仍为 **draft**——旗舰学说（多角色身份锚定）系一次 4.5 Preview 实测外推；非旗舰类型按同一骨架使用并标 [UNVERIFIED — doctrine 未实测]。

## 下一步

1. **v1.0 gate——实测验证**：一次正确接线的 `omni_ref_video` 多角色实测，对 SKILL §4 写死的验收门（预算上限 1,490 灵感值，含各步主跑重跑 1 次与两项门内探针；最多 6 次付费提交）→ 判定 → v1.0（或成文记录失效模式）。
2. **官方视频续拍**（官方手册标「即将上线」）：正式上线并探针确认后重评 Step 11/12——模型原生续拍可能替代硬切拼接、并可能放宽 30s 单段上限；未上线前不采用。
3. **类型扩展 doctrine 实测化**：§4 适配表中产品/广告、空镜/场景、非人角色三行均为 [UNVERIFIED]；一次一个类型转 [FIELD]（先 3s 探针）。
4. **点名待建项**：`tools/credit_probe.py`（解析 creditsConsumed 的价格探针包装）、`tools/identity_binding.py`（角色清单 → 身份锁定块）——目前任何仓都不存在；`video_qc.py` 确定性检查加画幅 assert。
5. **examples/**：待实测产出物策展——首次实测前有意不建。

## 非目标

- 歌舞剧（音频先行反转；姊妹仓 kling45-workflow 的 ROADMAP 承载其变体管线）。
- 无人值守 push/tag/release（发布纪律见 `docs/release.md`）。
