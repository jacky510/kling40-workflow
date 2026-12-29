# v0.10.1 Release Notes（第六轮外审返修）

## What's new（v0.10.0 → v0.10.1）

- **v1.0 门计费与判定七修**：① 门内探针确认项改为「确认 5 张参考图时每秒单价仍为 10 灵感值/s」（「imageCount 线性计费」措辞废止——系与参考图计费的混淆）；② 新增 3s × `--imageCount 2` 探针（约 60 灵感值）入预算——imageCount 2 计费无法由 imageCount 1 探针推出；预算总数复算为 **1,490 灵感值**（30 + 60 + 100×2 + 600×2，含各步主跑重跑 1 次），全库活指针同步；③ 主跑失败**直接重跑、不再探针**；④ 30s 步写死 `--prefer_multi_shots false`，检查项加「成片确为一镜到底」；⑤ 任务详情回显标 [UNVERIFIED]，替代判定 = ffprobe + 输出条数，拿不到回显记录「回显不可得」；⑥ 10s 步只验接线 + 参数生效 + 人数，身份评分归属 30s 步；⑦ 版权扫描拒算失败——消耗该步 1 次重跑额度。
- **类型适配表修正**：产品类身份层 1–2 层保留并锚定产品；广告固定代言人叠加规则；自有商标补「平台扫描不知归属、可能误拦 [UNVERIFIED] → 先 3s 探针；品牌字/logo 优先后期叠加」；配乐与音乐授权确认落 Step 11；单人行「补什么」精确化（1 张正面定妆照必配）；「本仓简化路径」定义写死（≤30s 且无需连续运镜路线 → 本仓；否则 → kling45）；§5 LOCATION MAP / Step 3 座次图 / Step 6 voice table 三处加「按 §4 类型适配表」。
- **复发三项**：CHANGELOG [0.10.0] 链接改已发布 tag；release.md 发布步骤 ⑤ 后加强制步骤（替换 CHANGELOG 链接为新 tag + 内容泄漏 grep 公开文件 0 行 + 重跑推送前检查）；SKILL §4 三层口径标注去人名（改「维护者确认」）；release.md 自检补内容泄漏检查（自排除写法避免本文件自命中）。
- **标注缺口**：选档表「Flash 可承载单人/双人」「身份锚定两档都完整」「can repair drifted characters post-hoc」三处标 [UNVERIFIED — 接口支持≠效果实测]；§1 版权经济学注明不算 §1 safe 标签覆盖；Status 改「以 [DOC]/[MEAS] 为主，个别推断已就地标注」；Step 6 multi-shot 措辞降级；Step 7/§8 补 [FIELD on 4.5]；Elements「strongest」补 [UNVERIFIED — 层级排序未实测]；Watch item「即将上线」补 [DOC manual]；§5.1 标题改 Community-reported。
- **引用与哈希**：手册引用统一「manual §5.1」；§5.1 第 4 条交叉引用 +DIALOGUE → +IDENTITY RE-ANCHORS；Watch item 重评对象改 Step 12（拼装）；长度指标单一化（[DOC] 字符上限为可操作计数，8,000 tokens 降为软目标）；Path B 行号引用改「章节+锚点短句」；§9 哈希三行（part1/elements-api/multi-elements）标「预期不一致 vs 重抓（原因）」；release-notes-v0.9.4 发布后编辑补 errata 注。
- **对 v0.10.0 已发布 notes 的两点订正（本稿即正式披露，v0.10.0 notes 恢复发布时原文不回改）**：① v0.10.1 预算上限复核为 **1,490**——新增 3s × imageCount 2 探针 60；「imageCount 线性计费」措辞废止，探针确认项改为「5 张参考图时每秒单价仍为 10 灵感值/s」+「imageCount=2 计费单独探针」（现行口径见 SKILL.md §4 停止规则）；② v0.10.0 notes「未验证欠账」条的探针总上限 ~1,400 为 v0.10.0 时代口径（单趟），现行门内上限以 SKILL.md §4 为准。

## Validation

- 全程 0 灵感值 / 0 生成调用（纯文字与发布流程治理）。

## Notes

- 质量状态 draft。**v0.10.2 起文档治理改为「历史冻结 + 单一真源」**：已发布文件一律不再回改，修正通过镜像仓新 commit 发布；本稿的「订正披露」做法即该政策的过渡形态。
- 姊妹仓：[kling45-workflow](https://github.com/jacky510/kling45-workflow)（4.5 Preview 单人长镜头管线）。
