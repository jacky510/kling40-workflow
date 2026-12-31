# Changelog

All notable changes to kling40-workflow. Version single source: `SKILL.md` frontmatter (`version:`).

> **历史冻结声明（2026-12-29 v0.10.2 起；v0.11.0 统一表述）**：已发布条目与 release notes **原文不可改，只允许追加带日期的 errata**——历史条目中的数值为当时口径，现行值以 `SKILL.md` 为准（与 `docs/release.md`「版本节奏」节同一表述）。

## [0.18.0] — 2026-12-31

### Changed — v1.0 门改薄为生产周期验收路径 + Step 12 接力接法选择表（维护者 2026-12-31 拍板「1和2先做」；SKILL 实质修订 +0.1）

- **A：v1.0 验收门改判为「生产周期验收路径」**（SKILL §4）：学说验证证据改判为 2026-12-30 生产周期实跑——真实人数、真实时长连续观察、压力拍自然发生、接线缺陷在生产中被抓出并闭环（引用 v0.16.0 C1/C8 已归档的 [FIELD 12-30] 证据，不重复铺开）。**废止两条**：① 30s `--imageCount 2` 双样本双过——双样本控制对已有的多镜头生产观察冗余；② 零 IP 验收片——合成零 IP 样本相对真实生产周期新增信息量小。原「10s 接线验证 + 30s 漂移验证」两步合成主跑、写死预算（1,490 灵感值）与门内探针双跑规程随门一并废止（历史条目按历史冻结政策保留旧数字）；接线与参数生效核验并入「生产核验项」（每次生产提交逐条过），单价类探针确认项（5 参考图单价与张数无关假设、imageCount>1 计费线性）并入 Open probes。**评分标准保留原样**（1–5 锚点定义照旧、逐角色全片最差时刻 ≥4、用户本人 + 1 名未参与者独立打分取低）；开头/中段/结尾抽点仅作观察记录行。**升 v1.0 前置条件改写**：「生产周期证据归档 + 打分表完成归档」——打分是人工动作（open human step），agent 不代打分。全库活指针旧门表述清零（1,490 预算、10s/30s 步、双样本、零 IP 验收片不再出现在现行口径）。
- **A：新增验收打分表模板** `templates/acceptance-scorecard.md`（EN + zh 双语，登记 §6）：逐角色 × 时间点（开头/中段/结尾三抽点 + 全片最差时刻行）× 双评分人两列 + 取低值列 + 总分判定行（≥4 过）；定妆照并排对照方法一句话说明；示例行用通用角色（角色A）；模板内标注 open human step（agent 禁代打分）。
- **B：Step 12 接力接法选择表**（SKILL §4 Step 12，唯一一张表、无隐式开关，分流判据 = 下一镜头是否需要锚定角色出镜；硬切保留为默认兜底）：① 无角色/空镜/场景过渡 → 尾帧截取走 `image_to_video` 的 `first_image`（像素精确接缝、无身份需求；合规边界注明——Rule 0 禁的是把定妆照塞 first_image/keyframe 当身份参考，尾帧场景帧不属此列；维护者 2026-12-30 生产采用该思路 [FIELD 12-30 — 方案使用记录]，接缝处身份表现未留观察记录 → [UNVERIFIED]，下次生产接力回填）；② 锚定角色出镜 → 定妆照 图片1..k + 尾帧 图片N 走 `omni_ref_video` 参考图槽（现行做法；接缝为语义近似，身份由定妆照压；[UNVERIFIED on 4.0 — 待 3s 探针回填]）；③ `keyframe_1..10` 仅限单主体动作编排与时间线节点（manual §6.9/L47/L116：关键帧入口不支持参考素材，与 omni 互斥）。API 侧专用槽位接力（omni first_frame/last_frame + refer_image）保留 [DOC] 标注。分段交接模板（EN+zh）新增「接力接法」列并指向选择表对应行。
- 版本 +0.1（SKILL 实质修订，单一真源 = frontmatter）；README 双语 Status 徽章与 banner `?v=` 随版 v0.18.0；ROADMAP 双语 Status 行随版 + Done 新增 v0.18.0 条目 + Next 第 1 条改写（v1.0 gate → production-cycle path + scorecard）；`docs/release-notes-v0.18.0.md` 新建。历史冻结条目零触碰；泄露扫描红线 6 零命中；`bash tools/selfcheck.sh` 全绿（冒烟 50 腿）。未代打分、未 push、未 tag。

### Fixed — v0.18.0 同版返修（verifybot 独立复验 item1 FAIL + P2 同根悬空活指针闭合；AGENTS.md 变更经维护者 2026-12-31 会话批准；未发布前闭环，版本仍 0.18.0）

- **P2-a SKILL.md 模板 A 注释悬空指针**：「30s 单镜头漂移验收跑法用 false（见 §4 gate 测试剧本）」指向已删 §4 段且仍在指示已废止跑法——改写为「需单镜连续镜头按分镜如实声明时用 false（原 30s 单镜头漂移验收跑法随 v0.18.0 改判废止）」，与 §4 现行「生产核验项」多镜/单镜按分镜如实声明口径一致。
- **P2-b AGENTS.md 两处「SKILL §1/§4 写死门与预算」悬空指针**：写死门段已随 v0.18.0 门改判删除——改指现行「SKILL §1 已测锚点 + §4 生产核验项」（AGENTS.md 变更经维护者 2026-12-31 会话批准；本仓前例同程序）。
- **P2-c credit_probe.py 六处**：docstring「门内探针锚点」→「预算折算锚点」；「SKILL §4 停止规则」待确认项两处改指「§4 Open probes」（imageCount>1 计费线性 / 参考图张数不计费）；运行时输出「待门内双探针确认」→「待实扣确认（§4 Open probes）」、「v1.0 门预算口径」→「SKILL §1 已测锚点折算，非验收门」；stderr 摘除「§4 停止规则」引用（探针不设重跑语义原样保留）。被冒烟断言锚定的输出子串（「3s 探针锚点」「600 灵感值」「30s × imageCount 2 ≈ 600 灵感值」）零触碰，断言零改动、腿数不变。
- **同族陈旧计数一并订正（低）**：README 双语 + AGENTS.md「42 腿」→「50 腿」（v0.17.0 加腿时带出）。ROADMAP Done v0.14.0 旧数按 Done=历史记录豁免不动。
- 冒烟 50 腿数不变；`bash tools/selfcheck.sh` ALL GREEN；泄露扫描红线 6 零命中；部署树同步；未 push 未 tag 未代打分。

[0.18.0]: https://github.com/jacky510/kling40-workflow/releases/tag/v0.18.0

## [0.17.0] — 2026-12-31

### Added — ROADMAP 点名待建三件落地：credit_probe.py + identity_binding.py + video_qc 画幅 assert；纯本地代码+文档，0 灵感值，未实测未生成

