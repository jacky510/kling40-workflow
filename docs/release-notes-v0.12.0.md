# v0.12.0 Release Notes（仓自包含化：工具/模板/字体/测试 vendoring + ROADMAP）

## What's new（v0.11.0 → v0.12.0）

- **工具五件 vendoring**（`tools/`，来源 kling45-workflow @ 25e3086 / v1.2.1；每个文件头注明来源仓、来源 commit 与适配说明）：`storyboard_svg.py`（Step 4 分镜 SVG）、`video_qc.py`（Step 7 QC 三层）、`title_overlay.py` 与 `assemble_final.py`（Step 11 后期字幕/拼装；字体环境变量改名为 `KLING40_FONT_DIRS`）、`segment_chain.py`（Step 12——**按本仓口径改写而非照抄**：CLI omni_ref_video 无首尾帧槽位、尾帧接力仅 API 路径、分段边界硬切；docstring 与「下段开工确认清单」重写为 kling40 纪律：身份参考不自动携带、每段重绑 image_1..N）。
- **模板六件 vendoring**（`templates/` EN+zh：道具时间线 / 台词动作表 / 世界观圣经）：世界圣经新增「非人物主体（产品/场景/非人角色）锚定字段」一节——§4 类型适配表的模板化，本仓相对上游的定位扩展。
- **字体两件 + fonts/README**：`LXGWWenKai-Medium.ttf`、`MaShanZheng-Regular.ttf`（均 SIL OFL 1.1，可免费商用）。
- **tests/smoke_test.py 适配**：上游 39 腿逐腿核对全部保留可跑（未发现 45 学说特有断言，删除腿 = 0）；随适配改动临时目录前缀与字体环境变量，并新增 vendoring 自证 3 腿（provenance 头齐 / segment_chain 学说标记 / 字体环境变量改名）；本地全 PASS（42 腿，零网络零积分）。
- **LICENSE**：MIT 全文（frontmatter 已声明 MIT，补正式文件）。**ROADMAP.md / ROADMAP.zh-CN.md**：新建本仓路线图（已达成 / 当前 / 下一步）。
- SKILL.md 引用同步：Step 4/7/11/12 与 §6/§7 改指本仓 `tools/`（vendored from kling45-workflow @ 25e3086）；§7 移除「先 clone 姊妹仓」依赖声明。
- 版本 +0.1（仓结构变更）；banner 双份随版重生成；双语 README 徽章与 `?v=` 同步 v0.12.0。

## Validation

- 冒烟：`python tests/smoke_test.py` → 42 腿全 PASS（rc=0；同一环境先跑上游 kling45-workflow 基线 39 腿亦全 PASS，环境可信后再验适配版）。
- 公开镜像仓按 `docs/release.md` 清单同步（本地 commit；未 push 未 tag，发布纪律不变）。

## Notes

- 质量状态 draft；现行预算真源：SKILL.md §4——1,490 灵感值（含各步主跑重跑 1 次与两项门内探针；最多 6 次付费提交）。
- `video_qc.py` 画幅 assert 扩展（v0.11.0 §7 文本曾计划随 reuse 实现）未随本版实现——列 v1.0 gate 前置项（见 ROADMAP）。
- 姊妹仓：[kling45-workflow](https://github.com/jacky510/kling45-workflow)（上游 v1.2.1 @ 25e3086；自本版起运行时零依赖）。
