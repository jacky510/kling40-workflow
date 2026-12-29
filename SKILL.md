---
name: kling40-workflow
description: "General-purpose production workflow for Kling 4.0 / Kling 4.0 Flash video — all genres except song-and-dance musicals; forged on the hardest case: multi-character live-action identity anchoring. Built on official docs (fetched 2026-12-28/29), CLI-measured parameters, and one field-test cycle. Draft — field validation in progress."
version: 0.9.4
license: MIT
compatibility: Claude Code / Codex / Cursor / Gemini CLI / Hermes Agent / any skill-capable agent
---

# kling40-workflow · Kling 4.0 Multi-Character Real-Person Film Pipeline (Draft)

A general-purpose production workflow for **video production on Kling 4.0 / Kling 4.0 Flash** — all genres except song-and-dance musicals (live-action drama / ads / product / scenes / solo vlog…). Forged on the hardest case: **photoreal, multi-character dialogue films**, with per-character identity anchoring (the drift killer), explicit aspect-ratio control, native multi-voice dialogue, and a three-layer quality doctrine (deterministic + AI-vision sampled frames + mandatory human full-watch, see §4 Step 7). Companion to `kling45-workflow` (same author; 4.5 Preview long-take pipeline). This draft must pass field validation before v1.0.

> **Evidence levels used throughout** — every claim is tagged:
> **[DOC]** official documentation (klingai.com/document-api, fetched 2026-12-28/29); **[MEAS]** measured via `kling who_am_i` / CLI probe (CLI 0.5.10, region klingai.com, membership credits); **[FIELD]** our own generation runs (2026-12-28, 5-character meeting-room comedy, full-length attempts on 4.5 + price probes on 4.0); **[UNVERIFIED]** plausible but not yet tested — must be probed before relying on it.

> **Status**: §0/§1/§5 (model facts, billing, prompt architecture) are [DOC]/[MEAS]-backed and safe to use. The anti-drift staging and copyright sections in §2/§3/§4 are extrapolated from one 4.5 Preview field cycle onto 4.0 — treat as strong hypotheses, re-validate on your own project and on 4.0 before relying on them. **Update 2026-12-29**: the 29s/720p 4.0 demo completed (290 灵感值). Its result is folded back as §2 Rule 0 — the run was submitted through the wrong command (`image_to_video`), so it validates the wiring doctrine, NOT the identity-anchoring pipeline. v1.0 still requires one correctly-wired `omni_ref_video` multi-character field run.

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
| Video editing (base_video + replace subject) | ✅ — **can repair drifted characters post-hoc** [DOC] | ✅ (3–20s) [DOC] | ❌ |
| Draft→upscale cost pipeline | ❌ (no draft mode; pick resolution at generation) | ❌ | ✅ 480p→1080p |

**Choose 4.0 when**: 2+ recurring characters (identity anchoring is architecturally supported [DOC], pending confirmation from a correctly-wired field run — see the v1.0 acceptance gate), you need explicit 16:9, you want 720p+ in one pass, or you may need post-hoc character repair.