- **`tools/credit_probe.py`（价格探针包装，§1 铁律工具化）**：子命令 `parse`——从 kling CLI 任务 JSON/日志解析 `creditsConsumed`（JSON 递归走键 + 文本正则双路），反推灵感值/秒（输出秒 = duration × imageCount，线性计费口径显式标注待门内双探针确认），与 §1 锚点对账输出偏差（4.0 720p = 10 灵感值/s [MEAS]；4.5 480p = 4 [MEAS]；3s 探针 ≈30 与 30s×imageCount 2 ≈600 两个门内探针锚点顺带折算；偏差 >±5% 判 MISMATCH 报批不自行加注）；未知档位（Flash / 4.0 1080p/4K）只报实测值、不对账（[UNVERIFIED]）。子命令 `run`——按 §4 模板 A 构造 3s 探针完整 argv + 预算估算，**默认 dry-run 只打印，显式 `--execute` 才真调 kling CLI**（防误触真跑）；未实测档位拒绝给估算数字；输出带 Rule 0 提醒（参考图只走 --image，禁 first_image/keyframe）。测试只喂 fixture 日志（0 灵感值），任何测试路径禁止真调 CLI。
- **`tools/identity_binding.py`（角色清单 → 身份锁块）**：输入 JSON/YAML 角色清单（name / slot 槽位号 / type=face|product|scene|nonhuman / portrait=frontal|side / 可选颜色服饰逐项文案 / 可选 tail_frame / 可选台词节拍表 beats），输出五段（EN+zh 双语，示例去项目化：角色A/角色B）：① ACTIVE REFERENCES 声明段（每条 100% 一致保留句收尾）；② 每角色绑定句（§2 层1 口径：**外貌项未给就不写外貌，给了必须逐项一致** [FIELD 12-30]，四分型保留对象按 type 取）；③ 每拍 IDENTITY RE-ANCHORS 锚定句（§5 四分型模板逐字：人脸型/产品型/场景型/非人主体型）；④ 槽位预算核算（N 定妆+场景+尾帧 ≤10，image_1..image_10；超限按 v0.16.0 C6 取舍顺序警告：先撤侧面图、正面定妆永不撤 [UNVERIFIED—待探针验证]，给只含侧面的撤销清单 + 撤后重新编号提醒；撤完全部侧面仍不足则明确停下）；⑤ Rule 0 合规声明行（仅供 omni_ref_video 参考图槽接线，禁 first_image/keyframe_*，提交前核对「提交 inputs」行）。
- **`tools/video_qc.py` 补画幅 assert（v0.11.0 规划项落地）**：确定性检查层新增 `expect.aspect_ratio`（如 "16:9"）——ffprobe width/height 实测比 vs 声明比（±2% 编码取整容差，方像素口径），不符 = 确定性 FAIL 不得降级（沿用 v1.1.6 fail-closed 收口：upscale_allowed=false、退出码 1、--human-approved 不放行）；无视频流照 v1.1.6 同款 FAIL；声明格式无法解析判 FAIL。provenance 头与 docstring 配置样例同步。证伪腿：画幅配置打 v0.16.0 旧工具 0 画幅行、不符片 INCOMPLETE 放行（旧版无此检查），新工具同配置确定性 FAIL（rc=1）。
- **冒烟 +4 腿（46 → 50）**：credit_probe parse（单价 10/s + 偏差 0% / 漂移 +10% MISMATCH / Flash [UNVERIFIED]）、credit_probe run dry-run（完整 argv + 预算估算 30/600 锚点 + Rule 0 行 + 未知档位拒绝估算，零外呼零积分）、identity_binding（双人示例五段齐全 + 外貌两态口径 + 槽位 2/10 + 超限 C6 警告/撤销清单只含侧面/极端全正面停下）、video_qc 画幅（320x180 vs 16:9 一致 PASS / vs 1:1 不符 FAIL）。全部零网络零积分。
- SKILL §7 现状改写（五件→六件，credit_probe/identity_binding 从「尚不存在」转「v0.17.0 交付」，手工解析探针步骤退役）+ §6 绑定块补生成工具指针；版本 +0.1（新工具属功能变更）；README 双语 Status 徽章与 banner `?v=` 随版 v0.17.0；ROADMAP 双语「Next」第 4 条（点名待建项）移入 Done 并随版 Status 行更新（v0.16.0 漏更的 Status 行 v0.15.0 一并订正）。

### Fixed — 返修（verifybot 独立复验判 1 FAIL + 2 P2 + 1 P3 闭合；纯返修不 bump，版本仍 0.17.0）

- **红线 6 泄露扫描 1 命中（P1）**：`tools/identity_binding.py` docstring 里「示例全部去项目化（角色A/角色B，零◯会项目信息）」一句命中敏感串 pattern——改写为「示例全部去项目化（角色A/角色B）」，旧措辞不在任何 tracked 文件留痕（含本条）。同轮把红线 6 敏感串扫描并入 `tools/selfcheck.sh`（新增泄漏⑤；pattern 串与 `docs/release.md`「泄露扫描命令」逐字节同步，全自排除写法故 selfcheck.sh 不自命中），此后这类漏洞由维护者回合一条命令拦下；`docs/release.md` 红线 6 节与发布步骤①同步标注。证伪腿：注入旧措辞 → selfcheck 泄漏⑤红 → 还原干净复跑 ALL GREEN。
- **identity_binding 槽位号上界（P2-1）**：原 normalize 只查 `slot < 1`、预算段只比计数不比号码——`{"characters":[{"name":"角色A","slot":11}]}` 会报「1 / 10——在预算内」并把「图片11」写满五段（平台槽位只到 image_10）。§④ 预算核算改为「计数超限 ∨ 槽位号越界」双判：计数在预算内但 max(slot) > 10 时出「**C6 越界警告**」（重新编号为连续 image_1..M，撤图非必须、需撤仍按 C6 先撤侧面图）；计数超限路径行为与文案不变。zh/en 汇总行对越界输入不再报「在预算内」，改报越界与硬限值；main() 的 stderr WARNING 同步双判。
- **identity_binding 槽位号整数校验（P2-2）**：`slot: 1.5` 原被 int() 静默截断成 1 且不告警——新增 `_slot_value()`：浮点/布尔/非数字一律显式报错（缺省/空串/0 回落自动编号，与旧 or 语义一致）；角色 slot 与 tail_frame.slot 同款处理。
- **credit_probe parse 负时长（P3）**：`duration <= 0`（同族 `imageCount <= 0` 一并拦）显式报错，不再输出「实测单价 −10.00 灵感值/s」「预算折算 −600」类无意义数字。
- 冒烟 50 腿数不变、覆盖加宽：credit_probe parse 腿增补负 duration / 负 imageCount 报错断言；identity_binding 腿增补 slot 11 越界（C6 越界警告 + 汇总行不报在预算内）与 slot 1.5 显式报错断言。全部零网络零积分。

[0.17.0]: https://github.com/jacky510/kling40-workflow/releases/tag/v0.17.0

## [0.16.0] — 2026-12-31

### Fixed — Copilot 外审返修 C1–C8（MS Copilot 外审意见落地 + 2026-12-31 剧本复审更正令；SKILL 正文+双语模板+工具三面动，版本 +0.1）

- **C1（必修）「prompt 不写外貌」学说精确化**（SKILL §2 + 世界圣经模板 EN+zh）：外审最初判其为夹带学说；Copilot 剧本复审更正——该规则来自本项目实测（剧本 :109，12-30 实测过时文案带偏参考图锚定）。SKILL §2 该句标注 [FIELD 12-30] 并注明根因（实测证明的是「文案与定妆照不一致时带偏锚定」，未证明「写了外貌文案就一定有害」），规则改写为「外貌文案要么不写，写了就必须和定妆照逐项一致」，与 §5.1 rule 2「图片锁形状、文字管颜色动作」按此口径调和；绑定示例恢复颜色与关键服饰写法（`图片1=角色A：深蓝工装、红色安全帽。保持图片1相同的面容、发型与服装。`，示范「写了且逐项一致」的合规形态；示例仍为通用角色，v0.15.0 去项目化目标不变）；世界圣经模板（EN+zh）「正典措辞逐字进 prompt」条款补此例外注。
- **C8 回填剧本实测 [FIELD] 证据**（SKILL §4 Step 3 / 参考图规格 / §5.1）：①道具持法条款——盾类不写持法必然拿反（v7.9 实测）、锤类不写哪只手拿必然消失，回填 Step 3 与 §5.1（持法/左右手逐项写进文字锚）；②参考图规格新增第 9 条「预裁比例」——参考图预先裁成 16:9（v7.9.5 实测），Gate B 自检项 8→9。多镜 vs 单镜版权扫描结论暂不回填（剧本内部两条记录矛盾：§六 v7.2 与实测补充③冲突，待路线探针复测定论后另行回填，本卡不做）。
- **C2 尾帧绑定句补身份锚**（SKILL Step 12 + 交接模板 EN+zh）：绑定句补「人物面容、发型、服装以图片1..k 为准，图片N 只提供场景、座次、光线和位置，不作为身份依据」（对齐 §5.1 rule 5「素材重叠指定哪张说了算」）；参考图规格第 1 条「一图一主体」把尾帧锚列为明确例外。
- **C3 交接表 rule 4 加豁免条款**（模板 EN+zh + 表头导语）：凡使用尾帧参考图锚法的边界豁免「换景别或换角度」，表中「景别衔接」列标注「连续衔接边界」。
- **C4 3s 探针补身份核验**（SKILL Step 12 + 模板 EN+zh）：探针必须用正式片的真实人数；B 段验收除位置核对外逐人对照定妆照评身份（人脸混合与身份累积漂移才是锚法主风险）。预算口径不变（两段各 3s ≈ 60 灵感值，以实际 creditsConsumed 为准）。
- **C5 尾帧截取加选帧与角标检查**（SKILL Step 12 + 模板 EN+zh）：默认末尾 0.5s 抽候选帧挑最清晰一帧（新增候选命令 `-sseof -0.5 -vf fps=10`；原单帧命令 `-sseof -0.05` 保留为「末帧确认清晰」时的快捷路径 [MEAS]）；截好的尾帧检查平台角标/水印（kling45 遗留「尾帧带角标」同源问题）；分镜阶段要求需接力的镜头以静止姿态收尾。
- **C6 槽位预算补取舍顺序**（SKILL Step 12 + 模板 EN+zh）：槽位不足时先撤侧面图（侧面为可选升级，正面定妆照永不撤）[UNVERIFIED—待探针验证]。
- **C7 video_qc 豁免空集警告**（tools/video_qc.py + tests/smoke_test.py）：intended_effects 非空但算出的豁免集合为空时打印一行警告（防「以为豁免生效实际没生效」静默坑）；新增 1 条冒烟腿钉警告与「未豁免 defect 照判 FAIL」（冒烟 45→46 腿）。
- README 双语 Status 徽章与 banner `?v=` 随版 v0.16.0（版本单一真源 = SKILL frontmatter，红线 2）。

