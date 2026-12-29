# Changelog

All notable changes to kling40-workflow. Version single source: `SKILL.md` frontmatter (`version:`).

## [0.9.4] — 2026-12-29

### Changed — 第四轮外审返修（P0×3 + P1×8 + v1.0 验收门写死 + 快照方案补强）

- **Scope 扩展**：仓定位从「多人真人写实短片」扩为「除歌舞剧外全类型视频制作」（写实剧情/广告/产品/场景/单人 vlog…）——SKILL.md frontmatter description 与正文首段定位句同步放宽；多人真人身份锚定降为旗舰学说/样板场景，不再是仓级边界；doctrine 内容不变。歌舞剧不适用原因（需音乐生成/舞蹈编排，本管线未覆盖）在 README scope 一句说明。
- **Canonical commands 拆双模板（P0-2）**：模板 A（默认）仅参考图——无 `--elements`、无 Elements 占位符；模板 B 带 `--elements`，整段标 [UNVERIFIED]（依赖 API/CLI 账号 ID 互通）；整节加头注 **[MEAS-parse only]**——仅验证参数可解析（发布包 parseFlags/argv/活体探针），服务端是否接受 `--hdr none`/`--imageCount`/`--keepOriginalSound`/elements JSON 未实提交，服务端接受度列入 10s 验收门检查项；inputs 日志「正确形态」样例标注为推断格式，待首跑后以真实日志替换。
- **CLI 分段边界 = 硬切（P0-3）**：CLI omni_ref_video 无尾帧槽位可抽，分段接力在 CLI 路径为硬切，切点在分镜阶段（Step 4）即定在分段边界；尾帧抽帧接力仅适用 API 路径。Step 4 与 Step 12 同步改写。
- **API 路径补细节 + 降级为参考（P0-4）**：节头注明「API 路径仅供参考；v1.0 验收只覆盖 CLI + 参考图路径」；补端点官方真实路径（`api-beijing.klingai.com/omni-video/kling-4.0`，快照 omni-api L234，外部评审误判已复核保留）、轮询 `GET /tasks?task_ids=`、鉴权 Bearer、参考图托管（url/base64，L126；file_upload 或自备）、计费口径（Open-Platform 积分账户，与 CLI 灵感值不同池）、voice contents 与说话人绑定写法（element/voice 的 id 结构，L95-96）。
- **版权结算挪 Step 6b（P1-1）**：紧跟每次生成执行输出扫描，Path A/B 修复任务同样过扫描；原 Step 9 槽位保留防重编号（版本规则见 release.md）。
- **Step 8 Path A CLI 槽位写明（P1-2）**：`--video=video_1..5` 按 CLI 实时声明；CLI 槽位与 API 语义 base_video/feature_video 的对应关系标 [UNVERIFIED]。
- **30s 漂移探针成本口径两代对齐（P1-3 → F-1）**：P1-3 曾把单条 ~290 校准为 ~300；F-1 复核发现 v1.0 门内该步以 `--imageCount 2` 一次产出两条 = 60 输出秒 × 10 灵感值/s ≈ 600，故 release-notes v0.9.3「未验证欠账」条目改记双条 ≈600，三项合计 30（3s 探针）+ 100（10s 主跑）+ 600 = **730 灵感值**，与 SKILL.md §4 停止规则上限一致。
- **口径统一（P1-4）**：§2 Camera doctrine 标 [FIELD on 4.5]、「宽景漂移不明显」补 4.0 未验证标注；§8 第 2 条补模型归属（on 4.5）；§0「architectural, not hope-based」改为「architecturally supported（待接线正确的实跑确认）」；§2 三层锚定改「按可用性启用（CLI-only 项目第 3 层不可用）」；「two-layer quality doctrine」与 Step 7 统一为三层口径。
- **证据计数统一 ×11（P1-5）**：release-notes v0.9.1/v0.9.3 的 10 改 11。
- **CHANGELOG 发布表述统一（P1-6）**：0.9.1–0.9.3 已随 v0.9.3 发布，历史条目的发布状态表述统一（已发布条目不再标注待发布）。
- **公开文件去过程叙述（P1-7）**：README/release.md 的发布回合措辞统一为「维护者回合」；CHANGELOG/release-notes 清理看板卡号与验收过程叙述——公开文件只写改了什么，过程证据留在看板。
- **版本规则备忘（P1-8）**：自本版起「新增章节/重编号步骤 → 次版本号 +0.1」写入 `docs/release.md`。
- **v1.0 acceptance gate 写死（§4）**：评分（每角色对照定妆照并排 1–5 分、每人每时间点 ≥4）；评审（用户本人 + 1 名未参与制作者独立打分取低者）；测试剧本（prompt 原文预先存档，必含压力拍——起立/走动/转头/短暂遮挡）；样本（30s 用 `--imageCount 2` 一次两条，双过才算）；检查项（人数零重复、无定格肖像开头、台词-说话人-口型对应、ffprobe 分辨率/画幅断言、服务端全参数接受）；内容（验收片零 IP 元素）；范围（仅 CLI+参考图路径，API/尾帧/Elements/voice 维持 [UNVERIFIED]）；停止规则（主跑各限重跑 1 次、总预算上限 730 灵感值，超限停下报批）。
- **快照方案补强（§9）**：行号引用锚点化说明（第三方复现以「章节标题 + ≤20 字锚点短句」为准）；新增 13 份快照完整性清单（sha256 + 抓取日期 + 字节数，只公开哈希）；elements-api 人工整理版定性（依赖其的 [DOC] 结论标注「已按人工整理版核对，原始抓取件待复核」）；part1/voice-customization 引用处标「不可复现」；补抓 voice-customization 快照（fetch.sh 增至 13 份）；release.md 备忘 private-notes 需私有备份。
- **§5.1 新增外部实践学说 [EXT]**：4.0 多参考选角规则（禁合影选角/一词一职/锁左右位/逐镜重锚/重叠素材指定胜者）、证据描述取代形容词、官方「少用否定句」与 GUARD LINE 的张力（保留并标注为开放优化）、4.0 prompt ≤8000 tokens、4.5 不迁移技巧清单。

[0.9.4]: 未发布——本地 commit，push/tag/release 留维护者回合（公开仓镜像流程见 release.md）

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

[0.9.0]: https://github.com/jacky510/kling40-workflow/releases/tag/v0.9.0
