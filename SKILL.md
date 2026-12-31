---
name: kling40-workflow
description: "General-purpose Kling 4.0 / 4.0 Flash video production workflow — all genres except song-and-dance musicals. Forged on the hardest case: multi-character live-action identity anchoring (the flagship doctrine / hardest-case template, not a repo boundary). Built on official docs (fetched 2026-12-28/29), CLI-measured parameters, and one field-test cycle. Draft — field validation in progress."
version: 0.18.0
license: MIT
compatibility: Claude Code / Codex / Cursor / Gemini CLI / Hermes Agent / any skill-capable agent
---

# kling40-workflow · Kling 4.0 / 4.0 Flash General-Purpose Video Pipeline (Draft)

A general-purpose production workflow for **video production on Kling 4.0 / Kling 4.0 Flash** — all genres except song-and-dance musicals (live-action drama / ads / product / scenes / solo vlog…). Forged on the hardest case: **photoreal, multi-character dialogue films**, with per-character identity anchoring (the drift killer), explicit aspect-ratio control, native multi-voice dialogue, and a three-layer quality doctrine (deterministic + AI-vision sampled frames + mandatory human full-watch, see §4 Step 7). Companion to `kling45-workflow` (same author; 4.5 Preview long-take pipeline). This draft must pass field validation before v1.0.

> **Evidence levels used throughout** — every claim is tagged:
> **[DOC]** official documentation (klingai.com/document-api, fetched 2026-12-28/29); **[MEAS]** measured via `kling who_am_i` / CLI probe (CLI 0.5.10, region klingai.com, membership credits); **[FIELD]** our own generation runs (2026-12-28, 5-character meeting-room comedy, full-length attempts on 4.5 + price probes on 4.0); **[UNVERIFIED]** plausible but not yet tested — must be probed before relying on it. **[EXT]** third-party community / external practitioner experience — not official documentation and not our own field runs (source convergence noted where applicable; re-validate before relying). **[HYPOTHESIS]** mechanistic reconstruction consistent with community evidence — not officially documented, not directly measured; treat as a working model and re-validate before relying.

> **Status**: §0/§1 (model facts, billing) are primarily [DOC]/[MEAS]-backed, with the few inferences annotated in place — read each claim's own tag (§1's copyright-filter economics is [FIELD on 4.5] and NOT covered by this safe label). Within §5, the official seven-section skeleton is safe to use; our added sections (DIALOGUE / GUARD LINE / IDENTITY RE-ANCHORS) and §5.1 carry their own tags ([FIELD on 4.5] / [EXT]) and inherit those levels. **Doctrine tiers**: multi-character live-action identity anchoring is the ONLY doctrine with field validation ([FIELD on 4.5 + 4.0 production cycle 2026-12-30 — see §4]; v1.0 acceptance = the production-cycle path, scorecard archive pending — an open human step); every other genre runs the same process skeleton marked **[UNVERIFIED — 流程骨架适用，doctrine 未实测]** (see the §4 genre-adaptation table). The anti-drift staging and copyright sections in §2/§3/§4 are extrapolated from one 4.5 Preview field cycle onto 4.0 — treat as strong hypotheses, re-validate on your own project and on 4.0 before relying on them. **Update 2026-12-29**: the 29s/720p 4.0 demo completed (290 灵感值). Its result is folded back as §2 Rule 0 — the run was submitted through the wrong command (`image_to_video`), so it validates the wiring doctrine, NOT the identity-anchoring pipeline. **Update 2026-12-31**: the doctrine validation is now judged by the **production-cycle acceptance path** (§4) — the 2026-12-30 production run supplied the correctly-wired `omni_ref_video` multi-character evidence (real cast, real duration, continuous observation, natural pressure shots, wiring defect caught and closed in production). What remains for v1.0 is the **archived acceptance scorecard — an open human step**, not a synthetic gate run.

## 0. When to choose Kling 4.0 vs 4.0 Flash vs 4.5 Preview

| Decision factor | kling-video-v4_0 | kling-video-v4_0_flash | kling-video-v4_5_preview |
|---|---|---|---|
| Generation duration | 3–30s [MEAS] | 3–20s [MEAS] | 3–45s [DOC 12-29 endpoint enum, default 30] |
| Resolution | 720p / 1080p / 4K (HDR on 1080p/4K) [DOC][MEAS] | 720p only [MEAS] | 480p **and 1080p direct** [DOC 12-29]; plus draft→upscale pipeline (draft_id, 独立两步计费, 转正片不可改时长/画幅) [DOC] |
| Reference images (identity) | **image_1..image_10, referenced as 图片1..10 in prompt** [MEAS] | same [MEAS] | **refer_image 多图参考 supported** [DOC 12-29] — but mutually exclusive with first/tail-frame scene (参考图与首尾帧不可同时传入), no Element reuse, no voice; anchoring strength vs 4.0 untested [UNVERIFIED]. CLI surface exposes none of this [MEAS] |
| Reusable subject (Element) | ≤7 via `elements` param + `<<<id>>>` in prompt [MEAS] | same [MEAS] | ❌ |
| Voice reference (fixed voice_id) | ✅ 音频X / voice input [MEAS]; voice creation needs Open-Platform API key [DOC] | ❌ | ❌ (voice via prompt description only) [FIELD] |
| Explicit aspect_ratio param | ✅ auto/21:9/16:9/9:16/1:1 [MEAS] | ✅ [MEAS] | ✅ explicit 7-option param [DOC 12-29] — **ignored in first/tail-frame scene** (画幅跟随首帧) [DOC]; multi-image-reference scene honors it [DOC] |
| Native dialogue + lip-sync | ✅ enable_audio default true [MEAS] | ✅ [MEAS] | ✅ [FIELD] |
| Multi-shot smart splitting | ✅ prefer_multi_shots default true [MEAS] | ✅ [MEAS] | yes [FIELD] |
| Keyframes (middle frames) | ✅ up to 10 via dedicated keyframe entry [DOC] | ❌ [DOC] | ❌ |
| Video editing (base_video + replace subject) | ✅ — **can repair drifted characters post-hoc** [DOC; UNVERIFIED — 接口支持≠效果实测] | ✅ (3–20s) [DOC] | ❌ |
| Draft→upscale cost pipeline | ❌ (no draft mode; pick resolution at generation) | ❌ | ✅ 480p→1080p |

**Choose 4.0 when**: 2+ recurring characters (identity anchoring is architecturally supported [DOC] and field-proven by the 2026-12-30 production cycle — see the §4 production-cycle acceptance path (scorecard archive pending — open human step)), you need explicit aspect-ratio control (按交付规格传画幅), you want 720p+ in one pass, or you may need post-hoc character repair.