[0.16.0]: https://github.com/jacky510/kling40-workflow/releases/tag/v0.16.0

## [0.15.0] — 2026-12-30

### Added — 分段续接（尾帧→首帧）能力：CLI 尾帧参考图锚法；纯文档活，0 灵感值，未实测未生成

- **CLI 尾帧参考图锚法**（Step 12，与 API 路径 `segment_chain.py` 并列；硬切基线不变）[UNVERIFIED on 4.0 — 待 3s 探针回填]：上一镜出片末帧截图（`ffmpeg -y -sseof -0.05 … -update 1`）作**附加参考图**传入 `omni_ref_video`——槽位预算 N 人定妆照+场景图+尾帧 ≤10（image_1..image_10）；提示词绑定句模板 `图片N=上一镜末帧画面：本镜的场景、座次、光线与人物位置从图片N的画面直接开始`；Rule 0 边界（原文原样适用）：尾帧走参考图槽=合规、走 first_image/keyframe=违规；探针规程（两段各 3s、预算 ≈60 灵感值——2×3s×10 灵感值/s 与 §1 单价对账，先验证再铺量，不过则回退硬切基线）。
- **分段交接模板扩展**（`templates/segment-handoff-template.md` EN+zh，登记 §6）：可选尾帧参考图锚法段——截尾帧命令 / 槽位预算 / 挂载清单 / 绑定句模板 / Rule 0 边界 / 探针规程。
- Step 4 分段边界口径同步指向新锚法（默认仍硬切）；版本 +0.1（分段续接能力属功能变更）；banner 双份随版重生成（`?v=v0.15.0` 同步两处）；ROADMAP 双语 Status 行随版。

### Security — 项目信息零泄露整改（维护者令 2026-12-30，范围追加）

- **示例去项目化**：SKILL §2 参考图绑定示例中的真实项目定妆造型描述整句清除 → 通用角色示例（角色A+道具占位；v0.15.0 同版返修起示例不写外貌细节，外貌一律以参考图为准）；Field symptom 句由带人数表述改为「multi-character」（不带人数）；Rule 0 实录与 §5 API 示例中的项目角色代号 → 通用角色表述（角色A）。旧文本不在任何 tracked 文件留痕（含 CHANGELOG 本条）。
- **分段交接模板示例行去项目化**（EN+zh）：项目角色代号与项目道具/服装细节 → 通用示例（CHAR1/CHAR2 / 角色A/角色B / 灰色工装 / 工具箱）。
- **`docs/release.md` 新增「发布前泄露扫描」硬门**（红线 6）：公开镜像同步前敏感串 grep 零命中才可发布（模式含项目名/活动主题词/评选语/场景词/品牌名/真实定妆造型词/台词片段/角色代号文件名/人数措辞旧文本，官方快照豁免，pattern 自排除写法入库防自命中；完整 pattern 见 `docs/release.md` 扫描命令节）。
- 全库扫描结论：`docs/release.md` 扫描命令的全部模式（活动名/主题词/评选语/场景词/品牌名/真实定妆造型词/台词片段/角色代号文件名/人数措辞旧文本）除上述整改点外零命中（影片角色名类命中均为 author/authorization 子串误报）；`定妆照` 为通用制作术语保留；历史冻结条目（已发布 notes / CHANGELOG 旧条目）无项目泄漏命中，无需 errata。

### Fixed — v0.15.0 同版返修（验收缺陷 D1–D9，未发布前闭环，版本仍 0.15.0）

- **探针预算口径**（D1）：尾帧锚法探针预算统一为「两段各 3s ≈ 60 灵感值」（7 处：SKILL §4 Step 12、交接模板 EN+zh、CHANGELOG 本条、ROADMAP 双语、release-notes；2×3s×10 灵感值/s，与 §1 单价对账）。
- **措辞冲突消除**（D2）：「无专用首/尾帧槽位（CLI 参数面）」口径统一（SKILL Step 4 / Step 5 / Step 12、交接模板双语头注）——指 CLI 参数面无专用槽位，与「末帧经参考图槽传入」的锚法并存不矛盾。
- **泄露扫描命令补影片角色名模式**（D3）：Th[o]r / Iron Ma[n] / Captain Ameri[c]a / Black Wido[w] / Wand[a] / Lok[i]，`\b` 词边界自排除写法（实测 `author`/`AUTHORS`/`authorization` 子串零误报 [MEAS]），官方快照豁免不变。
- **README 双语 Status 徽章随版 v0.15.0**（D4，派生自 SKILL version，红线 2）。
- **逐拍重锚示例去职务指代**（D5，SKILL §2 图片4 锚定示例改角色B）。
- **ffmpeg 命令修订**（D6）：补 `-y -update 1`（免覆盖询问与 image2 pattern 告警）；`-sseof -0.1` → `-sseof -0.05`（4 档帧率/时长配置实测取到真末帧，`-0.1` 停在末帧前 1–2 帧 [MEAS]）。
- 交接模板新节标题前补空行（D7，EN+zh）；release-notes 同族两处（`## Fixed` 标题前补空行、`## Notes` 前双空行归一）。
- 参考图绑定示例外貌细节清零（D8）：示例只留道具占位，外貌一律以参考图为准，与剧本口径一致；逐拍重锚示例同批去职务指代。
- 整改记录零旧文本字面引用（D9）：人数措辞旧串不再复写；本节同口径，新旧值一律以类别描述。


[0.15.0]: https://github.com/jacky510/kling40-workflow/releases/tag/v0.15.0

## [0.14.1] — 2026-12-30

### Fixed
- **video_qc issue_level fail-closed regression**: dict entries with explicit `level: "defect"` can now only be exemption-downgraded to `review`; hedge words / empty text can no longer reclassify an explicit defect to `review`/`none` (R2). 3 new smoke assertions, suite stays at 45 legs
- **Doc alignment D1**: intended_effects examples now use literal exemptable-keyword text (打斗带重影 / 云层撕裂); explicitly documented that synonym rewrites (e.g. 多重残影 without the contiguous substring 重影) do NOT trigger exemption
- release-notes-v0.14.0 false assertion corrected; ROADMAP current line bumped

[0.14.1]: https://github.com/jacky510/kling40-workflow/releases/tag/v0.14.1

## [0.14.0] — 2026-12-30

### Added — 制作质量规则补全（参考图规格 / 节拍密度 / 分段交接表 / 分辨率决策 / 失败分诊 / 语速上限 / QC 特效豁免）；纯规则与文档活，0 灵感值，未实测未生成

- **参考图规格**（SKILL §4 Step 3）[EXT 社区实践 + 推断；4.0 未实测——v1.0 门后按实测回填]：八项 Gate B 前逐项自检——一图一主体 / 背景中性 / 布光均匀 / 无遮挡（产品 logo 朝镜）/ 主体占比 ≥1/3（暂定值）/ 清晰度按官方限制 / 服装状态与成片一致 / 同片风格一致；只作准备素材检查清单，**不改变 v1.0 验收门评分标准**（720p 主跑 / 1,490 预算不变）。
- **节拍密度**（Step 4）[EXT pika.art 等社区实践 + 推断；暂定值]：每拍最短 3s、关键动作间留 1–2s 余量、每 10s 最多 3 拍、30s 单镜最多 8 拍；同一拍不叠加「主要动作 + 运镜 + 台词」；超限**删节拍或拆镜头**，不压缩时长硬塞。
- **分段交接表**（Step 4 + §6 新模板）：CLI 路径硬切边界必填——边界 × 光线方向色温 / 各主体服装状态 / 道具位置持有人 / 站位座次 / 时间天气 / 景别衔接七列；下一段 prompt **逐字照抄**表内文字；状态变化永不重置（与 prop-timeline 同口径）。新增 `templates/segment-handoff-template.md`（EN + zh）并登记 §6。
- **分辨率决策**（Step 6）[推断 + EXT dev.to 社区观察]：默认 720p；对白人物脸高 < 画面高 1/6（暂定）/ 群像 ≥3 人需身份辨识 / 交付要求 1080p+ 三条件任一 → 向用户报价建议 1080p（单价 1.5 倍）由用户决定；Flash 命中则按 §0 路由改 4.0。**v1.0 验收门不受影响**（主跑固定 720p、预算 1,490）。
- **失败分诊表**（Step 8）：Gate D 不通过的九类缺陷分诊（首选 / 备选 / 不要做三列）；每类最多重试 1 次、**连续两次失败即停**交用户决策；分诊结论与每笔花费写进 QC 记录，修复片完整重过 Gate D。
- **语速软修上限下调**（Step 10）：1.30× → **1.15×（暂定值）**[推断：对白加速超 ~1.15 倍容易被听出；4.5 曾用 1.30× 属能用但已可闻的上限]；Step 2 同步注明 4.0 语速未实测，v1.0 门 10s 步顺带实测回填。
- **QC 特效豁免**（`tools/video_qc.py`）[本仓分叉，上游 kling45 冻结未同步]：新增 `intended_effects` 配置（设计内特效中文描述列表）与 `EXEMPTABLE_KEYS`（仅「撕裂 / 重影 / 鬼影」可豁免；解剖 / 黑屏 / 水印类**永不豁免**）——命中确凿关键词全部属于豁免集合时降级 review（待复核，不计入 FAIL），模型直接声明 defect 的条目同样适用降级；两个视觉提示词向模型声明设计内特效（面部 / 肢体结构错误仍按缺陷报告）；配置校验 fail-closed（须为非空字符串列表）；provenance 头登记本分叉。冒烟测试 +3（无配置回归 defect / 豁免降级 review 且顶层不 FAIL / 非可豁免词优先 defect）。
- 版本 +0.1（制作规则新增属功能变更）；banner 双份随版重生成（`?v=v0.14.0` 同步两处）；ROADMAP 双语 Status 行随版。