**Aspect-ratio note [DOC vs MEAS]**: the official API accepts 21:9/16:9/9:16/1:1/**4:3/3:4/adaptive** (default adaptive, kling-4-0-manual L67); the CLI surface measured above exposes a subset. On the API side prefer explicit values over adaptive — adaptive inherits aspect from base_video → keyframe image → feature video in that order [DOC on 4.0, manual L67; the chain does NOT include per-character reference images], which is how a 1:1 first-frame board silently produced 640×640 output [FIELD on 4.5; 640×640 ≈ 480p-area output].
**Choose 4.5 Preview when**: single character, long single take (45s), or you want the cheap 480p draft→upscale pipeline.

> **2026-12-29 supersession notice**: the official 4.5 Preview endpoint docs (fetched today, `docs/official-snapshots/kling-4-5-preview-*.md`) correct three cells that were previously CLI-measured: 4.5 Preview **does** accept `refer_image` (multi-image reference), **does** have an explicit `aspect_ratio` param (7 options; ignored in the first/tail-frame scene), and **can** output 1080p directly. Where DOC and MEAS disagree, DOC wins and the MEAS claim is annotated as a CLI-surface limitation — **kling45-workflow's SKILL.md carried the old "no reference images" doctrine — corrected and released in kling45-workflow v1.2.0 (2026-12-29)**. What remains exclusive to the 4.0 family (vs 4.5 Preview): Elements (主体复用), voice surface, keyframe entry, mixing references with first/tail frames, and 4K/HDR.
**Choose 4.0 Flash when**: same needs as 4.0 but shorter (≤20s), 720p-only, and cheaper; good for probing/filter-bisecting before committing 4.0 budget.

**Needs → tier decision table** [DOC kling-4-0-manual §5.1 + API surface /video/4-0-flash/]:

| 需求 | 落哪档 | 官方依据 |
|---|---|---|
| 时长 >20s（单条或拼装段） | **4.0** | Flash duration 3–20（endpoint doc）；4.0 3–30 |
| 输出 1080p / 4K / HDR（大屏/终版） | **4.0** | Flash settings.resolution 仅 720p |
| 多角色固定音色 / 音色克隆 / 主体绑定音色 | **4.0** | §5.1：Flash 音色克隆、主体绑定音色均不支持；Flash API 无音色管理端点组、omni contents 无 voice 类型 |
| 首尾帧锚定 / 中间关键帧（≤10 张） | **4.0** | §5.1：Flash 首尾帧、多关键帧不支持 |
| 漂移片段 >20s 的事后视频编辑修复 | **4.0** | Flash 编辑仅 3–20s |
| ≤20s 探针 / 版权过滤二分 / 低成本试错 | **Flash**（省钱档） | API 价 ¥0.6/s vs ¥1.0/s [DOC] |
| 单人/双人短剧情、文生或图生直出 | Flash 可承载 | omni 端点同构，element 锚定完整 |

一句话路由：**凡是「正式片三要素」——超 20 秒、超 720p、多人固定音色——中占任何一条，落 4.0；全不占，Flash 省钱。** 身份锚定（refer_image + element）两档都完整，不构成选档理由。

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

**Editing/repair billing — two documented paths [DOC pricing-video + multi-elements API, fetched 2026-12-29]**: (a) a *generation* task that carries a 待编辑视频 (base_video) bills under the input-video formula ×2 — 4.0 720p ¥0.6/s × output×2 → a 5s edit = 6 积分, i.e. **20% MORE than regenerating the same 5s clip fresh (5 积分)**; (b) the dedicated *multimodal video editing* pipeline (`/v1/videos/multi-elements`) bills per 5s of output: **3积分/5s@720p, 5积分/5s@1080p** — 40% cheaper than fresh 720p, but constrained (5s/10s output only; input video 2–5s or 7–10s; 1–2 images per task; prompt ≤2500 chars). CLI 灵感值 cost for either path [UNVERIFIED].

**CLI-measured credit costs** [MEAS 2026-12-28]: 4.5 Preview 480p = 4 灵感值/s; **4.0 720p = 10 灵感值/s** (3s probe with 2 reference images = 30 灵感值). Plan budgets with these, then re-probe: credit prices drift with membership tier.

**Iron rule — price probe before every campaign**: shortest task (3s) on the exact model/resolution/ref-count you plan, read `creditsConsumed`, then compute the full budget. A top-up or a completed run is not authorization for the next one.

**Copyright filter economics [FIELD on 4.5; principles only — probe/loss details in private notes]**: the output-stage copyright scan is probabilistic — failed *submissions* are uncharged; *completed-but-flagged* generations are charged in full. Assume the same lottery exists on 4.0 [UNVERIFIED on 4.0] and budget accordingly: each attempt risks full cost. File a `kling feedback` (category CONTENT_POLICY_AMBIGUITY) on every lost run — it is free and creates an audit trail.

## 2. Identity doctrine — why characters drift, and the 4.0 fix

Mechanism [HYPOTHESIS — community-consistent reconstruction, not officially documented]: Kling jointly generates the whole clip; the first frame (4.5) or reference images (4.0) are the only pixel evidence of identity. **Any entity that leaves frame, is occluded, or is far from camera loses its pixel evidence — its reappearance is a fresh generation from prompt semantics alone** (faces get re-invented). Within one clip, identity is enforced by spatio-temporal attention to the conditioning frames; attention dilutes with clip length, motion complexity, and small face area.

**Field symptom [FIELD, 4.5]**: five characters, one full-length single take, faces drifted far from定妆 references by the end; sampled-frame QC (1fps grid) missed the in-motion drift — the human full-watch caught it.

**Rule 0 — command wiring [FIELD 2026-12-29 + DOC kling-4-0-manual L116/L47/§6.9, hard rule, zero-cost check]**: multi-character identity anchoring exists ONLY in `omni_ref_video` (全能参考; image_1..N bound as 图片1..N in the prompt) and Elements. `image_to_video` is a **single-subject first-frame animation** command: `first_image` becomes the literal pixel-exact frame 0 of the video (a character portrait passed there = a frozen portrait as your opening shot), and `keyframe_1..10` are **temporal** frames the video passes through (manual §6.9: 「关键帧用于定义时间线上的画面节点」; L47: 「关键帧独立入口不支持另传参考素材」) — they are NOT identity references and anchor nothing. This is not just our field finding — the manual states it outright (L116): 「如果除了关键帧，还需要输入动作参考视频、主体或音色，应使用 /omni-video/kling-4.0 接口……**不能向专用图生接口直接添加这些参考类型**」.
Field hit: the 29s/720p demo (290 灵感值) wired the VP portrait into `first_image` + the other four portraits into `keyframe_1..4` → portrait-frozen opening + four unanchored faces drifting. Pre-submission check: read the CLI log's `提交 inputs` line — a multi-character run must list the portraits under a reference-images argument (omni_ref_video), never under `first_image`/`keyframe_*`.

**The 4.0 fix — three identity layers, enabled by availability（三层按可用性启用：CLI-only 项目第 3 层不可用——Elements 需 Open-Platform API key；有 key 的项目三层全开）**:
1. **Reference images** (image_1..image_5 = one frontal定妆照 per character), bound in prompt per person: `图片1=VP：金色长卷发、方框眼镜、锁子甲红披风。保持图片1相同的面容、发型与服装。` — one binding sentence per character, repeated per act.
2. **Per-beat identity anchors**: at every timestamped beat, name the speaker + re-anchor: `17–24秒：图片4（生产总监，保持相同面容发型服装）起立汇报…`
3. **(Optional, strongest) Elements**: register each character once via the Open-Platform API (`/v1/general/advanced-custom-elements`, image_refer: frontal + 1–3 different-angle refs), then bind `<<<id>>>` + `elements` param. Requires an API key [DOC — 已按人工整理版核对，原始抓取件待复核]. Skip for CLI-only projects; reference images already carry most of the benefit [UNVERIFIED — comparative anchoring strength never measured].

**Camera doctrine [FIELD on 4.5]**: keep ALL characters continuously in frame (pixel evidence stays alive); side-of-table 90° base camera; nobody turns their back to camera, exits frame, or is occluded >1s; keep head turns <45°; stagger simultaneous actions (identical simultaneous actions spawn duplicate people [DOC case + FIELD]). Speaker shots = medium, not extreme close-up (480p/720p small faces turn waxy) [EXT — third-party community write-up (dev.to), not official]. Wide shots are allowed — drift visibility in wide shots is low [FIELD on 4.5; UNVERIFIED on 4.0 — 宽景漂移不明显系 4.5 实测体感，4.0 上未验证]; do not sacrifice camera language to hide faces (that was a rejected blunt-instrument idea).

## 3. Output copyright filter doctrine (platform-neutral principles)

> Empirical trigger-word details and loss records for this doctrine are kept OUT of the public repo since v0.9.1 (2026-12-29 拍板) — see `docs/private-notes-ip-probes.md` (untracked). Empirical basis: one 4.5 Preview field cycle; behavior on 4.0 [UNVERIFIED on 4.0].

- The scan runs on the **finished output**, after generation completes — a flagged run is still charged in full [FIELD on 4.5].
- It is **probabilistic per output**: near-identical content passed once and failed once within the same cycle [FIELD on 4.5].
- **Doctrine (platform-neutral)**: (a) never put the most famous trademarked declaration lines — especially Latin-script originals — into the prompt; prefer original characters and localized-language (Chinese) phrasing; (b) probe every new high-risk line with the shortest cheap task before any long generation (§1 iron rule; a 3s probe ≈ 30 灵感值 on 4.0 720p, 12 灵感值 on 4.5 480p); (c) budget for the lottery: a failed output costs full credits; (d) always file `kling feedback` (category CONTENT_POLICY_AMBIGUITY) on lost runs — free, creates an audit trail, may trigger refunds (blocked-at-submission tasks are uncharged and possibly refundable per platform behavior [FIELD anecdote, pending confirmation]).

## 4. The pipeline (12 stages + Step 6b, 4 gates — adapted from kling45-workflow)

Gates: **A** script review (Step 2) → **B** reference/first-frame review (Step 5) → **D** film QC (Step 7 — the QC step IS Gate D; repaired segments re-pass it) → **C** final review (Step 12). Gate D `--human-approved` semantics: only the user, after watching the actual deliverable, may approve; the agent never self-grants.

**Flash branches — where the 12 steps diverge on kling-video-v4_0_flash** [DOC §5.1 + endpoint doc /omni-video/kling-4.0-flash]: the skeleton (identity anchoring via refer_image 图片N/@id + Elements — Flash has its own full 主体管理 endpoint group, omni contents types identical to 4.0) is the same; the deltas are:
**F1 (Step 5)**: tail frame and middle keyframes unsupported [DOC §5.1]; `first_frame` IS a valid contents type on the Flash omni endpoint [DOC] — treat first-frame-only anchoring on Flash as [UNVERIFIED] until probed; until then open via prompt section 4.
**F2 (Steps 6/12)**: duration cap 20s for generation and segment chaining [DOC endpoint duration 3–20]; resolution locked 720p, no HDR/4K [DOC]; prompt caps: ≤11,000 non-EN chars / 26,000 EN chars [DOC] — same caliber as 4.0 omni (§5).
**F3 (Step 10)**: no voice surface at all — no voice management endpoint group, no voice contents type, 音色克隆 and 主体绑定音色 both unsupported [DOC §5.1]; multi-character dialogue falls back to prompt voice description only. **This is the weakest link for dialogue films on Flash** — a primary routing criterion, see §0 table.
**F4 (Step 8)**: video-edit drift repair only 3–20s clips — a >20s drifted segment is unrepairable on Flash.
**F5 (unverified on Flash)**: output copyright lottery rate, membership credit rate (API ¥0.6/s is [DOC]; 灵感值 exchange not yet probed), first-frame-only anchoring (see 1).

1. **Project setup**: region check (`kling who_am_i` — klingai.com vs kling.ai never mix); budget cap; user approval. The **price probe does NOT run here** — it executes at Step 6 entry, after Gate B, once refs and the shot plan are final (§1 iron rule).
2. **Script**: co-developed with user; compile literary script + prop/costume timeline + dialogue-action order table (templates inherited from kling45-workflow). Speech budget: native dialogue ≈4.4 chars/s Chinese [FIELD on 4.5]; if it doesn't fit, shorten the line. **Gate A: user reviews line by line.**
3. **Art bible & references**: one frontal定妆照 per character (front-facing, no side views needed — frontal refs carried identity fine [FIELD on 4.5; UNVERIFIED on 4.0]); write the per-character identity binding block; seating/spatial map (who faces whom across the table — enables side-profile two-shots); world-constant block (room, lighting, palette).
4. **Storyboard**: timestamped beats in the official seven-section format (see §5); each beat = one primary action + one identity anchor + camera start/settle. **CLI 路径的分段边界 = 硬切**：分镜阶段就把每个切点定在分段边界上（CLI omni_ref_video 无首/尾帧槽位，段间无法抽帧接力——见 Step 12；尾帧抽帧接力仅适用 API 路径）。Tools: `storyboard_svg.py` (reused from kling45-workflow).
5. **Inputs & frames**: reference images uploaded via CLI auto-upload; first frame optional (omit it in Omni-Ref mode unless you need a pinned opening composition — omitting avoids aspect-ratio inheritance accidents [FIELD on 4.5: a 1:1 first-frame board silently forced 640×640 output; the source is the first frame, not the per-character reference images]); tail frame: recommend pinning an end-state anchor for the 30s single-take case (drift-reduction benefit [UNVERIFIED]). **Tail-frame wiring [MEAS 12-29 + DOC omni-api]**: CLI omni_ref_video has NO first/tail-frame slot — multi-character + tail frame can only go through the API omni endpoint (contents: last_frame + all refer_image; image-type ordering first_frame first / last_frame last [DOC omni-api L136]); mixing semantics [UNVERIFIED — probe before relying]. **Gate B: user reviews refs/frames.**
6. **Generation** — **price probe first** (this is where §1's iron rule executes): shortest task (3s) on the exact model/resolution/ref-count, read `creditsConsumed`, compute the full budget, then submit. Explicit `--resolution 720p --duration N --aspect_ratio 16:9` (never rely on defaults); prompt = official seven-section format + per-character identity locks + per-beat anchors + voice table + guard line; declare shot structure honestly (multi-shot with hard cuts is fine on 4.0 — prefer_multi_shots handles it [MEAS]).
6b. **Copyright settlement — 紧跟每次生成**: 每条成片落地即跑输出端版权检查（§3）——PASS → 进 QC；SENSITIVE 拒 → file feedback、记录损失，并在**重跑原样（全额计费）/ 按 §3 改写 / 弱化 IP 标记**三者中**与用户**共同决策，绝不单独拍板。**Path A / Path B 修复任务同样过输出扫描**——修复片是新输出，会重新触发抽签。
7. **QC — this step IS Gate D**: three layers — deterministic (duration/resolution via ffprobe), AI-vision sampled frames (1fps grid), **and a mandatory human full-watch** (sampled grids missed in-motion drift [FIELD]). Aspect check is part of deterministic QC [FIELD: square-output accident].
8. **Drift repair via video editing** (4.0 full-duration repairable; Flash only 3–20s — see F4): for a delivered-but-drifted clip, two documented paths:
   - **Path A — omni edit pass** [DOC manual L582 多角色替换示例 + L116 omni 接口明令]: prompt `编辑 @视频1，将视频中的人物分别替换为 @图片1/@图片2/…，保持原视频的动作、构图和镜头运动，其余保持不变` (base_video = the drifted clip + refer_image = 定妆照, via the omni endpoint — Rule 0 wiring applies here too). **Cost reality [DOC pricing-video L59-60]: a generation task carrying a 待编辑视频 bills at the input-video formula ×2 — 4.0 720p ¥0.6/s × output×2 = 6 积分/5s, i.e. 20% MORE than regenerating the same 5s clip fresh (5 积分). Editing is NOT automatically cheaper.** CLI 灵感值 cost [UNVERIFIED]. CLI 槽位：`--video=video_1..5`（按 CLI 实时声明 2026-12-29 `--help`）；CLI 侧 `video_1..5` 与 API 语义 base_video（待编辑视频）/ feature_video（特征参考视频）的对应关系 [UNVERIFIED]。修复任务同样过输出版权扫描（Step 6b）。
   - **Path B — dedicated multimodal editing endpoint** `POST /v1/videos/multi-elements` [DOC multi-elements API, fetched 2026-12-29; pricing row 多模态视频编辑 = 3积分/5s@720p · 5积分/5s@1080p, billed per 5s of output]: genuinely cheaper than fresh 720p (−40%), but constrained — 5s/10s output only (input video must be 2–5s or 7–10s), `edit_mode` addition/swap/removal with only 1–2 images per task, prompt ≤2500 chars in `<<<video_1>>>`/`<<<image_1>>>` syntax, requires init-selection + selection-marking round-trips. Viability for a 5-character identity repair [UNVERIFIED — the 1-image swap cap makes full multi-character repair doubtful; probe before relying].
   **Designated repair for "identity drifted but motion/blocking is good"** — the exact failure of our first 4.5 demo. **A repaired segment must re-pass Gate D in full (deterministic checks + sampled frames + human full-watch of the repaired clip) before it enters assembly.** [DOC capability; FIELD result pending — validate on first use.]
9. *(槽位保留防重编号——内容已挪 Step 6b，见 `docs/release.md` 版本规则：重编号步骤 → 次版本号 +0.1)* Copyright settlement 现于每次生成后立即执行（Step 6b），Path A/B 修复输出同样覆盖。
10. **Sound**: native dialogue first (lip-sync included); voice_ids via Open-Platform API for fixed per-character voices [DOC] (CLI-only projects: voice description text + accept native rendering; TTS re-record per disliked line via MiniMax as fallback). Audio drift three tiers: ≤0.5s pass / 0.5–1.2s soft-fix (tempo ≤1.30× [FIELD on 4.5] → tail freeze → shorten line) / >1.2s back to storyboard.
11. **Post**: titles/subtitles overlaid in post (`title_overlay.py`, `assemble_final.py` reused from kling45-workflow); 4.0 can also render proper on-screen text [DOC case 8] — prefer post overlay for control, reserve in-generation text for diegetic signs (see the GUARD LINE "no text" priority note in §5).
12. **Assembly**: chain segments ≤30s (4.0 limit). **CLI 路径：分段边界 = 硬切**——CLI omni_ref_video 无尾帧槽位（无可抽的尾帧）也无首帧槽位（无可钉的接力首帧），段间连续性靠分镜设计（Step 4 已把切点定在分段边界），不靠抽帧接力；每段重新绑定 image_1..N。**尾帧抽帧接力仅适用 API 路径**：API 侧 first_frame = 上一段末帧 + ALL refer_image 重新附上（identity references never carry over by themselves）。Concat 前归一化几何（1px mismatch breaks concat）；Flash chaining [UNVERIFIED]. Walking image_to_video for a continuation drops every identity reference (Rule 0). Final QC; **Gate C: final review**.

### Canonical commands (omni_ref_video CLI [MEAS 12-29] + API omni contents [DOC omni-api])

**[MEAS-parse only] —— 本节 CLI 模板仅验证「参数可解析」**（发布包 `parseFlags` 源码复跑 / 假 `kling` argv 分词 / 虚模型名活体探针，2026-12-29 三件套）；服务端是否接受 `--hdr none` / `--imageCount` / `--keepOriginalSound` / elements JSON **未实提交验证**——服务端接受度列入 10s 验收门检查项（见下「v1.0 acceptance gate」）。

**模板 A（默认）—— 仅参考图**：`kling omni_ref_video` @ kling-video-v4_0（no first_image / tail_image / keyframe slot exists）：

    kling omni_ref_video --model kling-video-v4_0 \
      --prompt "<七段式提示词：人物用 图片1..图片N 绑定身份>" \
      --duration 10 --resolution 720p --aspect_ratio 16:9 --hdr none \
      --imageCount 1 --prefer_multi_shots true --enable_audio true --keepOriginalSound false \
      --image ./vp.png --image ./dev1.png --image ./dev2.png --image ./qa.png --image ./hr.png
    # 槽位（CLI 实时声明 2026-12-29）：--image 按序填 image_1..image_10；--video=video_1..5；--audio=audio_1..3。
    # imageCount = 每次请求产出的视频条数（可选值 1–4，默认 1），不是定妆照张数；生成参数名以 --help 实时声明为准。

**模板 B —— 带 Elements**：**[UNVERIFIED — 依赖 API/CLI 账号 ID 互通（element_id 在一侧创建、另一侧可用），见 §4 Open probes]**

    kling omni_ref_video --model kling-video-v4_0 \
      --prompt "<七段式提示词：参考图用 图片1..图片N 绑定身份，Elements 主体在 prompt 内以 <<<id>>> 绑定>" \
      --elements '[{"id":"…","bindName":"…","type":"image"}]' \
      --duration 10 --resolution 720p --aspect_ratio 16:9 --hdr none \
      --imageCount 1 --prefer_multi_shots true --enable_audio true --keepOriginalSound false \
      --image ./vp.png --image ./dev1.png --image ./dev2.png --image ./qa.png --image ./hr.png

**Pre-submission inputs-log check (Rule 0, zero-cost)** — the `提交 inputs` line must list every portrait under `image_N`:

- ✅ 正确形态（**格式为推断样例，待首跑后以真实日志替换**）：`提交 inputs: image_1=vp.png, image_2=dev1.png, image_3=dev2.png, image_4=qa.png, image_5=hr.png`
- ❌ 事故形态（2026-12-29，290 灵感值）：`提交 inputs: first_image=vp.png, keyframe_1=dev1.png, …`

**API omni — `POST /omni-video/kling-4.0` contents sample** ([DOC kling-4-0-omni-api L37/L113/L136]; 图片 ≤10，图+视频+主体+音色 ≤15)：

> **API 路径仅供参考；v1.0 验收只覆盖 CLI + 参考图路径**（API / 尾帧接力 / Elements / voice 维持 [UNVERIFIED]）。
> **端点**：`https://api-beijing.klingai.com/omni-video/kling-4.0` 为官方真实路径（快照 omni-api L234 curl 示例原文；外部评审曾误判其为占位示例，对照快照复核后保留）。
> **轮询**：`GET /tasks?task_ids=<id>[,<id>…]`（快照 omni-api L400/L419-427；task_ids 与 external_task_ids 二选一、不可同传，逗号分隔批量）。
> **鉴权**：`Authorization: Bearer ${KLING_API_KEY}`（快照 omni-api L22/L235）。
> **参考图托管**：图片素材 `url` 必填，支持 url 或 base64（快照 omni-api L126）；url 须公网可访问——走 Open-Platform file_upload 接口或自备托管。
> **计费**：走 Open-Platform 积分账户（¥1 = 1 积分，§1 路径 1），与 CLI 会员灵感值**不同池**，不可混算。
> **voice 与说话人绑定**：contents 的 `voice` 对象 = `{type, voice_id, id}`（快照 omni-api L95-96，与 `element` = `{type, element_id, id}` 同构）——`id` 是 prompt 内 `@` 引用的素材位；一个 voice 对象对应一位说话人，在各时间戳台词处用 `@<voice id>` 指明「这句由谁说」。

    {
      "model_name": "kling-video-v4_0",
      "contents": [
        {"type": "prompt", "text": "… @image_1（VP）保持相同面容发型服装 …"},
        {"type": "refer_image", "id": "image_1", "url": "https://…/vp.png"},
        {"type": "refer_image", "id": "image_2", "url": "https://…/dev1.png"},
        {"type": "last_frame", "id": "last_1", "url": "https://…/end_state.png"},
        {"type": "voice", "voice_id": "<音色定制接口返回或系统预置>"}
      ],
      "settings": {"resolution": "720p", "duration": "10", "aspect_ratio": "16:9"}
    }

Ordering & mixing rules [DOC L133-136, L181-185]: 多张 middle_frame/refer_image 必须带 `id`；图片类素材同传时 first_frame 必须第一张、last_frame 最后一张，并建议 prompt 内以 `@id` 引用；音色至多 3 个；`settings.audio: original`（保留输入视频原声）时**不可同时引用音色参考**，且必须至少传一段 base_video/feature_video。

**引用语法对照表**（同一素材，四种写法按端点/调用方式归位）:

| 写法 | 端点 / 调用方式 | 证据 |
|---|---|---|
| `图片1..图片10`（prompt 内） | CLI omni_ref_video：inputs 的 image_1..N 自动绑定为 图片N | [MEAS 12-29] |
| `@image_1`（自定义素材 id） | API omni：contents 素材对象设 `id` 后 prompt 引用 | [DOC omni-api L113] |
| `@图片1` / `@视频1` | 手册全能参考/视频编辑示例的 prompt 写法（API omni 面） | [DOC manual L434/L582] |
| `<<<id>>>` | Elements 主体复用（`elements` 参数 + prompt）；多模态编辑端点同用 `<<<video_1>>>/<<<image_1>>>` | [MEAS + DOC multi-elements] |

### v1.0 acceptance gate（两步主跑，通过标准事先写死；范围 = 仅 CLI + 参考图路径）

**范围**：v1.0 验收只覆盖 CLI + 参考图路径（模板 A）；API / 尾帧接力 / Elements / voice 全部维持 [UNVERIFIED]，不在本门范围内。

**测试剧本**：prompt 原文在提交前预先存档（任务卡附件或私有归档）；剧本必含压力拍——**起立、走动、转头、短暂遮挡**各至少一处。

1. **10s wiring validation**: one correctly-wired `omni_ref_video` multi-character run (5 characters, 10s, ≈100 灵感值, 模板 A). Pass = all of: submitted `inputs` lists every portrait under image_1..N (no first_image/keyframe_*); output contains exactly the declared cast; **服务端全参数接受**（提交成功且无参数告警——覆盖 `--hdr none` / `--imageCount` / `--keepOriginalSound` 可解析性之外的服务端接受度，见 Canonical 节 [MEAS-parse only] 头注）。
2. **30s drift validation**: one 30s single-take run, same cast, 以 `--imageCount 2` 一次产出两条——**两条都过才算过，一过一拒 = 不过**。

**评分**：每角色对照定妆照**并排**打分 1–5；每人每个时间点（开头 / 中段 / 结尾）**≥4** 才算过。

**评审**：用户本人 + 1 名未参与制作者**独立打分，取低者**为准。

**检查项（每条样本全过）**：① 人数零重复（声明阵容 = 画面人数，无第六人）；② 无定格肖像开头；③ 台词-说话人-口型三者对应；④ ffprobe 断言分辨率与画幅（720p / 16:9）；⑤ 服务端全参数接受（提交成功且无参数告警）。

**内容**：验收片零 IP 元素（原创角色 + 中文本地化措辞，§3 原则）。

**停止规则**：任一步失败 → `kling feedback`，记录损失，修复接线/prompt 后回到探针规模重验；每步主跑限重跑 **1 次**；总预算上限 **730 灵感值**（3s 探针 30 + 10s 主跑 100 + 30s×2 主跑 600；前提 = 5 张参考图单价与 2 张实测相同（3s 探针实测 30 灵感值），由首个探针确认，不符则停下重算报批）——超限停下报批，不自行加注。

**Open probes before v1.0**: Flash 灵感值 exchange rate; Flash first_frame-only anchoring; API omni last_frame/middle_frame + refer_image mixing semantics; API/CLI account ID interoperability (element_id / voice_id created on one side usable from the other) [UNVERIFIED]; multimodal-edit endpoint viability for multi-character repair (Path B); 4.0 output copyright-lottery rate.

## 5. Prompt architecture (official seven-section format [DOC cases 1, 6.3, 6.6] + our field additions)

```
1. SCENE CONTEXT — hard counts ("EXACTLY 5 PEOPLE — NO DUPLICATES, NO SIXTH PERSON"), duration, shot count, genre, realism lock (photoreal live-action; no cartoon/CG/game look).
2. ACTIVE REFERENCES — 图片1..图片5 duty statements, one per character, each ending with a 100%-match preservation clause.
3. LOCATION MAP — room layout, seat positions, camera side, travel axis; background text/boards declared blank and unreadable.
4. FIRST FRAME AND SPATIAL BLOCKING — opening composition and where every character is at t=0.
5. FORMAT MODE — shot list with hard cuts (or declared single take), each shot's time range, one primary action per beat.
6. OPTICS — lens/FOV per shot, depth of field.
7. CAMERA — camera start and settle per shot, handheld behavior, light direction.
+ DIALOGUE — timestamped, speaker-bound, `say exactly` quoted, per-speaker voice line, rhythm rules (one speaker at a time; nothing in mouth).
+ GUARD LINE — "No cuts beyond the declared shots, no extra people, no wardrobe changes, no subtitles, no overlays, no text, no sixth person."
+ IDENTITY RE-ANCHORS — inside every beat: speaker named by reference position + "保持相同面容发型服装".
```

**GUARD LINE "no text" priority**: the guard clause bans in-generation text by default. If a beat genuinely needs a diegetic sign (Step 11), remove "no text" from that generation's guard line AND declare the sign's content in section 3 (LOCATION MAP) — the scene-specific declaration overrides the default clause; never leave "no text" in the guard line while demanding on-screen text in the same prompt.

**Official extension sections [DOC case 9②, the flagship full prompt]** — the seven sections are the skeleton; the official full example extends them with: `ACTION TIMING`（逐拍动作+硬切时间点）, `PHYSICS`（重量/形状保持/接触合法性）, `LIGHTING`（分段光向与回归）, `AUDIO`（环境底+分段音效+无音乐声明）, `CHARACTER ACTING`（单主体一致性+动作节奏）, `STYLE`（质感/颗粒/调色+端点帧保真）, `QUALITY`（手部/几何/阴影一致性+负面清单）, `POSITIVE CONSTRAINTS`（正向硬约束逐条）. Use the extension sections when the shot involves physical object interaction, editorial time jumps, or endpoint-frame fidelity; skip freely on simple beats.

**Prompt length caps [DOC kling-4-0-omni-api L102]**: 4.0 omni shares the Flash caliber — pure EN ≤26,000 chars; pure non-EN ≤11,000 chars; mixed input must satisfy EN÷26,000 + non-EN÷11,000 ≤ 1. Five-character budget guidance: seven-section skeleton ≈1.5–2k non-EN chars; identity binding ≈100 chars per character, repeated per act; per-beat re-anchors ≈40 chars each; dialogue ≈4.4 chars/s × total speech seconds [FIELD on 4.5]. Keep the assembled prompt under ~9,000 non-EN chars (≈82% of the cap) and count before submit — if over, shorten dialogue lines first; never drop identity re-anchors.

**Keyframe anchor 写法 [DOC case 9]** — three official templates, with endpoint mapping:
1. 首帧：`@图片1 作为首帧，[后续发生什么]` — when combined with a motion-reference video, goes through **omni** endpoint (`/omni-video/kling-4.0`, contents: first_frame + feature_video) — consistent with Rule 0: dedicated image-to-video is for first-frame-only jobs;
2. 首尾帧：`@图片1 作为首帧，@图片2 作为尾帧，生成中间的[过程]` — **only when the task carries NO reference material** may this go through the dedicated image-to-video endpoint (contents: first_frame + last_frame; suited to 过程展示/工艺/前后对比). The moment character/subject references are needed in the same task, it MUST go through omni (contents: first_frame + last_frame + refer_image; ordering: first_frame first / last_frame last [DOC omni-api L136]) — mixing semantics [UNVERIFIED, probe before relying]; walking image_to_video with references re-commits the Rule 0 accident;
3. 尾帧：`@图片1 作为尾帧，[前面发生什么]` — reverse anchor (e.g. live action freezing into a painting).

Style note [DOC case 7]: prefer positive description + explicit negative exclusion for style swaps.

### 5.1 Community-verified prompting doctrine [EXT 2026-12-29 — external practitioner experience, not yet field-verified on our runs; re-validate before relying]

Cross-model comparison of practitioner playbooks (Molyin / fal.ai / lumalabs / turnaroundsheet / pixo / flyaigh 4.0 hands-ons; kovapi / pika / recraft / orcarouter / haowenji / awesome-kling-4.5 4.5 hands-ons). What transfers, what doesn't:

**4.0 (multi-reference) casting rules [EXT, convergent across ≥4 independent sources]**:
1. **Never cast two characters from one group photo** — faces/outfits blend. One clean solo frontal image per character; 2 refs/character (frontal + side) is the common upgrade for stability.
2. **Words describe color and motion; pictures pin shape** (Michael Aubry's rule): put identity geometry in images, put colors/actions/timing in text.
3. **Lock left/right screen positions in the prompt and explicitly forbid swapping** ("Keep the two characters distinct; do not mix their features", "谁站哪边、谁看谁、什么不能互换").
4. **Repeat each character's anchor sentence at every shot cut** — converges with our per-beat identity re-anchors (§5 +DIALOGUE section).
5. **State which asset wins on overlap** ("当两个素材有重叠——产品图和场景图里都有同一张桌子——指定哪一张说了算").

**Prompt-order and phrasing rules [EXT + DOC]**:
6. **[EXT 第三方社区写法，非官方格式]** Community section order: `SUBJECT → ENVIRONMENT → ACTION → CAMERA → VISUAL DETAILS → AUDIO`; one primary idea per shot; **one camera move per shot**; name the shot size. ⚠️ 官方结构与此不同，勿把上面 6 段命名当官方规定：官方 §8.1 是一句话写法（主体/场景/动作/情绪 + 镜头/时序/声音/保留条件，manual L1026）；§8.2 是四段结构（【素材职责】【整体设定】【分段事件】【声音】，manual L1028–1052，§8.2 全文至 §8.3 前）。
7. **Describe evidence, not adjectives** — replace 电影感/高级感/cinematic with concrete lighting/material/composition; the official manual's FAQ (manual L1163–1165「生成结果与预期不符时如何调整」) checks this second: first verify each asset declares its duty, then replace abstract words like 高级感/电影感 with concrete descriptions.
8. **Minimize negative instructions** [DOC 手册 §8.1「减少抽象词汇和泛化的否定表述…减少模型的猜测」manual L1017 / §8.7「不要将否定词扩展为与任务无关的长清单」manual L1096 / prompt-guide「指定风格时，采用正向描述加负向排除的写法效果更稳定」prompt-guide-full L717（§7 视频风格编辑，风格替换场景，非通用否定句建议）；官方仅给实践建议，「否定句提高错误概率」的因果机制系社区经验，非官方表述] — ⚠️ tension with our GUARD LINE: our field runs (v0.9.x era) passed with a long negative guard line, so keep it but treat brevity as an open optimization: prefer positive phrasing ("keep exactly five people seated as listed") over a wall of 不要.
9. 4.0 prompt budget **≤8000 tokens** [DOC] — tokens ≠ Chinese chars; with §5 extension sections + per-beat anchors + dialogue a 5-character script can approach this; trim VISUAL DETAILS first.

**4.5 techniques that do NOT transfer to 4.0 [EXT]**: camera-route-through-space writing (doorframe/corridor landmarks, 起点高度/途经开口/相对方位/速度升降/终点落幅), timed-beats-summing-to-duration, timing buffers (model runs ~1s early — leave 1–2s between key events), costume-change shot splitting. These belong to kling45-workflow; importing the single-take camera-route style into a 4.0 multi-shot shot list is a category error.

**Cross-model one-line doctrine**: 4.0 = 图片锁形状、文字管颜色动作（多人身份靠参考图）；4.5 = 首帧锚身份、文字管整条运镜路线（单人长镜头靠分时节拍+空间地标）。

## 6. Templates (inherited from kling45-workflow, unchanged)

- `templates/prop-timeline-template.md` — prop/costume state table, compiled before storyboarding.
- `templates/dialogue-action-template.md` — dialogue-action order table.
- Identity binding block (new, 4.0-specific): one line per character, kept verbatim across every generation of the project.

## 7. Tools

Tool dependency: clone the sibling repo first — `git clone <kling45-workflow>` (or copy its `tools/` subtree); **version requirement v1.2.0+** (carries the 2026-12-29 DOC>MEAS corrections). Reused while that repo exists at `~/Projects/kling45-workflow`: `tools/storyboard_svg.py`, `tools/video_qc.py` (extend deterministic checks with an aspect-ratio assert), `tools/segment_chain.py` (segment chaining), `tools/assemble_final.py`, `tools/title_overlay.py`. Honest status: `tools/credit_probe.py` (price probe wrapper parsing creditsConsumed) and `tools/identity_binding.py` (identity-lock block from a character manifest) are named v1.0 build items and **do not exist yet anywhere** — until built, run probes by parsing raw CLI/API output by hand.

## 8. Pitfalls (all field-hit unless noted)

- First-frame board aspect silently sets output aspect (the 640×640 accident came from the **first-frame** board — adaptive's inheritance chain does not include per-character reference images [DOC manual L67]) → always pass explicit `--aspect_ratio 16:9` on 4.0 [FIELD on 4.5].
- Composed first frames via image models cross character features (glasses/hair migrated between two women; one character duplicated) → prefer real photos as per-character references on 4.0; if you must compose, bind per-image identity with explicit "禁止交叉混淆" and verify counts [FIELD×2 failures on 4.5].
- Sampled-frame QC (1fps grid) cannot see in-motion identity drift; the user's full watch is the only reliable gate for drift [FIELD].
- Prompt-level IP-name scrubbing alone (renaming trademarked character names) did NOT dodge the output copyright scan in our probe cycle — treat the visuals as the trigger surface; don't waste credits on rewording-only retries [FIELD on 4.5; probe details in private notes, kept out of the public repo].
- Famous trademarked declaration lines in Latin script are hard triggers; localized-language phrasing passed within the same probe cycle [FIELD on 4.5; exact trigger words in private notes]. Treat every such line as guilty until probed (§3); re-probe per line on 4.0 [UNVERIFIED on 4.0].
- 480p output (4.5) makes faces waxy and amplifies drift visibility at upscale; 4.0 720p carries 2.25× the face pixels (resolution arithmetic, not a measured generation).
- Kling region split (klingai.com vs kling.ai): verify via `kling who_am_i` before any spend [DOC].
- `image_to_video` keyframes look like identity slots but are temporal frames — portraits wired into `first_image`/`keyframe_*` anchor nothing (frozen-portrait opening + free-floating faces) → multi-character runs go through `omni_ref_video` only; verify the submitted `inputs` list before paying [FIELD, 290 灵感值 lost 2026-12-29].

## 9. Sources

> **v0.9.1 起快照不入库**（版权考量，2026-12-29 拍板）：`docs/official-snapshots/` 本地保留、git 不追踪；重抓脚本 `docs/official-snapshots/fetch.sh` 与文件一一对应，抓取日期 2026-12-28/29。以下引用一律「本地路径 + 官方 URL」双写。

> **行号引用锚点化说明**：全文对快照的 `L<行号>` 引用按**本仓本地落盘件**核对；第三方复现请以「**章节标题 + ≤20 字锚点短句**」定位（正文引文均已给出原文短句），行号仅作本仓参考——快照重抓或上游改版可能使行号位移，锚点短句不受影响。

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
| kling-multi-elements-edit-api.md | /api/video/multi-elements (+ /create-multi-elements) | §4 Step 8 Path B（fetched 2026-12-29；本地 vs 重抓差异：本地头注释 6 行含 fetched/source 注记 vs 重抓 3 行、BOM 位置差 2 处、本地图片处为 [IMAGE] 占位 vs 重抓 base64 实数据——内容等价） |
| llms-index.md | /llms.txt | 全站文档索引（本地落盘为 CRLF 行尾、线上为 LF；去 BOM + 行尾归一后内容与线上逐字节等价，差异纯为行尾——行号/条目引用不受影响） |

**快照完整性清单**（13 份 = v0.9.1 撤库存量 12 份 + v0.9.4 补抓 1 份；只公开哈希与字节数，快照本体不入库；重抓后以本表核对完整性，重抓日期见各文件本地 mtime）：

| snapshot | bytes | sha256 | 抓取日期 |
|---|---|---|---|
| kling-4-0-manual.md | 82883 | 30e24d7924bf3194ed13d7c2f00b8fd44d984c9bb7015928a3d161132fb16044 | 2026-12-29（v0.9.3 全量重抓） |
| kling-4-0-prompt-guide-full.md | 116653 | 45c1fcfbeab48577906f71a8ea9c1b218ddea3dc97f8955aa72f16b8a622d6a2 | 2026-12-28/29 |
| kling-4-0-prompt-guide-part1.md | 37343 | d7640ab7e1cd598faff4789cacebc469dc8b6843d42f67ec1f9056c164b7f97b | 2026-12-28/29（截断件，不可复现） |
| kling-4-0-omni-api.md | 56206 | 0e6d14e1ac8fb699f28fcf689fe80d0233a71ecc0f454593a0782db5a07eb47e | 2026-12-28/29 |
| kling-4-0-flash-omni-api.md | 52280 | fffc13f4a8607c3158da9d49f6a80bc1c3729c8e37fbc380036e8c70d3ae41d8 | 2026-12-28/29 |
| kling-4-0-elements-api.md | 27846 | a6fc7ddaf90e737657e46bd2371294d30bf4c39950ec0e0ef6c58499e1036b1d | 2026-12-28/29（人工整理版） |
| kling-4-0-voice-customization.md | 19526 | d1f1eb7b8be0667cc1dfea08b57dc87749e32cf1531c736b04c199611e789b93 | 2026-12-29（v0.9.4 补抓） |
| kling-4-5-preview-text-to-video.md | 30314 | 62ed56df5100698fb73ec98e3bbf21ee08d7b659135e378c1d1469cd70f314ce | 2026-12-28/29 |
| kling-4-5-preview-image-to-video.md | 42506 | bd017cb62a8279d4d360cf5b3f6d405ab7d62407499f42b8b37d29d74088606f | 2026-12-28/29 |
| kling-4-5-preview-draft-to-video.md | 28305 | 37228ead866b6554ff07f81046d95c49c86172126f0eab83ccf955834dbd7004 | 2026-12-28/29 |
| kling-pricing-video.md | 7832 | f7bff0284872276cdfba4c884526985ed672b67f5a47ca5d207474807d0f0882 | 2026-12-28/29 |
| kling-multi-elements-edit-api.md | 46533 | 66ff8c19fdb6f5b9234c2854ecc379ae7fb3a5c364fe2b2c07a29b3bb272d2f9 | 2026-12-28/29（PART A+B 拼接） |
| llms-index.md | 49816 | c9b30a978823acc76a061886858192e525f89c837eade98b8a5234cae36e6b57 | 2026-12-28/29（本地 CRLF） |

- Measured: `kling who_am_i` (CLI 0.5.10) model/argument/inputs specs for image_to_video & omni_ref_video; price probe 3s@720p+2refs=30 灵感值.
- Field: 2026-12-28 5-character meeting-room project (4.5 Preview) — full-length single-take run passed with end-of-take identity drift; one output-stage copyright FAIL (full credit loss, logged); 16:9/1:1 sheet builds, seating/staging doctrine, copyright-lottery bisection probes. Loss/trigger details kept in private notes (untracked since v0.9.1).
- Related: kling45-workflow v1.2.0 (`~/Projects/kling45-workflow`) — pipeline methodology, QC tools, templates reused here.