**Aspect-ratio note [DOC vs MEAS]**: the official API accepts 21:9/16:9/9:16/1:1/**4:3/3:4/adaptive** (default adaptive, kling-4-0-manual L67); the CLI surface measured above exposes a subset. On the API side prefer explicit values over adaptive — adaptive inherits aspect from base_video → keyframe image → feature video in that order [DOC on 4.0, manual L67; the chain does NOT include per-character reference images], which is how a 1:1 first-frame board silently produced 640×640 output [FIELD on 4.5; 640×640 ≈ 480p-area output].
**Choose 4.5 Preview when**: single character with complex long-take choreography (45s single take), or you want the cheap 480p draft→upscale pipeline. **本仓简化路径定义（写死，按单镜头长度而非成片总长）**：**单镜 ≤30s** 且无需连续运镜路线 → 本仓简化路径（多段硬切拼接支持任意总长）；单镜 >30s 或需连续运镜路线 → kling45-workflow — unified wording with the README routing tables.

> **2026-12-29 supersession notice**: the official 4.5 Preview endpoint docs (fetched today, `docs/official-snapshots/kling-4-5-preview-*.md`) correct three cells that were previously CLI-measured: 4.5 Preview **does** accept `refer_image` (multi-image reference), **does** have an explicit `aspect_ratio` param (7 options; ignored in the first/tail-frame scene), and **can** output 1080p directly. Where DOC and MEAS disagree, DOC wins and the MEAS claim is annotated as a CLI-surface limitation — **kling45-workflow's SKILL.md carried the old "no reference images" doctrine — corrected and released in kling45-workflow v1.2.0 (2026-12-29)**. What remains exclusive to the 4.0 family (vs 4.5 Preview): Elements (主体复用), voice surface, keyframe entry, mixing references with first/tail frames (**4.0 only — not Flash; mixing semantics [UNVERIFIED]**), and 4K/HDR.
**Choose 4.0 Flash when**: same needs as 4.0 but shorter (≤20s), 720p-only, and cheaper; good for probing/filter-bisecting before committing 4.0 budget.

**Needs → tier decision table** [DOC kling-4-0-manual §5.1 + API surface /video/4-0-flash/]:

| 需求 | 落哪档 | 官方依据 |
|---|---|---|
| 时长 >20s（单条或拼装段） | **4.0** | Flash duration 3–20（endpoint doc）；4.0 3–30 |
| 输出 1080p / 4K / HDR（大屏/终版） | **4.0** | Flash settings.resolution 仅 720p |
| 固定音色（含单人配音/音色克隆）/ 主体绑定音色 | **4.0** | manual §5.1：Flash 无音色管理——音色克隆、主体绑定音色均不支持，Flash API 无音色管理端点组、omni contents 无 voice 类型；**单人配音要固定音色同样落 4.0**（v0.11.0 路由收口） |
| 首尾帧锚定 / 中间关键帧（≤10 张） | **4.0** | manual §5.1：Flash 首尾帧、多关键帧不支持 |
| 漂移片段 >20s 的事后视频编辑修复 | **4.0** | Flash 编辑仅 3–20s |
| ≤20s 探针 / 版权过滤二分 / 低成本试错 | **Flash**（省钱档） | API 价 ¥0.6/s vs ¥1.0/s [DOC] |
| 单人/双人短剧情、文生或图生直出 | Flash 可承载 [UNVERIFIED — 接口支持≠效果实测] | omni 端点同构，element 锚定完整 [UNVERIFIED — 接口支持≠效果实测] |

一句话路由：**凡是「正式片三要素」——超 20 秒、超 720p、固定音色（含单人配音）——中占任何一条，落 4.0；全不占，Flash 省钱。** 身份锚定（refer_image + element）两档都完整 [UNVERIFIED — 接口支持≠效果实测]，不构成选档理由。

## 1. Billing (official price list [DOC] 2026-12-28/29 + CLI credit measurement [MEAS])

Two separate billing systems — never mix them up:

1. **Open-Platform API** (KLING_API_KEY, api-beijing.klingai.com): billed in 积分 (¥1 = 1 积分), per official price list. Requires purchasing a flagship resource pack or positive cash balance [DOC].
2. **CLI + membership** (kling CLI, klingai.com account): billed in membership 灵感值 from the same pool as 4.5 Preview. [MEAS]

Official per-second prices (API 积分):

| Model | No input video | Input video ≤ output | Input video > output |
|---|---|---|---|
| Kling 4.0 | 720p ¥1.0/s · 1080p ¥1.5/s · 4K ¥3.5/s | 720p ¥0.6/s · 1080p ¥0.9/s · 4K ¥2.1/s (× output×2) | 720p ¥0.6/s · 1080p ¥0.9/s · 4K ¥2.1/s (× input+output) |
| Kling 4.0 Flash | 720p ¥0.6/s | 720p ¥0.4/s (×2) | 720p ¥0.4/s |
| HDR (4.0) | 1080p +¥0.3/s · 4K +¥0.5/s | | |

Key facts: **reference images do NOT double billing — only input VIDEOS do** [DOC, pricing page L43/L59-61: 参考类视频(特征参考视频、待编辑视频)和视频角色主体都计入输入视频时长]. HDR is per-second extra [DOC]. Element/voice creation is billed separately per task [DOC].

**Editing/repair billing — two documented paths [DOC pricing-video + multi-elements API, fetched 2026-12-29]**: (a) a *generation* task that carries a 待编辑视频 (base_video) bills under the input-video formula ×2 — 4.0 720p ¥0.6/s × output×2 → a 5s edit = 6 积分, i.e. **20% MORE than regenerating the same 5s clip fresh (5 积分)**; (b) the dedicated *multimodal video editing* pipeline (`/v1/videos/multi-elements`) bills per 5s of output: **3积分/5s@720p, 5积分/5s@1080p** — 40% cheaper than fresh 720p, but constrained (5s/10s output only; input video 2–5s or 7–10s; image_list 增加元素 1–2 张 / 编辑元素仅 1 张 [DOC multi-elements 快照 image_list 限制段]; prompt ≤2500 chars). CLI 灵感值 cost for either path [UNVERIFIED].

**CLI-measured credit costs** [MEAS 2026-12-28]: 4.5 Preview 480p = 4 灵感值/s; **4.0 720p = 10 灵感值/s** (3s probe with 2 reference images = 30 灵感值). Plan budgets with these, then re-probe: credit prices drift with membership tier.

**Iron rule — price probe before every campaign**: shortest task (3s) on the exact model/resolution/ref-count you plan, read `creditsConsumed`, then compute the full budget. A top-up or a completed run is not authorization for the next one.

**Copyright filter economics [FIELD on 4.5; NOT covered by §1's safe-to-use billing label; principles only — probe/loss details in private notes]**: the output-stage copyright scan is probabilistic — failed *submissions* are uncharged; *completed-but-flagged* generations are charged in full. Assume the same lottery exists on 4.0 [UNVERIFIED on 4.0] and budget accordingly: each attempt risks full cost. File a `kling feedback` (category CONTENT_POLICY_AMBIGUITY) on every lost run — it is free and creates an audit trail.

## 2. Identity doctrine — why characters drift, and the 4.0 fix

Mechanism [HYPOTHESIS — community-consistent reconstruction, not officially documented]: Kling jointly generates the whole clip; the first frame (4.5) or reference images (4.0) are the only pixel evidence of identity. **Any entity that leaves frame, is occluded, or is far from camera loses its pixel evidence — its reappearance is a fresh generation from prompt semantics alone** (faces get re-invented). Within one clip, identity is enforced by spatio-temporal attention to the conditioning frames; attention dilutes with clip length, motion complexity, and small face area.

**Field symptom [FIELD, 4.5]**: multi-character, one full-length single take, faces drifted far from定妆 references by the end; sampled-frame QC (1fps grid) missed the in-motion drift — the human full-watch caught it.

**Rule 0 — command wiring [FIELD 2026-12-29 + DOC kling-4-0-manual L116/L47/§6.9, hard rule, zero-cost check]**: multi-character identity anchoring exists ONLY in `omni_ref_video` (全能参考; image_1..N bound as 图片1..N in the prompt) and Elements. `image_to_video` is a **single-subject first-frame animation** command: `first_image` becomes the literal pixel-exact frame 0 of the video (a character portrait passed there = a frozen portrait as your opening shot), and `keyframe_1..10` are **temporal** frames the video passes through (manual §6.9: 「关键帧用于定义时间线上的画面节点」; L47: 「关键帧独立入口不支持另传参考素材」) — they are NOT identity references and anchor nothing. This is not just our field finding — the manual states it outright (L116): 「如果除了关键帧，还需要输入动作参考视频、主体或音色，应使用 /omni-video/kling-4.0 接口……**不能向专用图生接口直接添加这些参考类型**」.
Field hit: the 29s/720p demo (290 灵感值) wired one character's portrait into `first_image` + the remaining portraits into `keyframe_1..4` → portrait-frozen opening + multiple unanchored faces drifting. Pre-submission check: read the CLI log's `提交 inputs` line — a multi-character run must list the portraits under a reference-images argument (omni_ref_video), never under `first_image`/`keyframe_*`.

**The 4.0 fix — three identity layers, enabled by availability（三层按可用性启用：CLI-only 项目第 3 层不可用——Elements 需 Open-Platform API key；有 key 的项目三层全开）**:
1. **Reference images** (image_1..image_5 = one frontal定妆照 per character), bound in prompt per person: `图片1=角色A：深蓝工装、红色安全帽。保持图片1相同的面容、发型与服装。`（外貌文案要么不写，写了就必须和定妆照逐项一致 [FIELD 12-30 — 项目剧本实测（剧本 :109）：实测证明的是「文案与定妆照不一致时带偏参考图锚定」，未证明「写了外貌文案就一定有害」；与 §5.1 rule 2「文字管颜色动作」按此口径调和]；prompt 文案不写可识别真实人物或项目的细节） — one binding sentence per character, repeated per act.
2. **Per-beat identity anchors**: at every timestamped beat, name the speaker + re-anchor: `17–24秒：图片4（角色B，保持相同面容发型服装）起立汇报…`
3. **(Optional, strongest [UNVERIFIED — 层级排序未实测]) Elements**: register each character once via the Open-Platform API (`/v1/general/advanced-custom-elements`, image_refer: frontal + 1–3 different-angle refs), then bind `<<<id>>>` + `elements` param. Requires an API key [DOC — 已按人工整理版核对，原始抓取件待复核]. Skip for CLI-only projects; reference images already carry most of the benefit [UNVERIFIED — comparative anchoring strength never measured].

**Camera doctrine [FIELD on 4.5]**: keep ALL characters continuously in frame (pixel evidence stays alive); side-of-table 90° base camera; nobody turns their back to camera, exits frame, or is occluded >1s; keep head turns <45°; stagger simultaneous actions (identical simultaneous actions spawn duplicate people [DOC case + FIELD]). Speaker shots = medium, not extreme close-up (480p/720p small faces turn waxy) [EXT — third-party community write-up (dev.to), not official]. Wide shots are allowed — drift visibility in wide shots is low [FIELD on 4.5; UNVERIFIED on 4.0 — 宽景漂移不明显系 4.5 实测体感，4.0 上未验证]; do not sacrifice camera language to hide faces (that was a rejected blunt-instrument idea).

## 3. Output copyright filter doctrine (platform-neutral principles)

> Empirical trigger-word details and loss records for this doctrine are kept OUT of the public repo since v0.9.1 (2026-12-29 拍板) — see `docs/private-notes-ip-probes.md` (untracked). Empirical basis: one 4.5 Preview field cycle; behavior on 4.0 [UNVERIFIED on 4.0].

- The scan runs on the **finished output**, after generation completes — a flagged run is still charged in full [FIELD on 4.5].
- It is **probabilistic per output**: near-identical content passed once and failed once within the same cycle [FIELD on 4.5].
- **Doctrine (platform-neutral)**: (a) never put the most famous trademarked declaration lines — especially Latin-script originals — into the prompt; prefer original characters and localized-language (Chinese) phrasing; (b) probe every new high-risk line with the shortest cheap task before any long generation (§1 iron rule; a 3s probe ≈ 30 灵感值 on 4.0 720p, 12 灵感值 on 4.5 480p); (c) budget for the lottery: a failed output costs full credits; (d) always file `kling feedback` (category CONTENT_POLICY_AMBIGUITY) on lost runs — free, creates an audit trail, may trigger refunds (blocked-at-submission tasks are uncharged and possibly refundable per platform behavior [FIELD anecdote, pending confirmation]).

## 4. The pipeline (12 stages + Step 6b, 4 gates — adapted from kling45-workflow)

Gates: **A** script review (Step 2) → **B** reference/first-frame review (Step 5) → **D** film QC (Step 7 — the QC step IS Gate D; repaired segments re-pass it) → **C** final review (Step 12). Gate D `--human-approved` semantics: only the user, after watching the actual deliverable, may approve; the agent never self-grants.

**Flash branches — where the 12 steps diverge on kling-video-v4_0_flash** [DOC manual §5.1 + endpoint doc /omni-video/kling-4.0-flash]: the skeleton (identity anchoring via refer_image 图片N/@id + Elements — Flash has its own full 主体管理 endpoint group, omni contents types identical to 4.0) is the same; the deltas are:
**F1 (Step 5)**: tail frame and middle keyframes unsupported [DOC manual §5.1]; `first_frame` IS a valid contents type on the Flash omni endpoint [DOC] — treat first-frame-only anchoring on Flash as [UNVERIFIED] until probed; until then open via prompt section 4.
**F2 (Steps 6/12)**: duration cap 20s for generation and segment chaining [DOC endpoint duration 3–20]; resolution locked 720p, no HDR/4K [DOC]; prompt caps: ≤11,000 non-EN chars / 26,000 EN chars [DOC] — same caliber as 4.0 omni (§5).
**F3 (Step 10)**: no voice surface at all — no voice management endpoint group, no voice contents type, 音色克隆 and 主体绑定音色 both unsupported [DOC manual §5.1]; multi-character dialogue falls back to prompt voice description only. **This is the weakest link for dialogue films on Flash** — a primary routing criterion, see §0 table.
**F4 (Step 8)**: video-edit drift repair only 3–20s clips — a >20s drifted segment is unrepairable on Flash.
**F5 (unverified on Flash)**: output copyright lottery rate, membership credit rate (API ¥0.6/s is [DOC]; 灵感值 exchange not yet probed), first-frame-only anchoring (see 1).

### Genre adaptation (类型适配表) — one pipeline skeleton, doctrine tiers differ

> **学说分级**：多人真人身份锚定是**唯一经过（待）实测的学说**（[FIELD on 4.5 + 4.0 生产周期 2026-12-30]；4.0 验收走生产周期路径——打分表归档待完成，见 §4）；**其余类型整行标 [UNVERIFIED — 流程骨架适用，doctrine 未实测]**——§4 流程骨架（12+6b 步 / 4 门）与 §0 选档、§1 计费全类型通用，类型专属规则按下表三层开关。
> **「关闭哪些规则」三层口径（维护者确认）**：① **保留且有用**——该类型下照样生效、关了会引入真实缺陷的规则；② **空转可留**——无作用对象、留着只是 token 开销、不构成伤害的规则；**默认做法写死：默认删除，提示词长度宽裕时可保留**；③ **必须关**——与类型正面冲突的规则。
> **保留项标注纪律**：表中「保留且有用」的通用性论断（主体锁/逐镜重锚跨类型通用）属 **[EXT] 社区共识 + 本仓多人实测的外推**——单人/其他类型场景本身未单独实测，照实标注，不冒充 [FIELD]。

| 类型 | 跳过哪些步 | 关闭哪些规则（①保留且有用 ②空转可留 ③必须关） | 补什么 |
|---|---|---|---|
| 多人真人剧情（旗舰样板） | 无（全流程） | ① 全部保留；② —；③ — | 每人正面定妆照（可选侧面升级至 2 张/人）；座次图；身份绑定块；逐拍重锚 [FIELD on 4.5 + 4.0 生产周期 2026-12-30（§4）] |
| 单人真人（vlog/口播/单人剧情）[UNVERIFIED] | Step 2 多人对位表简化为自我动作节拍；Step 3 座次图免、多人定妆照清单免（单人仍需 1 张正面定妆照——见「补什么」） | ① **保留**：主体锁（单人= EXACTLY 1 SUBJECT——单人生成同样会复制出第二个自己，「Never two X」跨模型通用 [EXT+多人实测外推，单人场景未单独实测]）、逐镜身份重锚句（单人照样对抗漂移，同上标注）；② 座次图/锁左右位、禁混脸禁互换句**整组不适用**（同类锚定素材 <2，按下方触发规则——单人无第二个可混对象）；③ **必须关**：无 | 1 张正面定妆照（单人仍需必配——锚定对象只有自己，漂移照样发生；侧面可选升级同 §5.1 rule 1） |
| 产品/广告 [UNVERIFIED] | 身份层第 3 层（Elements）按可用性跳；**身份层 1–2 层保留并锚定产品**（logo 变形/包装走样/瓶身比例失真 = 与人脸漂移同机制），每拍重锚对象换成产品；Step 3 定妆照→产品多角度参考照 | ① **保留**：主体锁（出现模特/手部等时照用；手/局部**仅在作为独立锚定素材位（独立参考图）出现时才计主体**，依附于已锚定主体的手/局部不计）、写实锁（产品实拍感通常保留）、逐拍产品重锚（同上）；② 座次图/锁左右位、禁混脸句**仅同类锚定素材 ≥2 启用**（模特+手=两个素材位时启用；纯产品单素材不适用——见下方触发规则）；③ **必须关**：GUARD no-text（产品/广告需要品牌/包装文字——按 §5 优先级规则改为场景内声明式放开）；§3 第三方 IP 禁令对**自有商标**不适用（广告展示自有商标合法且必要）——但平台自动扫描不知商标归属，**可能误拦 [UNVERIFIED] → 先 3s 探针**；生成品牌字/logo 易变形 → 优先后期叠加 | 品牌素材使用权确认；**产品锚定**参考照（多角度，替代定妆照）；**代言人叠加**——广告有固定出镜者 → 叠加单人行/多人行身份层；包装文字规范（字体/内容/构图声明进 LOCATION MAP）；背景音乐一律后期 |
| 空镜/场景 [UNVERIFIED] | Step 2/3 角色相关全免；身份层第 1–2 层保留用于**场景锚定**（环境参考图绑定；跨段场景连续性同依赖参考图锚定，与产品行同理）；第 3 层按可用性 | ① **保留**：主体锁（无人场景显式声明 NO SUBJECTS，防「冒出路人/未声明主体」）；写实锁按美学声明；② 座次图/禁混脸句**不适用**（无人场景同类锚定素材 <2——见下方触发规则）；③ **必须关**：无 | 环境细节参考图；背景音乐一律后期 |
| 风格化动画 [UNVERIFIED] | —（全流程保留） | ① **保留**：主体锁、逐镜重锚（参考图锁特征的机制不限于写实 [EXT+多人实测外推]）；② 座次图/禁混脸句**仅同类锚定素材 ≥2 启用**（见下方触发规则）；③ **必须关**：**写实锁**（photoreal; no cartoon/CG 反转为按类型声明——动画/风格化类型显式声明目标风格）；GUARD no-text 照 §5 默认（字幕/标题仍后期） | 风格锚定参考图（复用参考图锚定机制 [UNVERIFIED]）；背景音乐一律后期 |
| 非人角色（宠物/吉祥物/机器人）[UNVERIFIED] | 同单人/多人逻辑——定妆照→主体多角度参考照；Step 2 对位表按主体节拍 | ① **保留**：主体锁（按**主体计数**——EXACTLY <N> SUBJECTS，N 含非人主体）、逐镜重锚（身份层沿用，参考图锁特征的机制同上 [EXT+多人实测外推]）；② 座次图/禁混脸句**仅同类锚定素材 ≥2 启用**（主体计数含非人主体——见下方触发规则）；③ **必须关**：无（写实锁按美学声明） | 主体多角度参考照；背景音乐一律后期 |

> **座次图/防特征混合触发规则（写死，v0.11.0 建；v0.13.0 触发口径改写）**：座次图/锁左右位与禁混脸禁互换句按**同类锚定素材数量**触发——**同类锚定素材 ≥2 启用**（两张人脸 / 两款产品 / 两个非人主体；同类 = 锚定对象同属一类——人脸对人脸、产品对产品），单素材场景（单人 / 单款产品 / 空镜）不适用；不按类型一刀切。各行的「仅同类锚定素材 ≥2 启用/不适用」标注均按此口径读。
> **空镜 NO SUBJECTS 消解（写死，v0.11.0）**：NO SUBJECTS 只声明「无任何人物/动物主体」，**不等于「无锚定」**——空镜的锚定对象 = 场景参考图（属身份层第 1–2 层，见空镜行），逐拍锚定句套 §5 场景型模板。

> **背景音乐一律后期**：本管线不做音乐生成。**歌舞剧边界（写死）**：凡需**生成音乐**、或需**唱歌对口型**的内容不在范围内——无舞蹈的 MV、对口型唱歌均含在内（排除）；舞蹈编排本身若无音乐生成/对口型需求，不构成排除理由（配乐一律后期）。**§3 版权学说只约束第三方 IP**——自有商标展示合法且必要。

1. **Project setup**: region check (`kling who_am_i` — klingai.com vs kling.ai never mix); budget cap; user approval. The **price probe does NOT run here** — it executes at Step 6 entry, after Gate B, once refs and the shot plan are final (§1 iron rule).
2. **Script**: co-developed with user; compile literary script + prop/costume timeline + dialogue-action order table (templates vendored in-repo, §6). Speech budget: native dialogue ≈4.4 chars/s Chinese [FIELD on 4.5]; 4.0 语速未实测，生产周期路径下由下一次生产顺带测量原生对白的实际时长并回填。If it doesn't fit, shorten the line. **Gate A: user reviews line by line.**
3. **Art bible & references**: one frontal定妆照 per character — **正面必配，侧面可选升级（2 张/人；5 人即满 10 张参考图上限）**（frontal-only carried identity fine [FIELD on 4.5; UNVERIFIED on 4.0]; the side-view upgrade is [EXT] community practice, §5.1 rule 1）；**道具持法条款 [FIELD 项目剧本实测 v7.9/v7.9.5]**：盾类道具不写持法必然拿反、锤类不写哪只手拿必然消失——道具持法/左右手逐项写进 prompt（详见 §5.1 持法条款）；
   - **参考图规格（Reference image spec）[EXT 社区实践 + 推断；4.0 未实测——生产周期后按实测回填]**：每张参考图在 Gate B 前逐项自检，不合格的重新拍摄或重新生成，不要带病上传：
     1. **一图一主体**：画面里只有这一个锚定对象，背景中不能有其他人脸或其他产品（与 §5.1 rule 1「禁用合影」同源）。**明确例外：分段续接尾帧参考图可含多人与场景**——它只锚场景/座次/光线/人物位置、不作为身份依据（身份仍由各人定妆照锚定，绑定句须写身份锚），见 Step 12 尾帧参考图锚法；
     2. **背景**：纯色或简洁的中性背景，不要有和成片场景冲突的环境元素（场景型锚定素材除外）；
     3. **布光**：均匀柔光，面部或主体没有强阴影、强逆光或色光污染；
     4. **无遮挡**：人脸不戴墨镜、口罩，头发不遮眼，没有手部遮挡（角色正典明确要求的配饰除外）；产品要把 logo 或标识面朝向镜头；
     5. **主体占比**：人脸（或产品主体）占画面高度 ≥1/3（暂定值）；
     6. **清晰度**：对焦清晰，没有运动模糊和压缩块；图片尺寸和格式按 CLI/API 的官方限制执行，**以官方快照为准，不在本条另写数字**；
     7. **服装和状态与成片一致**：参考图里的服装、发型、妆容、产品包装状态，必须和成片开场状态一致；成片中途发生变化的，按 prop-timeline 状态变体处理，**不靠参考图兜底**；
     8. **同片风格一致**：同一部片的全部参考图，色温、光质和画风（写实/风格化）保持一致，不要写实照和插画混用（推断：风格不统一容易导致角色之间画风不一致）；
     9. **预裁比例**：参考图预先裁成与成片相同的画幅比例（本项目实测 16:9 参考图 [FIELD v7.9.5]）。

     Gate B 审参考图时，按上面 9 项逐条打勾，结果写进 Gate B 记录。**本规格只作为准备素材时的检查清单，不改变验收评分标准**（现行验收口径见 §4「生产周期验收路径」）。

     write the per-character identity binding block; seating/spatial map (who faces whom across the table — enables side-profile two-shots; 按 §4 类型适配表——单人/空镜/产品等类型免或改产品位图); world-constant block (room, lighting, palette).
4. **Storyboard**: timestamped beats in the official seven-section format (see §5); each beat = one primary action + one identity anchor + camera start/settle.
   - **节拍密度（Beat density）[EXT pika.art 等社区实践 + 推断；4.0 暂定值，生产周期后回填]**：
     - 每拍最短 **3s**（暂定值）。两个关键动作之间留 **1–2s 余量**（社区普遍观察：模型容易让关键事件提前约 1s 发生，同时拉长准备动作）；
     - 每 10s 最多 **3 拍**（暂定值）；30s 单镜最多 **8 拍**（暂定值）；
     - 同一拍内不能叠加「主要动作 + 运镜变化 + 台词」三者；有台词的拍，动作和运镜从简；
     - 超出密度上限时，**删节拍或拆分镜头**，不要靠压缩每拍时长去塞。
   - **分段交接表（Segment handoff table）——CLI 路径硬切边界的必填项**：每个分段边界（硬切点）在分镜阶段填写一行，Gate A 和分镜审核时逐行核对；下一段 prompt 中的对应描述**逐字照抄**表内文字：

     | 边界 | 光线方向/色温 | 各主体服装与状态 | 道具位置与持有人 | 站位/座次 | 时间与天气 | 景别衔接 |
     |---|---|---|---|---|---|---|
     | S1→S2 | | | | | | |

     规则：状态变化（湿了、破损、换装、受伤）永不重置，与 prop-timeline 状态变体表保持同一口径；景别衔接避免同景别、同角度的硬切（容易出现跳切感）[EXT 剪辑通识]。模板见 §6 `templates/segment-handoff-template.md`（EN + zh）。

   **CLI 路径的分段边界 = 硬切**：分镜阶段就把每个切点定在分段边界上（CLI omni_ref_video 无专用首/尾帧槽位——CLI 参数面没有 first_frame / tail-frame 槽位，见 Step 12；v0.15.0 起另有可选「尾帧参考图锚法」：上一镜末帧走参考图槽作附加参考图传入，与硬切基线并存；v0.18.0 起按 Step 12 接力接法选择表按镜头内容分流（无角色过渡走 first_image 分支），[UNVERIFIED on 4.0 — 待 3s 探针回填]；专用首/尾帧槽位的抽帧接力仅适用 API 路径（同表））。Tools: 本仓 `tools/storyboard_svg.py`（vendored from kling45-workflow @ 25e3086）。
5. **Inputs & frames**: reference images uploaded via CLI auto-upload; first frame optional (omit it in Omni-Ref mode unless you need a pinned opening composition — omitting avoids aspect-ratio inheritance accidents [FIELD on 4.5: a 1:1 first-frame board silently forced 640×640 output; the source is the first frame, not the per-character reference images]); tail frame: recommend pinning an end-state anchor for the 30s single-take case (drift-reduction benefit [UNVERIFIED]). **Tail-frame wiring [MEAS 12-29 + DOC omni-api]**: CLI omni_ref_video exposes no dedicated first/tail-frame **parameters** — CLI-side chaining works via the Step 12 selection table (v0.18.0): anchored-character shots pass the tail frame as an extra reference image (v0.15.0 尾帧参考图锚法 [UNVERIFIED on 4.0]); no-character / empty-scene transitions pass it as `first_image` of the next `image_to_video` shot ([FIELD 12-30 — method-use record; seam identity [UNVERIFIED]]); dedicated first/last_frame slots co-passed with refer_image exist only on the API omni endpoint (contents: last_frame + all refer_image; image-type ordering first_frame first / last_frame last [DOC omni-api L136]); mixing semantics [UNVERIFIED — probe before relying]. **Gate B: user reviews refs/frames.**
6. **Generation** — **price probe first** (this is where §1's iron rule executes): shortest task (3s) on the exact model/resolution/ref-count, read `creditsConsumed`, compute the full budget, then submit. Explicit `--resolution 720p --duration N --aspect_ratio <按交付规格>`——按交付规格显式传画幅（竖屏 9:16/信息流均合法，never rely on defaults);
   - **分辨率决策（Resolution rule）[推断 + EXT dev.to 社区观察「720p 小脸易蜡化」；4.0 未实测]**：默认 720p（预算口径）。满足以下任一条件时，**向用户报价并建议改用 1080p**（4.0 的 1080p 单价是 720p 的 1.5 倍，见 §1），由用户决定：
     1. 有对白的人物镜头，人脸高度 < 画面高度 1/6（暂定值）；
     2. 群像镜头（同框锚定人物 ≥3），并且身份可辨识度是交付要求；
     3. 交付规格要求 1080p 及以上（比赛、大屏）。

     Flash 只能输出 720p（F2）：命中上面任一条件时，按 §0 路由改用 4.0。
     **验收判定不受本条影响**：交付默认 720p 不变；现行验收口径见 §4「生产周期验收路径」。

   prompt = official seven-section format + per-character identity locks + per-beat anchors + voice table（按 §4 类型适配表——Flash 无 voice 面，整段降级为提示词音色描述，见 F3）+ guard line; declare shot structure honestly (multi-shot with hard cuts: the `prefer_multi_shots` parameter exists and defaults to true [MEAS — 仅参数存在与默认值]; that hard cuts come out fine in practice is [UNVERIFIED — 12-30 生产周期未将其列为判定项] until a production run confirms it).
6b. **Copyright settlement — 紧跟每次生成**: 每条成片落地即跑输出端版权检查（§3）——PASS → 进 QC；SENSITIVE 拒 → file feedback、记录损失，并在**重跑原样（全额计费）/ 按 §3 改写 / 弱化 IP 标记**三者中**与用户**共同决策，绝不单独拍板。**Path A / Path B 修复任务同样过输出扫描**——修复片是新输出，会重新触发抽签。
7. **QC — this step IS Gate D**: three layers — deterministic (duration/resolution via ffprobe), AI-vision sampled frames (1fps grid), **and a mandatory human full-watch** (sampled grids missed in-motion drift [FIELD on 4.5]). Aspect check is part of deterministic QC [FIELD: square-output accident]. Tool: 本仓 `tools/video_qc.py`（vendored from kling45-workflow @ 25e3086；确定性项自动判 + 视觉抽帧 AI 判读或人工 + 人工全片观看不可省）。**语义说明（v0.13.0 写死）**：kling40 内 video_qc 判定字段 `upscale_allowed` = 「QC 通过、可进入 Step 8/12 推进管线」，**与 4.5 Preview 的 draft→upscale 升档毫无关系**（4.0 无草稿→升档管线，见 §0）；语义中立别名 `proceed_allowed`（同值）已并入 qc-verdict 输出，两者任读皆可。**风格化/特效类项目（v0.14.0）**：在 QC 配置中声明 `intended_effects`（设计内特效的中文描述列表，如「打斗带重影」「云层撕裂」）；**配置文本必须字面写出可豁免词（撕裂/重影/鬼影）才生效——豁免按连续子串字面包含判定，同义改写（如「多重残影」，不含连续子串「重影」）不触发豁免**；豁免只把命中项降级为待复核（review），**不等于放行**，人工全片观看仍不可省。
8. **Drift repair via video editing** (Path A duration: the omni edit docs state **no explicit length cap** — "4.0 全时长可修" is **[UNVERIFIED]**, probe before relying; Flash only 3–20s [DOC manual §5.1] — see F4): for a delivered-but-drifted clip, two documented paths:
   - **Path A — omni edit pass** [DOC manual L582 多角色替换示例 + L116 omni 接口明令]: prompt `编辑 @视频1，将视频中的人物分别替换为 @图片1/@图片2/…，保持原视频的动作、构图和镜头运动，其余保持不变` (base_video = the drifted clip + refer_image = 定妆照, via the omni endpoint — Rule 0 wiring applies here too). **Cost reality [DOC pricing-video L59-60]: a generation task carrying a 待编辑视频 bills at the input-video formula ×2 — 4.0 720p ¥0.6/s × output×2 = 6 积分/5s, i.e. 20% MORE than regenerating the same 5s clip fresh (5 积分). Editing is NOT automatically cheaper.** CLI 灵感值 cost [UNVERIFIED]. CLI 槽位：`--video=video_1..5`（按 CLI 实时声明 2026-12-29 `--help`）；CLI 侧 `video_1..5` 与 API 语义 base_video（待编辑视频）/ feature_video（特征参考视频）的对应关系 [UNVERIFIED]。修复任务同样过输出版权扫描（Step 6b）。
   - **Path B — dedicated multimodal editing endpoint** `POST /v1/videos/multi-elements` [DOC multi-elements API, fetched 2026-12-29; pricing row 多模态视频编辑 = 3积分/5s@720p · 5积分/5s@1080p, billed per 5s of output]: genuinely cheaper than fresh 720p (−40%), but constrained — 5s/10s output only (input video must be 2–5s or 7–10s), `edit_mode` addition/swap/removal with **image_list caps split by operation [DOC multi-elements 快照 image_list 限制段原文——锚点短句「增加视频元素时 1–2 张；编辑视频元素时仅 1 张」，不依赖行号]：增加视频元素时 1–2 张；编辑（swap/removal）视频元素时仅 1 张**, prompt ≤2500 chars in `<<<video_1>>>`/`<<<image_1>>>` syntax, requires init-selection + selection-marking round-trips. Viability for a 5-character identity repair [UNVERIFIED — the edit-mode 1-image cap means a full multi-character repair needs multiple sequential tasks; probe before relying].
   **失败分诊表（Failure triage）**：Gate D 不通过时，先按下表分诊，再决定花钱的方式。每类最多重试 1 次，**连续两次失败就停**，交给用户决定（沿用 kling45 的「两次失败即停」规则）：

   | 缺陷类型 | 首选处理 | 备选 | 不要做 |
   |---|---|---|---|
   | 身份漂移，动作和站位正常 | Step 8 Path A/B 编辑修复 | 重新生成该段 | 整片重跑 |
   | 多出人或主体缺失 | 强化主体锁和逐拍锚定后重新生成 | 检查 Rule 0 接线 | 只靠编辑修复 |
   | 肢体或解剖崩坏 | 重新生成（这一拍动作改简单） | 后期裁切或用特写遮挡 | 走编辑修复 |
   | 切点位置不对或出现多余硬切 | 核对分镜声明和 `prefer_multi_shots` 后重新生成 | 后期在切点处剪辑 | — |
   | 口型错位 > 1.2s | 回分镜缩短台词（Step 10 第三档） | — | 只做变速 |
   | 口型错位 0.5–1.2s | Step 10 软修 | 截尾冻结 | — |
   | 画面出现乱码字 | 后期遮盖或裁切 | 补写 GUARD 禁文字后重新生成 | — |
   | 风格或色调漂移 | 强化世界常量块后重新生成 | 后期调色统一 | — |
   | 版权扫描拒绝 | 走 Step 6b 三选一，与用户共同决策 | — | 擅自改写 |

   分诊结论和每笔花费写进 QC 记录；修复后的片段必须完整重过 Gate D（与本节原有规则一致）。

   **Designated repair for "identity drifted but motion/blocking is good"** — the exact failure of our first 4.5 demo. **A repaired segment must re-pass Gate D in full (deterministic checks + sampled frames + human full-watch of the repaired clip) before it enters assembly.** [DOC capability; FIELD result pending — validate on first use.]
9. *(槽位保留防重编号——内容已挪 Step 6b，见 `docs/release.md` 版本规则：重编号步骤 → 次版本号 +0.1)* Copyright settlement 现于每次生成后立即执行（Step 6b），Path A/B 修复输出同样覆盖。
10. **Sound**: native dialogue first (lip-sync included); voice_ids via Open-Platform API for fixed per-character voices [DOC] (CLI-only projects: voice description text + accept native rendering; TTS re-record per disliked line via MiniMax as fallback). Audio drift three tiers: ≤0.5s pass / 0.5–1.2s soft-fix (tempo **≤1.15×**, 暂定值 [推断：对白加速超过约 1.15 倍容易被听出；4.5 上曾用过 1.30×，属于能用但已经可闻的上限] → tail freeze → shorten line) / >1.2s back to storyboard. **无对白分支（v0.11.0，按 §4 类型适配表）**：空镜/产品片等无台词内容跳过 voice table（不启用对白/音色面），改在 prompt 内做**环境声声明**（ambient sound：环境底 + 分段音效 + 无音乐声明，参照 §5 官方扩展段 AUDIO）；音画三档仅适用于含对白内容。
11. **Post**: titles/subtitles overlaid in post (本仓 `tools/title_overlay.py`、`tools/assemble_final.py`——vendored from kling45-workflow @ 25e3086); 4.0 can also render proper on-screen text [DOC case 8] — prefer post overlay for control, reserve in-generation text for diegetic signs (see the GUARD LINE "no text" priority note in §5). **配乐与音乐授权确认落本步**——背景音乐一律后期（§4 类型适配表），后期落配乐时同步确认音乐素材授权。
12. **Assembly**: chain segments ≤30s (4.0 limit). **CLI 路径：分段边界 = 硬切**——CLI omni_ref_video 无专用首/尾帧槽位（CLI 参数面没有 first_frame / tail-frame 槽位），段间连续性默认靠分镜设计（Step 4 已把切点定在分段边界）；每段重新绑定 image_1..N。API 侧专用槽位接力（详见下方选择表后注）：first_frame = 上一段末帧 + ALL refer_image 重新附上（identity references never carry over by themselves）。API 路径接力工具：本仓 `tools/segment_chain.py`（vendored from kling45-workflow @ 25e3086，已按本节口径改写而非照抄——CLI 路径不适用，仅 API 接力）。**CLI 尾帧参考图锚法（v0.15.0 新增，可选，与硬切基线并列；默认仍按分镜硬切）**[UNVERIFIED on 4.0 — 待 3s 探针回填]：CLI 无尾帧槽位，但可把上一镜出片末帧截图当作**附加参考图**传入 omni_ref_video——先从末尾 0.5s 抽候选帧挑最清晰一帧（规避运动模糊/眨眼/转身，对齐参考图规格第 6 条清晰度）：`ffmpeg -y -sseof -0.5 -i prev.mp4 -vf fps=10 tail-cand-%02d.png`（末尾 0.5s 约 5 帧 @10fps），逐帧查看后取最清晰一帧命名为 `tail.png`；确认真末帧本身清晰时可跳过候选直接用单帧命令 `ffmpeg -y -sseof -0.05 -i prev.mp4 -frames:v 1 -update 1 tail.png`（`-sseof -0.05` 实测取到真末帧、`-0.1` 停在末帧前 1–2 帧；`-y -update 1` 免覆盖询问与 image2 pattern 告警 [MEAS]）。截好的尾帧必须检查平台角标/水印——带角标/水印的尾帧会把角标当画面素材传下去（kling45 遗留「尾帧带角标」同源问题），换候选帧或裁切处理；分镜阶段就要求需接力的镜头以静止姿态收尾（降低候选帧整体模糊的概率） → 尾帧占 image_N（N=本镜总图数，排最后一枚 `--image`），槽位预算 N 人定妆照 + 场景图 + 1 尾帧 ≤ 10（image_1..image_10 [MEAS]）；槽位不足时先撤侧面图（侧面为可选升级，正面定妆照永不撤）[UNVERIFIED—待探针验证]；提示词绑定句模板：`图片N=上一镜末帧画面：本镜的场景、座次、光线与人物位置从图片N的画面直接开始；人物面容、发型、服装以图片1..k 为准，图片N 只提供场景、座次、光线和位置，不作为身份依据`（对齐 §5.1 rule 5「素材重叠指定哪张说了算」——多人尾帧与参考图规格第 1 条「一图一主体」的冲突由此句豁解，该条已把尾帧锚列为明确例外）。挂载清单与完整模板见 §6 `templates/segment-handoff-template.md`（v0.15.0 扩展段，EN + zh）。边界（Rule 0）：身份素材（定妆照、作身份依据的多人尾帧）走**参考图槽**=合规；把定妆照塞 first_image/keyframe=违规。**无角色场景尾帧走 first_image 不属此列**（见下方接力接法选择表第 1 行合规边界）。锚定强度=参考图级别，弱于 4.5 像素级 first_frame。**先探针后铺量**：两段各 3s 的 A→B 探针（A 生成 → 截尾帧 → B 带尾帧参考图生成，预算两段各 3s ≈ 60 灵感值（2×3s×10 灵感值/s，与 §1 单价对账），以实际 creditsConsumed 为准），核 B 段开场与 A 段末帧的场景/座次/光线/人物位置一致性；**探针必须用正式片的真实人数**（单双人探针测不出多人尾帧的身份混合风险），且 B 段验收除位置核对外**逐人对照定妆照评身份**——人脸混合与身份累积漂移才是锚法主风险；探针不过或项目不采用锚法 → 回退硬切基线（分镜交接表照旧）。Concat 前归一化几何（1px mismatch breaks concat）；Flash chaining [UNVERIFIED]. Walking image_to_video for a continuation drops every identity reference——这正是它只允许用于下方选择表第 1 行（无角色分支）的原因；凡锚定角色出镜的镜头一律走 `omni_ref_video`（Rule 0）。Final QC; **Gate C: final review**.

    **接力接法选择表（v0.18.0，唯一一张表——按下一镜头的内容需求分流，无隐式开关；硬切为默认兜底）**：

    | 下一镜头内容 | 接法 | 接缝性质与身份口径 | 证据 |
    |---|---|---|---|
    | 无角色 / 空镜 / 场景过渡（锚定角色不出镜） | 尾帧截取（截取规程同上方「CLI 尾帧参考图锚法」第 1 步）→ 下一镜走 `image_to_video` 的 `first_image` | 像素精确接缝、无身份需求；合规边界：Rule 0 禁的是把定妆照塞 first_image/keyframe 当身份参考，尾帧场景帧不属此列 | 维护者 2026-12-30 生产采用尾帧截取作下片首帧思路 [FIELD 12-30 — 方案使用记录]；接缝处身份表现未留观察记录 → [UNVERIFIED]，下次生产接力回填 |
    | 锚定角色出镜 | 定妆照 图片1..k + 尾帧 图片N 走 `omni_ref_video` 参考图槽（现行做法，挂载与绑定句规程见上方「CLI 尾帧参考图锚法」） | 接缝为语义近似（绑定句）；身份由定妆照压 | [UNVERIFIED on 4.0 — 待 3s 探针回填] |
    | 关键帧编排 | `keyframe_1..10` 仅限单主体动作编排与时间线节点（manual §6.9/L47/L116：关键帧入口不支持参考素材，与 omni 互斥） | 不承载身份锚、不承载场景接力 | [DOC manual L47/L116/§6.9] |

    分流判据唯一：**下一镜头是否需要锚定角色出镜**。尾帧含人物但下一镜无人出镜 → 第 1 行；尾帧含人物且下一镜角色出镜 → 第 2 行。选择表不适用或项目不采用锚法 → 回退硬切基线（分镜交接表照旧）。API 侧专用槽位接力（omni 端点 first_frame/last_frame 与 refer_image 同传，contents 顺序 first_frame 先 / last_frame 后 [DOC omni-api L136]；mixing semantics [UNVERIFIED — probe before relying]）与本表并行，仅适用 API 路径。

### Canonical commands (omni_ref_video CLI [MEAS 12-29] + API omni contents [DOC omni-api])

**[MEAS-parse only] —— 本节 CLI 模板仅验证「参数可解析」**（发布包 `parseFlags` 源码复跑 / 假 `kling` argv 分词 / 虚模型名活体探针，2026-12-29 三件套）；服务端是否接受 `--hdr none` / `--imageCount` / `--keepOriginalSound` / elements JSON **未实提交验证**——服务端接受度列入生产核验项（见下「生产周期验收路径」）。

**模板 A（默认）—— 仅参考图**：`kling omni_ref_video` @ kling-video-v4_0（no first_image / tail_image / keyframe slot exists；下方 5 张 `--image` 为**多人样板示例**——5 人会议室场景，实际按人数 N 增删 `--image` 参数）：

    kling omni_ref_video --model kling-video-v4_0 \
      --prompt "<七段式提示词：人物用 图片1..图片N 绑定身份>" \
      --duration 10 --resolution 720p --aspect_ratio "<按交付规格>" --hdr none \
      --imageCount 1 --prefer_multi_shots true --enable_audio true --keepOriginalSound false \
      --image ./char1.png --image ./char2.png --image ./char3.png --image ./char4.png --image ./char5.png
    # 槽位（CLI 实时声明 2026-12-29）：--image 按序填 image_1..image_10；--video=video_1..5；--audio=audio_1..3。
    # imageCount = 每次请求产出的视频条数（可选值 1–4，默认 1），不是定妆照张数；生成参数名以 --help 实时声明为准。
    # prefer_multi_shots：模板默认 true——通用多镜片保持 true；需单镜连续镜头按分镜如实声明时用 false（原 30s 单镜头漂移验收跑法随 v0.18.0 改判废止）。

**模板 B —— 带 Elements**：**[UNVERIFIED — 依赖 API/CLI 账号 ID 互通（element_id 在一侧创建、另一侧可用），见 §4 Open probes]**

    kling omni_ref_video --model kling-video-v4_0 \
      --prompt "<七段式提示词：参考图用 图片1..图片N 绑定身份，Elements 主体在 prompt 内以 <<<id>>> 绑定>" \
      --elements '[{"id":"…","bindName":"…","type":"image"}]' \
      --duration 10 --resolution 720p --aspect_ratio "<按交付规格>" --hdr none \
      --imageCount 1 --prefer_multi_shots true --enable_audio true --keepOriginalSound false \
      --image ./char1.png --image ./char2.png --image ./char3.png --image ./char4.png --image ./char5.png

**Pre-submission inputs-log check (Rule 0, zero-cost)** — the `提交 inputs` line must list every portrait under `image_N`:

- ✅ 正确形态（**格式为推断样例，待首跑后以真实日志替换**）：`提交 inputs: image_1=char1.png, image_2=char2.png, image_3=char3.png, image_4=char4.png, image_5=char5.png`
- ❌ 事故形态（2026-12-29，290 灵感值）：`提交 inputs: first_image=char1.png, keyframe_1=char2.png, …`

**API omni — `POST /omni-video/kling-4.0` contents sample** ([DOC kling-4-0-omni-api L37/L113/L136]; 图片 ≤10，图+视频+主体+音色 ≤15)：

> **API 路径仅供参考；学说验收（生产周期路径）目前只覆盖 CLI + 参考图路径**（API / 尾帧接力 / Elements / voice 维持 [UNVERIFIED]）。
> **端点**：`https://api-beijing.klingai.com/omni-video/kling-4.0` 为官方真实路径（快照 omni-api L234 curl 示例原文；外部评审曾误判其为占位示例，对照快照复核后保留）。
> **轮询**：`GET /tasks?task_ids=<id>[,<id>…]`（快照 omni-api L400/L419-427；task_ids 与 external_task_ids 二选一、不可同传，逗号分隔批量）。
> **鉴权**：`Authorization: Bearer ${KLING_API_KEY}`（快照 omni-api L22/L235）。
> **参考图托管**：图片素材 `url` 必填，支持 url 或 base64（快照 omni-api L126）；url 须公网可访问——走 Open-Platform file_upload 接口或自备托管。
> **计费**：走 Open-Platform 积分账户（¥1 = 1 积分，§1 路径 1），与 CLI 会员灵感值**不同池**，不可混算。
> **voice 与说话人绑定**：contents 的 `voice` 对象 = `{type, voice_id, id}`（快照 omni-api L95-96，与 `element` = `{type, element_id, id}` 同构）——`id` 是 prompt 内 `@` 引用的素材位；一个 voice 对象对应一位说话人，在各时间戳台词处用 `@<voice id>` 指明「这句由谁说」。

    {
      "model_name": "kling-video-v4_0",
      "contents": [
        {"type": "prompt", "text": "… @image_1（角色A）保持相同面容发型服装 … 台词处用 @voice_1 指明说话人"},
        {"type": "refer_image", "id": "image_1", "url": "https://…/char1.png"},
        {"type": "refer_image", "id": "image_2", "url": "https://…/char2.png"},
        {"type": "last_frame", "id": "last_1", "url": "https://…/end_state.png"},
        {"type": "voice", "voice_id": "<音色定制接口返回或系统预置>", "id": "voice_1"}
      ],
      "settings": {"resolution": "720p", "duration": "10", "aspect_ratio": "<按交付规格>"}
    }

Ordering & mixing rules [DOC L133-136, L181-185]: 多张 middle_frame/refer_image 必须带 `id`；图片类素材同传时 first_frame 必须第一张、last_frame 最后一张，并建议 prompt 内以 `@id` 引用；音色至多 3 个；`settings.audio: original`（保留输入视频原声）时**不可同时引用音色参考**，且必须至少传一段 base_video/feature_video。

**引用语法对照表**（同一素材，四种写法按端点/调用方式归位）:

| 写法 | 端点 / 调用方式 | 证据 |
|---|---|---|
| `图片1..图片10`（prompt 内） | CLI omni_ref_video：inputs 的 image_1..N 自动绑定为 图片N | [MEAS 12-29] |
| `@image_1`（自定义素材 id） | API omni：contents 素材对象设 `id` 后 prompt 引用 | [DOC omni-api L113] |
| `@图片1` / `@视频1` | 手册全能参考/视频编辑示例的 prompt 写法（API omni 面） | [DOC manual L434/L582] |
| `<<<id>>>` | Elements 主体复用（`elements` 参数 + prompt）；多模态编辑端点同用 `<<<video_1>>>/<<<image_1>>>` | [MEAS + DOC multi-elements] |

### v1.0 acceptance — production-cycle path（生产周期验收；2026-12-31 改判——原「两步合成主跑」门废止；范围 = CLI + 参考图路径）

**改判依据**：多人真人身份锚定学说的验证证据 = **2026-12-30 生产周期实跑**——真实人数、真实时长连续观察、压力拍自然发生（非脚本摆拍）、接线缺陷在生产中被抓出并闭环；证据引用 SKILL §2 [FIELD 12-30] 与 CHANGELOG [0.16.0] C1/C8 已归档条目，此处不重复铺开。合成验收跑（专用测试剧本 + 专用预算）相对真实生产周期新增信息量有限，整门据此改薄。

**废止两条（2026-12-31，废止理由详记 CHANGELOG [0.18.0]）**：① 30s `--imageCount 2` 双样本双过——双样本控制对已有的多镜头生产观察冗余；② 零 IP 验收片——合成零 IP 样本相对真实生产周期新增信息量小。原「10s 接线验证 + 30s 漂移验证」两步主跑、写死预算（1,490 灵感值）与门内探针双跑规程随门一并废止；接线与参数生效核验并入下方「生产核验项」（每次生产提交逐条过）；单价类探针确认项并入 Open probes。

**评分标准（保留，原文原样）**：**全片人工完整观看**（非抽样帧），每角色对照定妆照**并排**打分 1–5；**逐角色取全片最差时刻 ≥4** 才算过（开头/中段/结尾抽点仅作观察记录行，不是达标口径）。锚点定义（冻结，不可改）：**5 = 同一人看不出差异；4 = 整体同一人，细看有轻微差异（发际线/配饰级），一眼可认；3 = 一眼可见差异（脸型或发型走样），仍可辨认为同一角色；2 = 严重漂移，需并排对照才能确认是同一人；1 = 换人或混脸（他人面孔，或两角色特征融合）**。评分标准一经冻结不可改。打分表：`templates/acceptance-scorecard.md`（EN + zh，§6 已登记）——逐角色 × 时间点（开头/中段/结尾三抽点 + 全片最差时刻行）× 双评分人两列 + 取低值列 + 总分判定行（≥4 过），附定妆照并排对照方法一句话说明。

**评审**：用户本人 + 1 名未参与制作者**独立打分，取低者**为准。

**生产核验项（每次生产提交后逐条过，替代原门内检查项）**：① 人数零重复（声明阵容 = 画面人数，无未声明的额外人物）；② 无定格肖像开头；③ 台词-说话人-口型三者对应——**口型偏差阈值 ≤0.5s，且仅指定说话人动嘴**（对齐 Step 10 音画三档）；④ ffprobe 断言分辨率与画幅（720p / 按交付规格声明值）；⑤ 参数生效效果核：任务详情回显参数与提交参数逐项一致（回显不可得时按替代判定：ffprobe 时长/分辨率/画幅 + 输出条数 = imageCount），不再以「提交成功且无参数告警」为满足。场景检测（`ffmpeg -vf "select='gt(scene,0.3)',showinfo"`）保留为**多镜结构观察工具**，不设达标 FAIL 线——原「30s 一镜到底」判定随双样本主跑废止；多镜/单镜按分镜设计如实声明并核对。

**验收参数矩阵（v0.11.0：参数 → 服务端回显 → 可观察效果 → 无回显结论）**：

| 参数 | 服务端回显 | 可观察效果 | 无回显结论 |
|---|---|---|---|
| `--duration N` | 任务详情回显 [UNVERIFIED — 回显可得性未实测] | ffprobe 时长 = N | 回显不可得时以 ffprobe 判定，记录「回显不可得」 |
| `--resolution 720p` | 同上 | ffprobe 分辨率 = 720p 档 | 同上 |
| `--aspect_ratio <按交付规格>` | 同上 | ffprobe 画幅 = 声明值（检查项 ④） | 同上 |
| `--imageCount k` | 同上 | 输出条数 = k（检查项 ⑤） | 以输出条数为唯一判定 |
| `--prefer_multi_shots` | 同上 | 成片镜头结构（多镜/单镜，配合生产核验项的场景检测观察） | 观察性判定，无独立 FAIL 线 |
| `--enable_audio true` | 同上 | ffprobe 含音轨 | 回显不可得时以音轨存在性判定 |
| `--hdr none` | **无回显可证** | ffprobe 色彩域仅作参考、不作 FAIL 依据 | **保持 [UNVERIFIED]** |
| `--keepOriginalSound false` | **无回显可证** | 无输入原声即无可观察效果 | **保持 [UNVERIFIED]** |

> 回显可得性本身未实测 [UNVERIFIED]；凡「服务端回显」与「可观察效果」两栏均不可证的参数（如 `--hdr none`、`--keepOriginalSound false`），一律保持 [UNVERIFIED]，不得以「提交成功且无参数告警」当生效证据。

**升 v1.0 前置条件（改判后）**：① **生产周期证据归档**——12-30 周期已实质满足（指针见上「改判依据」）；② **打分表完成归档**——open human step：用户本人 + 1 名未参与制作者按 `templates/acceptance-scorecard.md` 打分并归档，**任何 agent 不得代打分**。两项齐备 → v1.0；打分不过 → 按失效模式成文记录（学说按证据如实降级，不静默重跑）。

**Open probes**: Flash 灵感值 exchange rate; Flash first_frame-only anchoring; API omni last_frame/middle_frame + refer_image mixing semantics; API/CLI account ID interoperability (element_id / voice_id created on one side usable from the other) [UNVERIFIED]; multimodal-edit endpoint viability for multi-character repair (Path B); 4.0 output copyright-lottery rate; 5 张参考图时每秒单价仍为 10 灵感值/s（「单价与参考图张数无关」属 [DOC 推断] 假设，CLI 灵感值池未验证，§1 两套计费 never mix——原门内探针确认项①并入，由下一次生产/探针实扣确认）；imageCount>1 计费线性（原门内探针确认项②并入）。

**Watch item — official video continuation（视频续拍）**: the 4.0 manual lists 官方续拍 (upload video, extend up to 2min) as 即将上线 [DOC manual]. When it ships, re-evaluate Step 12（拼装）: model-native continuation may replace hard-cut concat chaining for >30s films, and the 30s single-take ceiling doctrine may need a rewrite. Do not adopt before it is generally available and probed.

## 5. Prompt architecture (official seven-section format [DOC cases 1, 6.3, 6.6] + our field additions)

```
1. SCENE CONTEXT — hard counts ("EXACTLY <N> SUBJECTS — NO DUPLICATES, NO UNDECLARED EXTRA SUBJECT", N = actual subject count——人/宠物/吉祥物/机器人等全部声明主体), duration, shot count, genre, realism lock (**declared per genre** — live-action genres: photoreal live-action; no cartoon/CG/game look; animated/stylized genres invert this lock, see the §4 genre-adaptation table).
2. ACTIVE REFERENCES — 图片1..图片N duty statements (N = actual reference count), one per subject/asset — 人物=定妆照（frontal character sheet）、产品=包装图（packaging shots）、场景=环境图（environment stills）、非人主体=多角度参考照 — each ending with a 100%-match preservation clause.
3. LOCATION MAP — room layout, seat positions, camera side, travel axis; background text/boards declared blank and unreadable (genre adaptations per the §4 genre-adaptation table — e.g. product/ads declare brand copy instead of blank).
4. FIRST FRAME AND SPATIAL BLOCKING — opening composition and where every declared subject/asset (character, product, scene, non-human subject) is at t=0.
5. FORMAT MODE — shot list with hard cuts (or declared single take), each shot's time range, one primary action per beat.
6. OPTICS — lens/FOV per shot, depth of field.
7. CAMERA — camera start and settle per shot, handheld behavior, light direction.
+ DIALOGUE (optional — skip entirely for no-dialogue projects; declare ambient sound per the Step 10 no-dialogue branch instead) — timestamped, speaker-bound, `say exactly` quoted, per-speaker voice line, rhythm rules (one speaker at a time; nothing in mouth).
+ GUARD LINE — "No cuts beyond the declared shots, no undeclared extra subjects, no wardrobe changes, no subtitles, no overlays, no text, no subject beyond the declared cast."
+ IDENTITY RE-ANCHORS — inside every beat: one anchor sentence per active reference slot, written per the four typed templates below (逐拍锚定句模板四分型：人脸型/产品型/场景型/非人主体型).
```

**GUARD LINE "no text" priority**: the guard clause bans in-generation text by default. If a beat genuinely needs a diegetic sign (Step 11), remove "no text" from that generation's guard line AND declare the sign's content in section 3 (LOCATION MAP) — the scene-specific declaration overrides the default clause; never leave "no text" in the guard line while demanding on-screen text in the same prompt.

**逐拍锚定句模板（按锚定对象分型，v0.11.0 架构参数化）**：+IDENTITY RE-ANCHORS 的锚定句按锚定对象分型套用（每拍一句、紧跟该拍主动作；锚定对象 = 第 2 段 ACTIVE REFERENCES 声明的素材位）：

- **人脸型**（人物参考图）：`<时间>：<图片N>（<角色名>，保持相同面容、发型与服装）<动作/台词>`；
- **产品型**（产品参考图）：`<时间>：<图片N>（<产品名>，保持相同 logo、包装与形态）<动作>`；
- **场景型**（环境参考图；**空镜锚定亦属此型**——NO SUBJECTS 只声明无人物/动物主体，≠ 无锚定）：`<时间>：<图片N>（<场景名>，保持相同布局、材质与光线）<事件>`；
- **非人主体型**（宠物/吉祥物/机器人参考图）：`<时间>：<图片N>（<主体名>，保持相同外形特征与配饰）<动作>`。

素材位数量由第 2 段「one per subject/asset」决定，锚定句逐拍对应同一素材位；座次图/禁混脸仅同类锚定素材 ≥2 启用（§4 触发规则）。

**Official extension sections [DOC case 9②, the flagship full prompt]** — the seven sections are the skeleton; the official full example extends them with: `ACTION TIMING`（逐拍动作+硬切时间点）, `PHYSICS`（重量/形状保持/接触合法性）, `LIGHTING`（分段光向与回归）, `AUDIO`（环境底+分段音效+无音乐声明）, `CHARACTER ACTING`（单主体一致性+动作节奏）, `STYLE`（质感/颗粒/调色+端点帧保真）, `QUALITY`（手部/几何/阴影一致性+负面清单）, `POSITIVE CONSTRAINTS`（正向硬约束逐条）. Use the extension sections when the shot involves physical object interaction, editorial time jumps, or endpoint-frame fidelity; skip freely on simple beats.

**Prompt length caps [DOC kling-4-0-omni-api L102]**: 4.0 omni shares the Flash caliber — pure EN ≤26,000 chars; pure non-EN ≤11,000 chars; mixed input must satisfy EN÷26,000 + non-EN÷11,000 ≤ 1. Cast budget guidance (parameterize by actual headcount N): seven-section skeleton ≈1.5–2k non-EN chars; identity binding ≈100 chars per character, repeated per act; per-beat re-anchors ≈40 chars each; dialogue ≈4.4 chars/s × total speech seconds [FIELD on 4.5]. Keep the assembled prompt under ~9,000 non-EN chars (≈82% of the cap) and count before submit — if over, trim in this unified order: **shorten dialogue lines first ([DOC §5] 本节口径)， then drop VISUAL DETAILS ([EXT] §5.1 社区段)； never drop identity re-anchors.**

**Keyframe anchor 写法 [DOC case 9]** — three official templates, with endpoint mapping:
1. 首帧：`@图片1 作为首帧，[后续发生什么]` — when combined with a motion-reference video, goes through **omni** endpoint (`/omni-video/kling-4.0`, contents: first_frame + feature_video) — consistent with Rule 0: dedicated image-to-video is for first-frame-only jobs;
2. 首尾帧：`@图片1 作为首帧，@图片2 作为尾帧，生成中间的[过程]` — **only when the task carries NO reference material** may this go through the dedicated image-to-video endpoint (contents: first_frame + last_frame; suited to 过程展示/工艺/前后对比). The moment character/subject references are needed in the same task, it MUST go through omni (contents: first_frame + last_frame + refer_image; ordering: first_frame first / last_frame last [DOC omni-api L136]) — mixing semantics [UNVERIFIED, probe before relying]; walking image_to_video with references re-commits the Rule 0 accident;
3. 尾帧：`@图片1 作为尾帧，[前面发生什么]` — reverse anchor (e.g. live action freezing into a painting).

Style note [DOC case 7]: prefer positive description + explicit negative exclusion for style swaps.

### 5.1 Community-reported prompting doctrine [EXT 2026-12-29 — external practitioner experience, not yet field-verified on our runs; re-validate before relying]

Cross-model comparison of practitioner playbooks (Molyin / fal.ai / lumalabs / turnaroundsheet / pixo / flyaigh 4.0 hands-ons; kovapi / pika / recraft / orcarouter / haowenji / awesome-kling-4.5 4.5 hands-ons). What transfers, what doesn't:

**4.0 (multi-reference) casting rules [EXT, convergent across ≥4 independent sources]**:
1. **Never cast two characters from one group photo** — faces/outfits blend. One clean solo frontal image per character (正面必配)； 2 refs/character (frontal + side) is the common upgrade for stability — **侧面可选升级，5 人即满 10 张上限（与 Step 3 统一口径）**.
2. **Words describe color and motion; pictures pin shape** (Michael Aubry's rule): put identity geometry in images, put colors/actions/timing in text.
3. **Lock left/right screen positions in the prompt and explicitly forbid swapping** ("Keep the two characters distinct; do not mix their features", "谁站哪边、谁看谁、什么不能互换").
4. **Repeat each character's anchor sentence at every shot cut** — converges with our per-beat identity re-anchors (§5 +IDENTITY RE-ANCHORS).
5. **State which asset wins on overlap** ("当两个素材有重叠——产品图和场景图里都有同一张桌子——指定哪一张说了算").

**Prop-holding clause [FIELD — 项目剧本实测（剧本 §四/§六），v7.9 / v7.9.5]**：道具持法与左右手必须写进文字锚——盾类不写持法必然拿反（v7.9 实测）、锤类不写哪只手拿则道具消失；与 rule 2「文字管颜色动作」同向（可写细节写明确），外貌文案的精确化口径见 §2 的 [FIELD 12-30]。

**Prompt-order and phrasing rules [EXT + DOC]**:
6. **[EXT 第三方社区写法，非官方格式]** Community section order: `SUBJECT → ENVIRONMENT → ACTION → CAMERA → VISUAL DETAILS → AUDIO`; one primary idea per shot; **one camera move per shot**; name the shot size. ⚠️ 官方结构与此不同，勿把上面 6 段命名当官方规定：官方 §8.1 是一句话写法（主体/场景/动作/情绪 + 镜头/时序/声音/保留条件，manual L1026）；§8.2 是四段结构（【素材职责】【整体设定】【分段事件】【声音】，manual L1028–1052，§8.2 全文至 §8.3 前）。
7. **Describe evidence, not adjectives** — replace 电影感/高级感/cinematic with concrete lighting/material/composition; the official manual's FAQ (manual L1163–1165「生成结果与预期不符时如何调整」) checks this second: first verify each asset declares its duty, then replace abstract words like 高级感/电影感 with concrete descriptions.
8. **Minimize negative instructions** [DOC 手册 §8.1「减少抽象词汇和泛化的否定表述…减少模型的猜测」manual L1017 / §8.7「不要将否定词扩展为与任务无关的长清单」manual L1096 / prompt-guide「指定风格时，采用正向描述加负向排除的写法效果更稳定」prompt-guide-full L717（§7 视频风格编辑，风格替换场景，非通用否定句建议）；官方仅给实践建议，「否定句提高错误概率」的因果机制系社区经验，非官方表述] — ⚠️ tension with our GUARD LINE: our field runs on 4.5 (v0.9.x era) passed with a long negative guard line **[FIELD on 4.5]**, so keep it but treat brevity as an open optimization: prefer positive phrasing ("keep exactly the declared cast seated as listed") over a wall of 不要.
9. 长度指标单一化——**可操作计数 = §5 的 [DOC] 字符上限**（纯非 EN ≤11,000 字符，omni-api L102；API 硬限，提交前可本地点数）；**[EXT] ≤8,000 tokens 为软目标**（社区实测质量预算；tokens 无法本地可靠计数，不作操作口径，仅作经验参考）。超长删减次序与 §5 统一：**先缩台词（[DOC §5] 预算节），后删 VISUAL DETAILS（本节 [EXT] 社区段）；identity re-anchors 永不删**。With §5 extension sections + per-beat anchors + dialogue a large-cast script can approach this.

**4.5 techniques that do NOT transfer to 4.0 [EXT]**: camera-route-through-space writing (doorframe/corridor landmarks, 起点高度/途经开口/相对方位/速度升降/终点落幅), timed-beats-summing-to-duration, timing buffers (model runs ~1s early — leave 1–2s between key events), costume-change shot splitting. These belong to kling45-workflow; importing the single-take camera-route style into a 4.0 multi-shot shot list is a category error.

**Cross-model one-line doctrine**: 4.0 = 图片锁形状、文字管颜色动作（多人身份靠参考图）；4.5 = 首帧锚身份、文字管整条运镜路线（单人长镜头靠分时节拍+空间地标）。

## 6. Templates (vendored from kling45-workflow @ 25e3086; provenance note in each file)

- `templates/prop-timeline-template.md` — prop/costume state table, compiled before storyboarding (EN + zh).
- `templates/dialogue-action-template.md` — dialogue-action order table (EN + zh).
- `templates/world-bible-template.md` — world bible (EN + zh); **kling40 extension**: a dedicated "subject anchoring for non-character subjects" section (products / scenes / non-human characters), template-ized from the §4 type adaptation table.
- `templates/segment-handoff-template.md` — segment handoff table for CLI-path hard-cut boundaries (EN + zh); **kling40 extension**: v0.14.0, filled per segment boundary at storyboarding (Step 4), checked line-by-line at Gate A. **v0.15.0 extension**: optional CLI tail-frame reference anchor — binding-sentence template + mount checklist appended to both EN and zh templates [UNVERIFIED on 4.0 — pending 3s probe]. **v0.18.0 extension**: new「Handoff method (接力接法)」column — each boundary picks a row from the Step 12 selection table (hard cut remains the default fallback row); hard-cut boundary semantics unchanged.
- `templates/acceptance-scorecard.md` — acceptance scorecard for the §4 production-cycle path (EN + zh); **kling40 extension, v0.18.0**: per-character rows × time points (opening / middle / end + the deciding full-film worst-moment row) × two independent reviewers with a take-the-lower column and a verdict row (≥4 passes); one-line canonical-portrait side-by-side method note; marked as an **open human step** (agents never score).
- Identity binding block (new, 4.0-specific): one line per character, kept verbatim across every generation of the project. Generator: `tools/identity_binding.py` (v0.17.0) — character manifest → ACTIVE REFERENCES / binding sentences / per-beat anchors / slot budget / Rule 0 line (EN + zh).

## 7. Tools

All six production tools are **vendored/native in-repo** under `tools/` (the five production tools are vendored from kling45-workflow @ 25e3086 / v1.2.1; each file's provenance header lists its per-file adaptation notes): `tools/storyboard_svg.py` (Step 4 storyboard SVG), `tools/video_qc.py` (Step 7 three-layer QC — the aspect-ratio assert extension planned in the v0.11.0 text is **implemented as of v0.17.0**: declare `expect.aspect_ratio` (e.g. `"16:9"`) and the deterministic layer compares ffprobe width/height against it (±2% encoder-rounding tolerance); a mismatch is a deterministic FAIL and is never downgraded), `tools/title_overlay.py` + `tools/assemble_final.py` (Step 11 post: title overlay + final assembly; font env var renamed `KLING40_FONT_DIRS`), `tools/segment_chain.py` (Step 12 — **仅 API 路径适用**：尾帧抽帧接力只在 API 侧可行，CLI 分段边界是硬切、用不上此工具，见 Step 4 / Step 12；本文件已按该口径改写而非照抄). Chinese-rendering fonts live in `fonts/` (OFL, see `fonts/README.md`); **no sibling-repo dependency remains**. **v0.17.0 additions (native to this repo)**: `tools/credit_probe.py` (price-probe wrapper — `parse` reads `creditsConsumed` from a task JSON/log, back-computes credits/second and reconciles against the §1 anchors; `run` builds the 3s probe argv per §4 Template A with budget estimate, **dry-run by default, explicit `--execute` to actually call the CLI**) and `tools/identity_binding.py` (character manifest → identity-lock block: ACTIVE REFERENCES / per-character binding sentences / per-beat IDENTITY RE-ANCHORS by the four typed templates / slot-budget accounting with the C6 drop order / Rule 0 compliance line; EN + zh). Until v0.17.0 these were named v1.0 build items and probes were parsed by hand — that manual step is retired.

## 8. Pitfalls (all field-hit unless noted)

- First-frame board aspect silently sets output aspect (the 640×640 accident came from the **first-frame** board — adaptive's inheritance chain does not include per-character reference images [DOC manual L67]) → always pass an explicit `--aspect_ratio`（按交付规格；竖屏 9:16 等均合法）on 4.0 [FIELD on 4.5].
- Composed first frames via image models cross character features (glasses/hair migrated between two women; one character duplicated) → prefer real photos as per-character references on 4.0; if you must compose, bind per-image identity with explicit "禁止交叉混淆" and verify counts [FIELD×2 failures on 4.5].
- Sampled-frame QC (1fps grid) cannot see in-motion identity drift; the user's full watch is the only reliable gate for drift [FIELD on 4.5].
- Prompt-level IP-name scrubbing alone (renaming trademarked character names) did NOT dodge the output copyright scan in our probe cycle — treat the visuals as the trigger surface; don't waste credits on rewording-only retries [FIELD on 4.5; probe details in private notes, kept out of the public repo].
- Famous trademarked declaration lines in Latin script are hard triggers; localized-language phrasing passed within the same probe cycle [FIELD on 4.5; exact trigger words in private notes]. Treat every such line as guilty until probed (§3); re-probe per line on 4.0 [UNVERIFIED on 4.0].
- 480p output (4.5) makes faces waxy and amplifies drift visibility at upscale; 4.0 720p carries 2.25× the face pixels (resolution arithmetic, not a measured generation).
- Kling region split (klingai.com vs kling.ai): verify via `kling who_am_i` before any spend [DOC].
- `image_to_video` keyframes look like identity slots but are temporal frames — portraits wired into `first_image`/`keyframe_*` anchor nothing (frozen-portrait opening + free-floating faces) → multi-character runs go through `omni_ref_video` only; verify the submitted `inputs` list before paying [FIELD, 290 灵感值 lost 2026-12-29].

## 9. Sources

> **v0.9.1 起快照不入库**（版权考量，2026-12-29 拍板）：`docs/official-snapshots/` 本地保留、git 不追踪；重抓脚本 `docs/official-snapshots/fetch.sh` 与文件一一对应，抓取日期 2026-12-28/29。以下引用一律「本地路径 + 官方 URL」双写。

> **行号引用锚点化说明**：全文对快照的 `L<行号>` 引用按**本仓本地落盘件**核对；第三方复现请以「**章节标题 + ≤20 字锚点短句**」定位（正文引文均已给出原文短句），行号仅作本仓参考——快照重抓或上游改版可能使行号位移，锚点短句不受影响。

> **哈希双列（v0.10.0 起）**：清单同页给出**原始抓取哈希**（抓取落盘件原样）与**规范化哈希**两列。规范化步骤写死于 `fetch.sh` 的 `norm()`：① 去 UTF-8 BOM；② CRLF→LF；③ 去文件头 HTML 注释块（`<!--` 起、至首个 `-->` 行）与首部空行。原始列用于对账抓取日实物（13 份登记哈希 = 抓取日实物；现行本地件中 **10 份**（9 份抓取原样件 + part1 截断历史件）与登记原始哈希**逐字一致**；elements-api / multi-elements / llms-index 三份与登记原始哈希**不一致属预期**（本地分别为人工整理版 / PART A+B 拼接件 / 本地形态件，原因已在清单行内标注）；part1 与登记原始哈希**一致**，其「预期不一致」的对象是**重抓件**（重抓 = 全文覆盖本地截断件，见清单行内「预期不一致 vs 重抓」标注）；**跨环境核对**以规范化列为准）；规范化列用于跨环境一致性核对（线上件按同一步骤规范化后应与规范化列一致，纯行尾/包装层差异不再构成假阳性）。fetch.sh 每次运行另写 `manifest.tsv`（本地，不入库）：file / URL / UTC 时间 / HTTP 状态 / ETag 或 Last-Modified / 字节数 / 双哈希。**哈希不一致处置（写死）**：任一哈希不一致 → 按下方快照索引表「用途」列找出依赖该快照的 [DOC] 结论**逐条复核**——官方文档更新属漂移非损坏；不得仅按哈希差异静默重抓覆盖。

**快照索引**（local snapshot ↔ official URL, klingai.com/document-api）:

| local snapshot | official URL | 用途 |
|---|---|---|
| kling-4-0-manual.md | /api/usage-guide/kling-4-0 | §0 表 / §2 Rule 0 / §5（v0.9.3 尾已 curl 全量重抓：82883 B/1169 行 LF，sha256 30e24d79…，两次重抓逐字节一致；覆盖线上 100%，含 §7.2/§8/§9/§10——此前 50000 字符截断缺 253 行已修复；L47/L67/L116/L434/L582/§5.1 L359/§6.9 L830 行号引用复核未位移） |
| kling-4-0-prompt-guide-full.md | /api/usage-guide/kling-4-0-prompt-guide | §5 七段式 + case 9②（116KB，9 sections；不存在 case 10） |
| kling-4-0-prompt-guide-part1.md | 同 full URL（早期部分抓取——web_fetch_exa 20000 字符截断抓取，尾带显式截断标记；不可重抓——重抓=全文覆盖） | **不可复现**——仅本地历史留存，勿删，勿据其核对行号 |
| kling-4-0-omni-api.md | /api/video/4-0/video-omni | omni contents 全集 / 长度上限 / 引用语法（§4 Canonical） |
| kling-4-0-flash-omni-api.md | /api/video/4-0-flash/video-omni | Flash 分支 F1–F5 |
| kling-4-0-elements-api.md | /api/video/4-0/elements | Elements 主体管理（**本地为人工整理版，重抓为纯 markdown**——依赖它的 [DOC] 结论均已标注「已按人工整理版核对，原始抓取件待复核」） |
| kling-4-5-preview-text-to-video.md | /api/video/4-5-preview/text-to-video | §0 supersession（refer_image / aspect_ratio / 1080p 直出） |
| kling-4-5-preview-image-to-video.md | /api/video/4-5-preview/image-to-video | §0 supersession |
| kling-4-5-preview-draft-to-video.md | /api/video/4-5-preview/draft-to-video | §0 supersession |
| kling-pricing-video.md | /pricing/base/video | §1 双路径计费（生成含待编辑视频 ×2 / 多模态编辑 3积分/5s） |
| kling-4-0-voice-customization.md | /api/video/4-0/voice-customization | §4 API voice 绑定 / Step 10 音色管理端点组（**v0.9.4 补抓**——此前无快照、引用处不可复现；官方 URL 见 llms-index） |
| kling-multi-elements-edit-api.md | /api/video/multi-elements (+ /create-multi-elements) | §4 Step 8 Path B（fetched 2026-12-29；本地为 **PART A+B 拼接件**（fetch.sh 组装口径：头注释 + 两段分隔标记），图片处为 base64 实数据——与纯重抓件预期不一致属拼接口径所致，非占位差异；本地逐字节形态见当日 manifest.tsv） |
| llms-index.md | /llms.txt | 全站文档索引（本地行尾/字节形态随抓取史与覆盖策略而定——**fetch.sh --apply 不覆盖本件**，见下「覆盖策略」；规范化（去 BOM + CRLF→LF + 去头注释块）后与线上核对，行号/条目引用不受影响） |

**快照完整性清单**（13 份 = v0.9.1 撤库存量 12 份 + v0.9.4 补抓 1 份；**其中 12 份可重抓，part1 仅本地历史留存不可重抓**——fetch.sh 结束按实际生成数与清单计数核对，part1 缺失时报「历史件仅本地留存」不完整而非完整成功；只公开哈希与字节数，快照本体不入库；哈希双列口径见上；重抓后以本表核对完整性，重抓日期见 manifest.tsv；**原始哈希列仅维护者本地对账，跨环境核对只看规范化列**）。**覆盖策略（v0.11.0 返修写死）**：`fetch.sh --apply` 只替换 **9 份抓取原样件**；`kling-4-0-elements-api.md`（人工整理版）/ `kling-multi-elements-edit-api.md`（PART A+B 拼接件）/ `llms-index.md`（本地形态件）三份**派生/整理件一律不覆盖**（keep_local()）——重抓结果仅入 manifest.tsv 与差异报告并提示「请人工比对处置」，是否采用由人工决定；下表 bytes/原始 sha256 为**抓取日登记实物**，9 份与本地现行件逐字一致，上述 3 份与本地现行件不一致属预期（本地为派生/整理/形态件，非抓取原样）：

| snapshot | bytes | 原始抓取 sha256 | 规范化 sha256 | 抓取日期 |
|---|---|---|---|---|
| kling-4-0-manual.md | 82883 | 30e24d7924bf3194ed13d7c2f00b8fd44d984c9bb7015928a3d161132fb16044 | 10058815fb593c51ca2f2af3d51a27039c445768f65d33b0e696e01a1391ddb7 | 2026-12-29（v0.9.3 全量重抓） |
| kling-4-0-prompt-guide-full.md | 116653 | 45c1fcfbeab48577906f71a8ea9c1b218ddea3dc97f8955aa72f16b8a622d6a2 | 18821ccca04ad0cee51b31c75572740fc1f5efc364c60f760dfc2d50bfa54a63 | 2026-12-28/29 |
| kling-4-0-prompt-guide-part1.md | 37343 | d7640ab7e1cd598faff4789cacebc469dc8b6843d42f67ec1f9056c164b7f97b | 7cd0ebb87844a23503f07a029914fa97f3b4463c452efea683a918d02549a03a | 2026-12-28/29（截断件，不可复现——**预期不一致 vs 重抓**：重抓=全文覆盖截断件，字节必异） |
| kling-4-0-omni-api.md | 56206 | 0e6d14e1ac8fb699f28fcf689fe80d0233a71ecc0f454593a0782db5a07eb47e | 10f4be43ee849a78589cd8ae2484be5fda95e4520f59f337bac07bfa98bde69c | 2026-12-28/29 |
| kling-4-0-flash-omni-api.md | 52280 | fffc13f4a8607c3158da9d49f6a80bc1c3729c8e37fbc380036e8c70d3ae41d8 | ec0e89941e22ee634bcd8d8f8efe20ccbf9eb7f86322403d022712cb253292f6 | 2026-12-28/29 |
| kling-4-0-elements-api.md | 27846 | a6fc7ddaf90e737657e46bd2371294d30bf4c39950ec0e0ef6c58499e1036b1d | 03a76b308aaf3afb0ff24ccfe357b324a2cf7bc4e74de0f1144ade052549c466 | 2026-12-28/29（人工整理版——**预期不一致 vs 重抓**：重抓为纯 markdown） |
| kling-4-0-voice-customization.md | 19526 | d1f1eb7b8be0667cc1dfea08b57dc87749e32cf1531c736b04c199611e789b93 | 5ced468b2c4f87221cc6faf5720737edc1d2017a0dbbd1cbc7449fe4aa37e636 | 2026-12-29（v0.9.4 补抓） |
| kling-4-5-preview-text-to-video.md | 30314 | 62ed56df5100698fb73ec98e3bbf21ee08d7b659135e378c1d1469cd70f314ce | 46253ea27a3431f4ed99875703d8801badd9f961b8670bac101d711e89937a40 | 2026-12-28/29 |
| kling-4-5-preview-image-to-video.md | 42506 | bd017cb62a8279d4d360cf5b3f6d405ab7d62407499f42b8b37d29d74088606f | 55923fb42800f50b9981ed3ca3a1b4574821a29da147f198405c5745dcb8983b | 2026-12-28/29 |
| kling-4-5-preview-draft-to-video.md | 28305 | 37228ead866b6554ff07f81046d95c49c86172126f0eab83ccf955834dbd7004 | 238ed07bb136501d348408a2d7029da4c340958ad9ad45ec54d3dfc76027704b | 2026-12-28/29 |
| kling-pricing-video.md | 7832 | f7bff0284872276cdfba4c884526985ed672b67f5a47ca5d207474807d0f0882 | c8fd524beb579a3f6195878cbe3e68dd2b3b98b04e90ec39658c22785dcb0d7d | 2026-12-28/29 |
| kling-multi-elements-edit-api.md | 46533 | 66ff8c19fdb6f5b9234c2854ecc379ae7fb3a5c364fe2b2c07a29b3bb272d2f9 | 00fe6c5eed6175b71e2557045f2fc910ba67d84d43c54d7ec073a84eeaa8f408 | 2026-12-28/29（PART A+B 拼接——**预期不一致 vs 重抓**：本地为拼接件、图片处 base64 实数据，口径见快照索引行；**--apply 不覆盖本件**） |
| llms-index.md | 49816 | c9b30a978823acc76a061886858192e525f89c837eade98b8a5234cae36e6b57 | da6a38c018b70594420aa4307ba2f6726f4eb4de058c354251f94d459d9b1365 | 2026-12-28/29（本地形态件：行尾/字节随抓取史与覆盖策略而定，跨环境核对以规范化列为准；**--apply 不覆盖本件**） |

- Measured: `kling who_am_i` (CLI 0.5.10) model/argument/inputs specs for image_to_video & omni_ref_video; price probe 3s@720p+2refs=30 灵感值.
- Field: 2026-12-28 5-character meeting-room project (4.5 Preview) — full-length single-take run passed with end-of-take identity drift; one output-stage copyright FAIL (full credit loss, logged); 16:9/1:1 sheet builds, seating/staging doctrine, copyright-lottery bisection probes. Loss/trigger details kept in private notes (untracked since v0.9.1).
- Related: kling45-workflow v1.2.1 @ 25e3086 (`~/Projects/kling45-workflow`) — pipeline methodology sibling; its tools/templates/fonts/tests are **vendored into this repo** as of v0.12.0 (source @ 25e3086 / v1.2.1).