[0.14.0]: https://github.com/jacky510/kling40-workflow/releases/tag/v0.14.0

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

### Changed — 双语 README 按 kling45-workflow 首页标准重写（六元素结构 + 诚实状态框架）；纯文档，0 灵感值，未实测未生成

- **双语 README 重写**（`README.md` / `README.zh-CN.md`，对照公开姊妹仓 kling45-workflow 首页六元素逐一对齐）：① 一句话身份 hero（4.0/4.0 Flash 通用导演、除歌舞剧外全类型、多人锚定旗舰学说）；② 「不只是提示词合集」差异段；③ **Three things 结构**——12+6b 步流程 + 4 门（含 Rule 0 接线学说与 290 灵感值接线事故素材）/ 类型适配表六类 × 三层（首创表述）/ 证据分级 + 快照完整性治理；④ Quick start 双路径（skill 安装 + 工具直用可复制命令，全部按各工具 argv 实际签名核对）+ 宿主能力矩阵整表移植；⑤ 适用边界与实测参数表（3–30s/3–20s 上限、720p 10 灵感值/s、v1.0 门探针双跑顺序、1,490 总预算、类型适配表指引）；⑥ 端到端验证（诚实现状）+ 声明 + 文档表。原「核心学说速览 / 状态 / 目录 / 姊妹仓关系」四节内容并入上述结构（选型路由表并入实测参数节；姊妹仓归属并入工具段与文档表），无信息删除。
- **措辞诚实纪律（本版主旨）**：45 首页第三节「三件事，全部实测」的措辞在 40 版**不得照抄**——多人锚定学说尚未实测。全篇采用「documents battle-tested / doctrine awaiting field validation」诚实框架；类型适配表未实测行逐行标 [UNVERIFIED]；端到端验证节明写「本仓目前没有 AI 生成样片」。
- **事实订正**（重写过程中自查发现并即改）：初稿曾写「4.0 无 1080p 档」——SKILL §0 实为 4.0 生成时选分辨率（720p/1080p/4K，HDR 需 1080p/4K）、只是**无草稿→升档两步管线**（该管线为 4.5 Preview 低价路径）。已按 §0 订正。
- 版本 +0.0.1（0.12.0 → 0.12.1）；banner 双份随版重生成（`?v=v0.12.1` 同步两处）；ROADMAP 双语 Status 行随版。

[0.12.1]: https://github.com/jacky510/kling40-workflow/releases/tag/v0.12.1

## [0.12.0] — 2026-12-29

### Added — 仓自包含化：工具/模板/字体/测试 vendoring + ROADMAP；0 灵感值，未实测未生成

- **工具五件 vendoring**（`tools/`，来源 kling45-workflow @ 25e3086 / v1.2.1，每文件头注明来源仓 + 来源 commit + 适配说明）：`storyboard_svg.py`（Step 4 分镜 SVG）、`video_qc.py`（Step 7 QC 三层）、`title_overlay.py` / `assemble_final.py`（Step 11 后期字幕/拼装；字体环境变量 K45W_FONT_DIRS → KLING40_FONT_DIRS）、`segment_chain.py`（Step 12 接力——**按 §4 Step 12 现行口径改写而非照抄**：CLI omni_ref_video 无首尾帧槽位、尾帧接力仅 API 路径、分段边界硬切；docstring 与下段开工确认清单重写为 kling40 纪律——身份参考不自动携带、每段重绑 image_1..N）。§7 计划的 video_qc 画幅 assert 扩展未随本版实现（v1.0 gate 前置项）。
- **模板六件 vendoring**（`templates/` EN+zh：道具时间线 / 台词动作表 / 世界观圣经）：文件头注明来源；世界圣经按 §4 类型适配表新增「非人物主体（产品/场景/非人角色）锚定字段」一节——40 相对 45 的定位扩展模板化。
- **字体两件 + fonts/README**：`LXGWWenKai-Medium.ttf`、`MaShanZheng-Regular.ttf`（SIL OFL 1.1）。
- **tests/smoke_test.py 适配**：上游 39 腿逐腿核对全部保留（未发现 45 学说特有断言，删除腿 = 0）；改动 = 临时目录前缀 / 字体环境变量随适配 + 新增 vendoring 自证 3 腿；本地全 PASS（42 腿 rc=0，同环境上游基线 39 腿先跑全 PASS）。
- **LICENSE**：MIT 全文（frontmatter 已声明 MIT，补正式文件）。
- **ROADMAP.md + ROADMAP.zh-CN.md**：新建本仓路线图（已达成 / 当前 / 下一步）。
- **SKILL.md 引用同步**：Step 2/4/7/11/12 与 §6/§7 的「reused/inherited from kling45-workflow」改为「本仓 tools/ / templates/（vendored from kling45-workflow @ 25e3086）」；§7 移除「先 clone 姊妹仓」依赖声明。
- 版本 +0.1（仓结构变更）；banner 双份随版重生成；双语 README 徽章与 `?v=` 同步 v0.12.0。

[0.12.0]: https://github.com/jacky510/kling40-workflow/releases/tag/v0.12.0

## [0.11.0] — 2026-12-29

### Changed — 第八轮外审返修（fetch.sh 落盘安全 / 定位贯穿 §5 模板参数化 / 发布顺序 / 探针双确认降级）+ 代理工作须知；0 灵感值，未实测未生成

- **P1-1 fetch.sh 落盘安全重写**：下载一律到 mktemp 临时目录 + `curl -fSL`（失败即报错、跟随重定向、`-w` 解析最终状态码）→ 成功后双哈希并与 §9 清单比对输出**差异报告** → **报告后停止等人工确认**；仅 `--apply` 显式参数下经 `mv` 原子替换原件；禁止 `curl -o "$out"` 直写（grep 0 命中）。新增**内容体检**：实测 klingai 对不存在路径返回 HTTP 200 + SPA HTML 兜底页（非 404）——检出 HTML 兜底页按失败处理，不落盘不写 manifest（证伪腿：BOGUS 路径 → exit 1、目录零落盘）。适配原生 Windows curl 的 MSYS 路径坑（mktemp 路径经 `cygpath -m` 转 C:/ 风格）。
- **P1-2 脚本位置自洽**：脚本开头 `cd "$(dirname "$0")"`，任意目录可执行；「先 cd docs/official-snapshots」指引删除（fetch.sh 用法注释 + README 双语快跑说明同批改）。
- **P1-3 「13 份可重抓」名实统一**：改为「**12 份可重抓 + 1 份仅本地历史留存（part1）**」；脚本结束按实际生成数与清单计数核对（≠12 即 exit 3 中止不替换）；part1 本地缺失明确提示「历史件仅本地留存」、exit 4 不报完整成功。
- **P1-4 multi-elements 组合下载拆分**：PART A / PART B 分别下载、分别校验 HTTP 状态并分别记 manifest（URL/状态码/ETag 或 Last-Modified），各自成功后才拼接生成第三产物；任一段失败即停、不产出正式文件；manifest 组合件来源标 PART A+B 各自 URL。
- **P1-5 探针双确认降级 + 笔数**：撤「恰扣 60 即双确认」——3s × imageCount 1 与 3s × imageCount 2 两次探针**都跑**（1,490 预算已含），联合解读（60 且 30 → 参考图不计费 + 输出条数线性同时成立；不一致 → 逐项归因）；「付费笔数」改「**最多 6 次付费提交**（2 探针 + 2 阶段主跑 × 各最多 2 次）」；README 双语同族同步。
- **P1-6 定位贯穿 §5 模板（架构参数化）**：「one per character」→「one per subject/asset（人物=定妆照；产品=包装图；场景=环境图；非人主体=多角度参考照）」；新增逐拍锚定句模板四型（人脸型/产品型/场景型/非人主体型）；Step 10 加无对白分支（空镜/产品片跳过 voice table、改环境声声明）；空镜 NO SUBJECTS 与场景锚定冲突消解（锚定对象=场景参考图，属第 1–2 层，≠ 无锚定）；座次图/防特征混合改按**主体数量 ≥2** 触发（不按类型一刀切，适配表五行 + 写死规则）；L77 选档表音色路由收口「固定音色（含单人配音）→ 4.0」（与 Flash 无音色管理结论一致）。
- **P1-7 发布流程顺序**：release.md 镜像发布步骤改「全部前置检查（含泄漏 grep + 清单一致性自检）PASS → commit → push → tag → release」；发布后仅复验确认，不得以复验替代前置拦截。
- **P2 全收**：双语 README release notes 链接 v0.10.1 → v0.10.3；历史冻结政策统一表述「原文不可改，只允许追加带日期的 errata」（CHANGELOG 头部 + release.md 版本节奏节两处同步）；证据等级清单补 [EXT]/[HYPOTHESIS] 定义（SKILL + 双语 README 三处同步）；验收参数矩阵四列（参数→服务端回显→可观察效果→无回显结论；`--hdr none`/`--keepOriginalSound false` 保持 [UNVERIFIED]）；场景检测仲裁规则写死（`scene>0.3` 命中 → 人工复核确认是否真硬切，命中≠自动失败）。
- **审核包与结构盘点**：release.md 审核包定义补全（assets/、tools/、全部历史 release-notes 入包，「项目自有全部文件」名实一致）；新增「结构完整性对照」节（发布前 `git ls-files` 对照姊妹仓、缺失标准件逐项标注「有意省略/待补」；verifybot 验收卡固定追加全仓清单对照判据）。
- **新增 AGENTS.md + CLAUDE.md**：代理工作须知一页（对标 kling45-workflow AGENTS.md 结构）；双仓镜像 / 版本真源 / verifybot 验收卡纪律 / 证据分级 / 开发禁区；CLAUDE.md 为同构副本。
- 版本 +0.1（§5 架构参数化属结构变更）；banner 双份随版重生成（v0.11.0）。

[0.11.0]: https://github.com/jacky510/kling40-workflow/releases/tag/v0.11.0

## [0.10.3] — 2026-12-29

### Fixed - P2 返修（Canonical 画幅占位符化 + 历史 notes 冻结提示；0 灵感值，未实测未生成）

- **Canonical 执行模板画幅硬编码清零（P2-1）**：模板 A/B 的 CLI 行与 API omni JSON 样例的 `--aspect_ratio 16:9` / `"aspect_ratio": "16:9"` 改为 `<按交付规格>` 占位——与 Step 6 / §8 第 1 条「按交付规格显式传画幅（竖屏 9:16/信息流均合法）」口径对齐；能力枚举（§0 auto/21:9/16:9/9:16/1:1）、官方 API 支持比例枚举、v1.0 验收门 ④（720p/16:9 固定）与历史实测记述不动。
- **历史 notes 顶部冻结提示（P2-2）**：`docs/release-notes-v0.9.3.md` 与 `docs/release-notes-v0.9.4.md` 各加 1 行顶部提示（历史冻结 + 单一真源：已发布文件一律不再回改；本文件内数值为发布时口径，现行值以 SKILL.md 为准），消除恢复原文带回的失效活指针（730 vs §4 现行 1,490）——CHANGELOG 已发布条目按冻结政策不回改，由头部冻结声明兜底。

[0.10.3]: https://github.com/jacky510/kling40-workflow/releases/tag/v0.10.3

## [0.10.2] — 2026-12-29

### Fixed — 第七轮外审返修（停止规则矛盾/适配表补全/历史冻结+单一真源/泄漏检查大小写；0 灵感值，未实测未生成）

- **文档治理——历史冻结 + 单一真源（根修）**：已发布 CHANGELOG 条目与 release notes 一律不再回改；删除全部代际标注与「现行门内上限」指针句（v0.9.3/v0.9.4/v0.10.0 notes 与 CHANGELOG 0.9.x 条目恢复发布时原文）；CHANGELOG 头部加历史冻结声明；v0.10.1 独立 release notes（`docs/release-notes-v0.10.1.md`）——v0.10.0 notes 内的 v0.10.1 追记段迁出；v0.9.4 notes「§5.1 出处全部可核到官方原文行号」说过头，订正为准确表述（该文件已发布，随镜像仓新 commit 发布，不重写历史）。**发布流程根修**：release.md 废「发布后替换链接」步骤 ⑥——CHANGELOG 链接在 commit 前即写好可预知的发布 URL；[0.10.1] 链接据此改直链（「待发布」第四次即此缺陷的根修）。
- **v1.0 门/预算修正（实测前必修）**：① 停止规则去自相矛盾——删「失败后回探针重验」旧半句，统一为「主跑失败 → 修复后直接重跑主跑，不再探针」；② 探针确认项 ① 措辞改假设口径——「单价与参考图张数无关」属假设（依据：API 积分价格页推断，CLI 灵感值池未验证，§1 两套计费 never mix），由门内探针在 CLI 上实际确认；③ 检查项 ⑤ 改「输出条数 = imageCount（10s 步 1 条；30s 步 2 条），每条样本全过」；④ 检查项 ⑥ 硬切检测改 `ffmpeg -vf "select='gt(scene,0.3)',showinfo"` 场景检测 + 人工完整看一遍（ffprobe 查不出画面内切镜）；⑤ 探针优化（省 30）——先跑 3s × imageCount 2（~60），恰扣 60 则「5 张参考图单价」与「imageCount 2 计费」同时确认、imageCount 1 探针省去，非 60 再补跑区分原因；预算上限仍 **1,490**（含兜底探针 30）；⑥ 双数字并存清零——全库活指针只存 1,490 一个数，历史数字（≈1,400/1,430/730）按历史冻结原则留在原条目不回改；付费笔数在 gate 明示（探针×2 + 主跑×2，各限重跑 1 次）。
- **类型适配表补全**：画幅改「按交付规格显式传画幅（竖屏 9:16/信息流均合法）」（Step 6 与 §8 第 1 条，§0 路由行同族同步；验收门 ④ 仍固定 16:9）；单人/简化路径分流条件改按**单镜头长度**（单镜 ≤30s 且无需连续运镜路线 → 本仓，多段硬切拼接支持任意总长；单镜 >30s 或需连续运镜路线 → kling45）——SKILL §0 与双语 README 四处同步；人数锁改主体计数（EXACTLY <N> PEOPLE → EXACTLY <N> SUBJECTS，GUARD LINE 与 §5 模板同步）；适配表新增「非人角色」行（宠物/吉祥物/机器人：沿用身份层，人数锁按主体计数）；歌舞剧边界写死（凡需生成音乐、或需唱歌对口型的内容不在范围内——无舞蹈 MV、对口型唱歌均含在内）；空镜行身份层「三层全跳」改「第 1–2 层用于场景锚定」（跨段场景连续性同依赖参考图锚定）；②「空转可留」默认做法写死（默认删除，提示词长度宽裕时可保留）。
- **复发与缺口**：README 双语 Status 同步 SKILL 标注（safe to use 表述加「个别推断已就地标注 + §1 版权经济不覆盖」限定、(Optional, strongest) 补 [UNVERIFIED — 层级排序未实测]）；§9 表头「重抓日期见各文件本地 mtime」改「见 manifest.tsv」；泄漏检查改大小写不敏感（-i）并加无 -P 回退（`git grep -niE 'j[a]cky' | grep -vi 'j[a]cky510'`）；Canonical 节补 prefer_multi_shots 注（30s 单镜头漂移验收跑法用 false，通用多镜片保持 true）；§9 哈希不一致处置写明（按索引表「用途」列找出依赖该快照的 [DOC] 结论逐条复核，官方文档更新属漂移非损坏）+ 完整性清单表头注明「原始哈希列仅维护者本地对账；跨环境核对只看规范化列」。

[0.10.2]: https://github.com/jacky510/kling40-workflow/releases/tag/v0.10.2

## [0.10.1] — 2026-12-29

### Fixed — 第六轮外审返修（计费前提/门判定七修 + 类型适配表修正 + 复发三项 + 标注缺口 + 引用与哈希；0 灵感值，未实测未生成）

- **v1.0 门计费与判定七修**：① 门内探针确认项改为「确认 5 张参考图时每秒单价仍为 10 灵感值/s」（§1 [DOC]：参考图不加倍计费、单价与张数无关；「imageCount 线性计费」措辞废止——系与参考图计费的混淆）；② 新增 3s × `--imageCount 2` 探针（约 60 灵感值）入预算——imageCount 2 计费无法由 imageCount 1 探针推出；预算总数复算为 **1,490 灵感值**（30 + 60 + 100×2 + 600×2，含各步主跑重跑 1 次），全库活指针同步；③ 主跑失败**直接重跑、不再探针**（单价已由门内探针确认）；④ 30s 步写死 `--prefer_multi_shots false`，检查项加「成片确为一镜到底（无内部硬切，ffprobe 分段或抽帧核查）」；⑤ 任务详情回显标 [UNVERIFIED]，替代判定 = ffprobe + 输出条数，拿不到回显记录「回显不可得」；⑥ 10s 步只验接线 + 参数生效 + 人数，身份评分归属 30s 步；⑦ 版权扫描拒算失败——消耗该步 1 次重跑额度。
- **类型适配表修正**：产品类身份层 1–2 层保留并锚定产品（logo 变形/包装走样/瓶身比例 = 与人脸漂移同机制），每拍重锚对象换成产品；广告固定代言人叠加规则（固定出镜者 → 叠加单人行/多人行身份层）；自有商标补「平台扫描不知归属、可能误拦 [UNVERIFIED] → 先 3s 探针；品牌字/logo 优先后期叠加」；配乐与音乐授权确认落 Step 11；单人行「补什么」精确化（1 张正面定妆照必配）；「本仓简化路径」定义写死（≤30s 且无需连续运镜路线 → 本仓；否则 → kling45，README 双语四处同步）；§5 LOCATION MAP / Step 3 座次图 / Step 6 voice table 三处加「按 §4 类型适配表」。
- **复发三项**：CHANGELOG [0.10.0] 链接改已发布 tag；release.md 发布步骤 ⑤ 后加强制步骤（替换 CHANGELOG 链接为新 tag + 内容泄漏 grep 公开文件 0 行 + 重跑推送前检查）；SKILL §4 三层口径标注去人名（改「维护者确认」）；release.md 自检补内容泄漏检查（文件名 glob private/ip-probes + 内容 grep 卡号/用户名/本机路径，字面量自排除写法避免本文件自命中）。
- **标注缺口**：选档表「Flash 可承载单人/双人」「身份锚定两档都完整」「can repair drifted characters post-hoc」三处标 [UNVERIFIED — 接口支持≠效果实测]；§1 版权经济学注明不算 §1 safe 标签覆盖；Status 改「以 [DOC]/[MEAS] 为主，个别推断已就地标注」；Step 6 multi-shot 措辞降级（[MEAS] 仅参数存在与默认值，效果 [UNVERIFIED]）；Step 7/§8 补 [FIELD on 4.5]；Elements「strongest」补 [UNVERIFIED — 层级排序未实测]；Watch item「即将上线」补 [DOC manual]；§5.1 标题改 Community-reported。
- **引用与哈希**：手册引用统一「manual §5.1」（§0 选档表两处 + F1/F3/F4）；§5.1 第 4 条交叉引用 +DIALOGUE → +IDENTITY RE-ANCHORS；Watch item 重评对象 Step 11 → Step 12（拼装）；长度指标单一化（[DOC] 字符上限为可操作计数，8,000 tokens 降为软目标）；Path B 行号引用改「章节+锚点短句」（§1 同族一处一并修正）；§9 哈希三行（part1/elements-api/multi-elements）标「预期不一致 vs 重抓（原因）」，「复算一致」措辞区分本地复算与跨环境核对；release-notes-v0.9.4 发布后编辑补 errata 注。

## [0.10.0] — 2026-12-29

### Changed — 第五轮外审返修（Copilot 五审全条目收口）+ 定位令落地（类型适配表 / 学说分级 / v1.0 门八修 / 哈希双列）

- **版本号按 release.md +0.1 规则定为 0.10.0**（v0.9.4 已新增 §5.1/Step 6b/定位扩展；自 v0.9.4 起新增章节 → 次版本 +0.1）。
- **定位令落地**：SKILL.md H1 与 frontmatter description 改通用定位（General-purpose Kling 4.0 / 4.0 Flash video production workflow — all genres except song-and-dance musicals），多人身份锚定表述为「旗舰学说 / 最难场景样板」而非仓边界。
- **学说分级标注**：多人真人身份锚定 = 唯一经过（待）实测的学说（[FIELD on 4.5]，4.0 待 v1.0 门实测）；其余类型（单人/产品/空镜/广告/动画风格化…）一律标 [UNVERIFIED — 流程骨架适用，doctrine 未实测]。§5 写实锁（photoreal; no cartoon/CG）参数化为「按类型声明」——动画/风格化类型关闭该锁。
- **§4 新增类型适配表**：多人剧情/单人/产品广告/空镜/风格化动画五类，每类三列（跳过哪些步 / 关闭哪些规则 / 补什么）；「关闭哪些规则」按三层口径（①保留且有用 ②空转可留 ③必须关），保留项的跨类型通用性照实标注为 [EXT]+多人实测外推（单人场景未单独实测）。产品/广告特别注明：自有商标展示合法且必要（§3 版权学说仅约束第三方 IP）；背景音乐一律后期（本管线不做音乐生成，此为歌舞剧被排除的原因）。
- **模板去 5 人硬编码**：EXACTLY 5 PEOPLE / 图片1..5 / no sixth person 等改按实际人数参数化（EXACTLY <N> PEOPLE / 图片1..图片N / no undeclared extra person）；模板 A 的 5 张 `--image` 与 10s 门样例降为「多人样板示例」。
- **README 双语与选型表矛盾修复**：单人归属统一为「单人简单场景可走本仓简化路径，单人复杂长镜走 kling45」——双语 README 选型表、姊妹仓经验法则与 SKILL §0 三处统一。
- **上轮 4 项未闭环**：§0「mixing references with first/tail frames」限定 4.0（不含 Flash），混用语义标 [UNVERIFIED]；Step 8「4.0 全时长可修」改标 [UNVERIFIED]（omni Path A 文档无明示时长上限）；Step 8 Path B 图片上限按 multi-elements 快照 L60-61 原文分列（增加元素 1–2 张 / 编辑元素仅 1 张），图片上限两说法并述矛盾消除；Status 行 §5 拆分（官方七段骨架可安全使用，自加段落与 §5.1 按各自 [FIELD]/[EXT] 标注）。
- **v1.0 门八修**：① 预算上限写死 1,430 灵感值（≈1,400，含各步主跑重跑 1 次；3s 探针不设重跑、失败即停报批）；② 打分改全片人工完整看 + 逐角色取全片最差时刻 ≥4（开头/中段/结尾抽点口径废止）；③ 1–5 分锚点定义照单写入并冻结（5=同一人看不出差异…1=换人或混脸）；④ 压力拍参数写死（转头 40°、短暂遮挡 0.8s、起立、走动）且只放 30s 步（10s 步不加压力拍）；⑤ 参数生效检查改效果核（任务详情回显参数逐项一致 + imageCount=1 只出 1 条 + ffprobe 画幅/分辨率），不再只看「提交成功且无参数告警」；⑥ 检查项③台词-说话人-口型补阈值 ≤0.5s 且仅指定说话人动嘴（对齐 Step 10）；⑦ 测试剧本每次修改另存新版本并记录改动、评分标准冻结不可改；⑧ imageCount 线性计费与参考图单价随张数关系一并入首个 3s 探针确认。
- **§9 哈希双列**：快照完整性清单改「原始抓取哈希 + 规范化哈希」双列；规范化步骤写进 fetch.sh `norm()`（去 BOM / CRLF→LF / 去文件头注释块与首部空行，sed 实现不给缺尾换行文件补 `\n`）；fetch.sh 每次运行写 manifest.tsv（file/URL/UTC 时间/HTTP 状态/ETag 或 Last-Modified/字节数/双哈希）；自审无 cookie/token/本地路径；13 份原始哈希经本地件全量复算一致。
- **§7**：`segment_chain.py` 标注仅 API 路径适用（CLI 分段边界为硬切，用不上）。
- **§5.1 四处矛盾收敛**：≤11,000 字符 [DOC] 与 ≤8,000 tokens [EXT] 双口径写明并存与适用面（API 硬限 vs 社区质量预算，取更紧者）；超长删减次序统一（先缩台词 [DOC §5]，后删 VISUAL DETAILS [EXT 社区段]，re-anchors 永不删）；参考图数量与 Step 3 统一为「正面必配，侧面可选升级（2 张/人，5 人即满 10 张上限）」；「our field runs passed with a long negative guard line」补 [FIELD on 4.5]。
- **公开仓残留清理**：[0.9.0] 死链改文字（公开镜像仓历史自 v0.9.3 起，无 v0.9.0 tag，发布实物存私有存档）；[0.9.1]/[0.9.2]/[0.9.3] 链接对公开仓实际 tag（v0.9.3）核对无误；双语 README「Release notes」链接改指 v0.9.4；API omni JSON 样例 voice 对象补 `id` 字段、prompt 补 `@voice_1` 引用，对齐快照 omni-api L95-96 结构与 @id 引用语法。
- **门面**：双语 README 徽章与 banner `?v=` 随版本真源升至 v0.10 / v0.10.0；banner GIF 按 frontmatter 重新生成（版本戳同步）。

[0.10.0]: https://github.com/jacky510/kling40-workflow/releases/tag/v0.10.0

[0.10.1]: https://github.com/jacky510/kling40-workflow/releases/tag/v0.10.1

## [0.9.4] — 2026-12-29

### Changed — 第四轮外审返修（P0×3 + P1×8 + v1.0 验收门写死 + 快照方案补强）

- **Scope 扩展**：仓定位从「多人真人写实短片」扩为「除歌舞剧外全类型视频制作」（写实剧情/广告/产品/场景/单人 vlog…）——SKILL.md frontmatter description 与正文首段定位句同步放宽；多人真人身份锚定降为旗舰学说/样板场景，不再是仓级边界；doctrine 内容不变。歌舞剧不适用原因（需音乐生成/舞蹈编排，本管线未覆盖）在 README scope 一句说明。
- **Canonical commands 拆双模板（P0-2）**：模板 A（默认）仅参考图——无 `--elements`、无 Elements 占位符；模板 B 带 `--elements`，整段标 [UNVERIFIED]（依赖 API/CLI 账号 ID 互通）；整节加头注 **[MEAS-parse only]**——仅验证参数可解析（发布包 parseFlags/argv/活体探针），服务端是否接受 `--hdr none`/`--imageCount`/`--keepOriginalSound`/elements JSON 未实提交，服务端接受度列入 10s 验收门检查项；inputs 日志「正确形态」样例标注为推断格式，待首跑后以真实日志替换。
- **CLI 分段边界 = 硬切（P0-3）**：CLI omni_ref_video 无尾帧槽位可抽，分段接力在 CLI 路径为硬切，切点在分镜阶段（Step 4）即定在分段边界；尾帧抽帧接力仅适用 API 路径。Step 4 与 Step 12 同步改写。
- **API 路径补细节 + 降级为参考（P0-4）**：节头注明「API 路径仅供参考；v1.0 验收只覆盖 CLI + 参考图路径」；补端点官方真实路径（`api-beijing.klingai.com/omni-video/kling-4.0`，快照 omni-api L234，外部评审误判已复核保留）、轮询 `GET /tasks?task_ids=`、鉴权 Bearer、参考图托管（url/base64，L126；file_upload 或自备）、计费口径（Open-Platform 积分账户，与 CLI 灵感值不同池）、voice contents 与说话人绑定写法（element/voice 的 id 结构，L95-96）。
- **版权结算挪 Step 6b（P1-1）**：紧跟每次生成执行输出扫描，Path A/B 修复任务同样过扫描；原 Step 9 槽位保留防重编号（版本规则见 release.md）。
- **Step 8 Path A CLI 槽位写明（P1-2）**：`--video=video_1..5` 按 CLI 实时声明；CLI 槽位与 API 语义 base_video/feature_video 的对应关系标 [UNVERIFIED]。
- **30s 漂移探针成本口径两代对齐（P1-3 → F-1）**：P1-3 曾把单条 290（4.5 实测）粗校准为 ~300；F-1 复核发现 v1.0 门内该步以 `--imageCount 2` 一次产出两条 = 60 输出秒 × 10 灵感值/s ≈ 600，故 release-notes v0.9.3「未验证欠账」条目改记双条 ≈600，三项合计 30（3s 探针）+ 100（10s 主跑）+ 600 = **730 灵感值**，与 SKILL.md §4 停止规则上限一致。
- **口径统一（P1-4）**：§2 Camera doctrine 标 [FIELD on 4.5]、「宽景漂移不明显」补 4.0 未验证标注；§8 第 2 条补模型归属（on 4.5）；§0「architectural, not hope-based」改为「architecturally supported（待接线正确的实跑确认）」；§2 三层锚定改「按可用性启用（CLI-only 项目第 3 层不可用）」；「two-layer quality doctrine」与 Step 7 统一为三层口径。
- **证据计数统一 ×11（P1-5）**：release-notes v0.9.1/v0.9.3 的 10 改 11。
- **CHANGELOG 发布表述统一（P1-6）**：0.9.1–0.9.3 已随 v0.9.3 发布，历史条目的发布状态表述统一（已发布条目不再标注待发布）。
- **公开文件去过程叙述（P1-7）**：README/release.md 的发布回合措辞统一为「维护者回合」；CHANGELOG/release-notes 清理看板卡号与验收过程叙述——公开文件只写改了什么，过程证据留在看板。
- **版本规则备忘（P1-8）**：自本版起「新增章节/重编号步骤 → 次版本号 +0.1」写入 `docs/release.md`。
- **v1.0 acceptance gate 写死（§4）**：评分（每角色对照定妆照并排 1–5 分、每人每时间点 ≥4）；评审（用户本人 + 1 名未参与制作者独立打分取低者）；测试剧本（prompt 原文预先存档，必含压力拍——起立/走动/转头/短暂遮挡）；样本（30s 用 `--imageCount 2` 一次两条，双过才算）；检查项（人数零重复、无定格肖像开头、台词-说话人-口型对应、ffprobe 分辨率/画幅断言、服务端全参数接受）；内容（验收片零 IP 元素）；范围（仅 CLI+参考图路径，API/尾帧/Elements/voice 维持 [UNVERIFIED]）；停止规则（主跑各限重跑 1 次、总预算上限 730 灵感值，超限停下报批）。
- **快照方案补强（§9）**：行号引用锚点化说明（第三方复现以「章节标题 + ≤20 字锚点短句」为准）；新增 13 份快照完整性清单（sha256 + 抓取日期 + 字节数，只公开哈希）；elements-api 人工整理版定性（依赖其的 [DOC] 结论标注「已按人工整理版核对，原始抓取件待复核」）；part1/voice-customization 引用处标「不可复现」；补抓 voice-customization 快照（fetch.sh 增至 13 份）；release.md 备忘 private-notes 需私有备份。
- **§5.1 新增外部实践学说 [EXT]**：4.0 多参考选角规则（禁合影选角/一词一职/锁左右位/逐镜重锚/重叠素材指定胜者）、证据描述取代形容词、官方「少用否定句」与 GUARD LINE 的张力（保留并标注为开放优化）、4.0 prompt ≤8000 tokens、4.5 不迁移技巧清单。

[0.9.4]: https://github.com/jacky510/kling40-workflow/releases/tag/v0.9.4

## [0.9.3] — 2026-12-29

### Fixed — v0.9.2 验收返修

- **G-1（P1）**：§4 Canonical commands 块 10 个生成参数补 `--` 前缀（原为 MCP 风格裸 `name=value`：已发布 CLI `parseFlags` 只认 `--key=value`/`--key value`，裸形式落入 `positional`——照抄提交会污染 prompt、静默丢弃 `elements`、`aspect_ratio` 回落 `auto`）。修后以三件套复跑实证（发布包 `parseFlags` 源码抽取复跑 / 假 `kling` 真实 shell 分词 argv / 虚模型名活体差分探针，均在 `resolveModel` 抛错中止、0 灵感值 0 生成）：`positional` 为空、10 个生成参数全命中 `flags`、argv 全为 `--name value` 形态。
- **INFO-2（口径注记）**：v0.9.2 条目中的 `hdr=false`→`hdr=none`、`imageCount=5`→`imageCount=1` 系引述改前值的元叙述，属历史记录、不删改；本条即为「CHANGELOG 对改前值的引述不计残留」的豁免声明（`hdr=false`/`imageCount=5` 在 SKILL.md/README/docs 正文 0 命中）。
- **INFO-3**：§9 快照索引补两行差异说明——multi-elements（本地头注释/BOM 位置/图片占位 vs 重抓件差异）、llms-index（本地落盘为 CRLF 行尾、线上为 LF，去 BOM + 行尾归一后内容与线上逐字节等价、差异纯为行尾——行号/条目引用不受影响）；既有 manual L47/L67/L116 引用未动。
- **INFO-4**：补 `docs/release-notes-v0.9.2.md`（0.9.2 为纯修复版、CHANGELOG 已披露；release notes 序列补齐至当前版本）。
- **manual 快照全量重抓修复**：50000 字符截断缺陷修复——curl 全量重抓 82883 B/1169 行 LF（重抓两次逐字节一致），补齐 §7.2/§8/§9/§10 共 253 行，覆盖率 86.8%→100%；fetch.sh 归因订正（manual 截断 / elements-api 包装层人工整理 / part1 行尾三因分离）。

0.9.1–0.9.3 未单独发版，随 v0.9.3 一并发布。

[0.9.3]: https://github.com/jacky510/kling40-workflow/releases/tag/v0.9.3

## [0.9.2] — 2026-12-29

### Fixed — 验收复验清单外发现项返修

- **F-A（P1）**：§4 Canonical commands 块改为可直接执行——`hdr=false`→`hdr=none`、`imageCount=5`→`imageCount=1`（注明语义=每次请求视频条数 1–4，非定妆照张数）、`elements` 改 JSON 数组形态、伪 `inputs:` 行改真实 CLI 槽位 `--image`（按序填 image_1..N；video/audio 槽位=--video/--audio）并补续行 `\`。实时声明源：`kling omni_ref_video --help` @ kling-video-v4_0（2026-12-29 复核）。
- **F-B（P2）**：§1 HDR 增量单价写反订正：**1080p +¥0.3/s · 4K +¥0.5/s**（源 docs/official-snapshots/kling-pricing-video.md L62；v0.9.0 预存缺陷，非 v0.9.1 引入）。
- **F-C（P2）**：fetch.sh 可复现性收口——part1 标注不可重抓（URL 与 full 相同，重抓=1208 行全文覆盖 689 行历史对照）并跳过；multi-elements 改为 PART A（create）在前 + PART B（总览）在后 + 头注释，与本地实物一致；§9 索引注明 manual 为 HTML 包裹版 / elements 为人工整理版（重抓为纯 markdown；行号引用 L47/L67/L116 已核未失效）。
- **F-D（INFO）**：0.9.1 条目证据计数订正为 ×11（实际枚举 11 条）；「observed (n=1 per probe)」表述订正为实际落库形态（实证细节移入私有笔记，口径「每探针 n=1」）。
- **F-E（INFO）**：release.md 红线 3 写回可执行凭据抽查命令 `git grep -niE "bearer [a-z0-9]{20,}"`（泛化措辞；「快照内可入库」失效前提随快照撤库一并删除）。
- **F-F（INFO）**：§1 标题抓取日期 2026-12-28 → 2026-12-28/29，与 §9 一致。

[0.9.2]: https://github.com/jacky510/kling40-workflow/releases/tag/v0.9.3

## [0.9.1] — 2026-12-29

### Changed — 外审返修（MS Copilot 审查 2026-12-29）+ 合规收口（拍板 A/B）

- **P0×6**：Status 章节号错位纠正为三分口径（§0/§1/§5 可安全使用；§2/§3/§4 反漂移与版权系 4.5 实证外推，4.0 上待验证——SKILL/README/release-notes 三处同步）；修复步骤去「仅 4.0 独有」的过度表述（4.0 全时长可修，Flash 仅 3–20s）；编辑修复成本口径重写（价格页两路径实算：生成含待编辑视频 ×2 = 6 积分/5s 反比全新生成贵；专用多模态编辑端点 3积分/5s@720p 但约束多——「远比重新生成便宜」的不实表述删除）；多角色+尾帧接线写死（API omni 有 last_frame/middle_frame+refer_image 槽位 [DOC]，CLI omni_ref_video 无首尾帧槽位 [MEAS 12-29]，混用语义 [UNVERIFIED]）；分段接力写死 omni 接线；新增 Canonical commands 节（CLI 全参数模板 + API contents JSON 样例 + inputs 日志对照样例 + 引用语法四写法对照表）。
- **P1 证据分级×11**：漂移机制→[HYPOTHESIS]；dev.to→[EXT]；frontal refs→[UNVERIFIED on 4.0]；三层锚定「most of the benefit」→[UNVERIFIED]；尾帧「减半漂移」收益表述→[UNVERIFIED]；640×640 事故→[FIELD on 4.5]+[DOC on 4.0] 并归因首帧非参考图；「confirmed」触发实证细节移入私有笔记（口径「每探针 n=1」）；2.25× 去 [MEAS] 去 draft；4.4字/s 与 tempo≤1.30×→[FIELD on 4.5]；0.9.0 条目「8条全部实测」→「5 实测+3 文档/推算」；release-notes「每条可溯源行号」→实事求是表述。
- **P1 流程×8**：价格探针挪 Gate B 后（Step 6 入口执行，Step 1 只留区域检查+预算上限）；Gate D 落 Step 7；修复挪到 7 与 11 之间（流程重编号：修复=Step 8，assembly=Step 12）且修复片重过 Gate D；API/CLI 账号 ID 互通标 [UNVERIFIED] 入 v1.0 探针清单；工具依赖写明 clone kling45-workflow v1.2.0+ 与 credit_probe.py/identity_binding.py 尚不存在的事实；4.0 提示词长度上限（纯 EN 26k / 纯非 EN 11k，与 Flash 同口径 [DOC omni-api L102]）+ 五角色长度预算；v1.0 门改两步（10s 接线 + 30s 漂移），通过标准（逐角色人工身份打分 + 人数零重复）事先写入 SKILL；GUARD LINE 移除猫类排除词条，no text 与剧情内招牌的优先级写明。
- **P2**：§9 引 kling45 v1.1.9→v1.2.0；快照数统一为 12 份 + §9 快照索引；3s 探针成本改 4.0 口径（≈30 灵感值，原为 4.5 价 12 灵感值）；Flash 分支编号改 F1–F5；[DOC] 抓取日期统一「2026-12-28/29」；manual L47/L67/L116 行号引用对照快照原文核实无误。
- **合规 A（快照撤出公开仓）**：12 份官方快照 `git rm --cached` + .gitignore（本地保留，证据链不丢）；新增 `docs/official-snapshots/fetch.sh`（curl 重抓命令组，URL 与文件一一对应，注明抓取日期 2026-12-28/29）；§9 Sources 改「本地路径 + 官方 URL」双写；README 目录节同步；本条即 v0.9.1 对此变更的披露。
- **合规 B（版权内容泛化）**：§1/§3/§8 版权规避内容改写为平台中立通用原则，触发词与损失实证细节移入 `docs/private-notes-ip-probes.md`（不入库，本地保留）；release.md 内部运维措辞泛化；下方 [0.9.0] 历史条目仅对触发词/损失数字做最小脱敏（结论未改）。

### Not yet validated（v1.0 前欠账）

- 10s 接线验证 + 30s 漂移验证（通过标准已写入 SKILL §4 v1.0 gate）；
- API omni last_frame/refer_image 混用语义、API/CLI 账号 ID 互通、多模态编辑端点多角色适用性；
- Flash 灵感值汇率探针、first_frame 单锚探针；4.0/Flash 版权抽签概率实战积累。

[0.9.1]: https://github.com/jacky510/kling40-workflow/releases/tag/v0.9.3

## [0.9.0] — 2026-12-29

### Added — initial public release (draft quality status)

- **§0 选型路由**：4.0 / 4.0 Flash / 4.5 Preview 三档对比表 + 需求→选档决策表（正式片三要素路由：超 20 秒 / 超 720p / 多人固定音色，占一落 4.0，全不占落 Flash）+ aspect_ratio 官方全集注 + 2026-12-29 supersession notice（DOC > MEAS 三处修正：4.5 Preview 实有 refer_image 多图参考、显式 aspect_ratio、1080p 直出）。
- **§1 计费**：双体系（Open-Platform 积分 vs 会员灵感值）+ 实测单价（4.0 720p = 10 灵感值/s；4.5 480p = 4 灵感值/s）+ 版权抽签成本学说。
- **§2 身份学说**：漂移机制 + **Rule 0 接线硬规则**（多人身份锚定仅存在于 omni_ref_video 与 Elements；image_to_video 的 first_image/keyframe 非身份参考，[FIELD 290 灵感值事故] + [DOC 手册 L116/L47/§6.9]）+ 三层锚定 + 运镜学说。
- **§3 版权过滤学说**：输出端扫描概率性实测（同周期两次提交一过一拒，拒者全额计费无交付）；3s 探针二分法；知名商标台词拉丁字原文硬触发、本地化措辞过审 [FIELD probe]（触发词与损失细节自 v0.9.1 起撤出公开仓，见私有笔记）。
- **§4 十二步流程 + 4 门**（A 剧本 / B 参考帧 / D 成片 QC / C 终审）+ Flash 分支表（5 处差异按步骤号落位）。
- **§5 提示词架构**：官方七段式（案例 1/6.3/6.6）+ 官方扩展段（case 9② 旗舰示范 8 段）+ 关键帧三模板端点映射（首帧/首尾帧/尾帧）+ 本仓附加段（DIALOGUE / GUARD LINE / IDENTITY RE-ANCHORS）。
- **§8 踩坑清单**：8 条中 5 条实测命中 + 3 条文档/推算。
- **§9 证据链**：9 份 klingai.com 官方文档快照入库（`docs/official-snapshots/`，抓取于 2026-12-28/29，约 500KB）。

### Not yet validated（v1.0 前欠账）

- 一次接线正确的 `omni_ref_video` 多角色实测（10s 五人探针，约 100 灵感值）；
- Flash 灵感值汇率探针、first_frame 单锚探针；
- 4.0/Flash 版权抽签概率只能实战积累。

[0.9.0]: 公开镜像仓重建历史后无 v0.9.0 tag（干净单 commit 种子自 v0.9.3 起）——v0.9.0 发布实物存于私有存档，公开链自 v0.9.3 起
