---
name: kling40-workflow
description: "Production workflow for Kling 4.0 / Kling 4.0 Flash photoreal short films with multi-character identity anchoring. Built on official docs (fetched 2026-12-28/29), CLI-measured parameters, and one field-test cycle. Draft — field validation in progress."
version: 0.9.3
license: MIT
compatibility: Claude Code / Codex / Cursor / Gemini CLI / Hermes Agent / any skill-capable agent
---

# kling40-workflow · Kling 4.0 Multi-Character Real-Person Film Pipeline (Draft)

A production workflow for **photoreal, multi-character dialogue films** on **Kling 4.0 / Kling 4.0 Flash**, with per-character identity anchoring (the drift killer), explicit aspect-ratio control, native multi-voice dialogue, and a two-layer quality doctrine. Companion to `kling45-workflow` (same author; 4.5 Preview long-take pipeline). This draft must pass field validation before v1.0.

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

**Choose 4.0 when**: 2+ recurring characters (identity anchoring is architectural, not hope-based), you need explicit 16:9, you want 720p+ in one pass, or you may need post-hoc character repair.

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

**The 4.0 fix — three identity layers, use all three**:
1. **Reference images** (image_1..image_5 = one frontal定妆照 per character), bound in prompt per person: `图片1=VP：金色长卷发、方框眼镜、锁子甲红披风。保持图片1相同的面容、发型与服装。` — one binding sentence per character, repeated per act.
2. **Per-beat identity anchors**: at every timestamped beat, name the speaker + re-anchor: `17–24秒：图片4（生产总监，保持相同面容发型服装）起立汇报…`
3. **(Optional, strongest) Elements**: register each character once via the Open-Platform API (`/v1/general/advanced-custom-elements`, image_refer: frontal + 1–3 different-angle refs), then bind `<<<id>>>` + `elements` param. Requires an API key [DOC]. Skip for CLI-only projects; reference images already carry most of the benefit [UNVERIFIED — comparative anchoring strength never measured].

**Camera doctrine [FIELD]**: keep ALL characters continuously in frame (pixel evidence stays alive); side-of-table 90° base camera; nobody turns their back to camera, exits frame, or is occluded >1s; keep head turns <45°; stagger simultaneous actions (identical simultaneous actions spawn duplicate people [DOC case + FIELD]). Speaker shots = medium, not extreme close-up (480p/720p small faces turn waxy) [EXT — third-party community write-up (dev.to), not official]. Wide shots are allowed — drift visibility in wide shots is low; do not sacrifice camera language to hide faces (that was a rejected blunt-instrument idea).

## 3. Output copyright filter doctrine (platform-neutral principles)

> Empirical trigger-word details and loss records for this doctrine are kept OUT of the public repo since v0.9.1 (2026-12-29 拍板) — see `docs/private-notes-ip-probes.md` (untracked). Empirical basis: one 4.5 Preview field cycle; behavior on 4.0 [UNVERIFIED on 4.0].

- The scan runs on the **finished output**, after generation completes — a flagged run is still charged in full [FIELD on 4.5].
- It is **probabilistic per output**: near-identical content passed once and failed once within the same cycle [FIELD on 4.5].
- **Doctrine (platform-neutral)**: (a) never put the most famous trademarked declaration lines — especially Latin-script originals — into the prompt; prefer original characters and localized-language (Chinese) phrasing; (b) probe every new high-risk line with the shortest cheap task before any long generation (§1 iron rule; a 3s probe ≈ 30 灵感值 on 4.0 720p, 12 灵感值 on 4.5 480p); (c) budget for the lottery: a failed output costs full credits; (d) always file `kling feedback` (category CONTENT_POLICY_AMBIGUITY) on lost runs — free, creates an audit trail, may trigger refunds (blocked-at-submission tasks are uncharged and possibly refundable per platform behavior [FIELD anecdote, pending confirmation]).

## 4. The pipeline (12 stages, 4 gates — adapted from kling45-workflow)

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
4. **Storyboard**: timestamped beats in the official seven-section format (see §5); each beat = one primary action + one identity anchor + camera start/settle. Tools: `storyboard_svg.py` (reused from kling45-workflow).
5. **Inputs & frames**: reference images uploaded via CLI auto-upload; first frame optional (omit it in Omni-Ref mode unless you need a pinned opening composition — omitting avoids aspect-ratio inheritance accidents [FIELD on 4.5: a 1:1 first-frame board silently forced 640×640 output; the source is the first frame, not the per-character reference images]); tail frame: recommend pinning an end-state anchor for the 30s single-take case (drift-reduction benefit [UNVERIFIED]). **Tail-frame wiring [MEAS 12-29 + DOC omni-api]**: CLI omni_ref_video has NO first/tail-frame slot — multi-character + tail frame can only go through the API omni endpoint (contents: last_frame + all refer_image; image-type ordering first_frame first / last_frame last [DOC omni-api L136]); mixing semantics [UNVERIFIED — probe before relying]. **Gate B: user reviews refs/frames.**
6. **Generation** — **price probe first** (this is where §1's iron rule executes): shortest task (3s) on the exact model/resolution/ref-count, read `creditsConsumed`, compute the full budget, then submit. Explicit `--resolution 720p --duration N --aspect_ratio 16:9` (never rely on defaults); prompt = official seven-section format + per-character identity locks + per-beat anchors + voice table + guard line; declare shot structure honestly (multi-shot with hard cuts is fine on 4.0 — prefer_multi_shots handles it [MEAS]).
7. **QC — this step IS Gate D**: three layers — deterministic (duration/resolution via ffprobe), AI-vision sampled frames (1fps grid), **and a mandatory human full-watch** (sampled grids missed in-motion drift [FIELD]). Aspect check is part of deterministic QC [FIELD: square-output accident].
8. **Drift repair via video editing** (4.0 full-duration repairable; Flash only 3–20s — see F4): for a delivered-but-drifted clip, two documented paths:
   - **Path A — omni edit pass** [DOC manual L582 多角色替换示例 + L116 omni 接口明令]: prompt `编辑 @视频1，将视频中的人物分别替换为 @图片1/@图片2/…，保持原视频的动作、构图和镜头运动，其余保持不变` (base_video = the drifted clip + refer_image = 定妆照, via the omni endpoint — Rule 0 wiring applies here too). **Cost reality [DOC pricing-video L59-60]: a generation task carrying a 待编辑视频 bills at the input-video formula ×2 — 4.0 720p ¥0.6/s × output×2 = 6 积分/5s, i.e. 20% MORE than regenerating the same 5s clip fresh (5 积分). Editing is NOT automatically cheaper.** CLI 灵感值 cost [UNVERIFIED].
   - **Path B — dedicated multimodal editing endpoint** `POST /v1/videos/multi-elements` [DOC multi-elements API, fetched 2026-12-29; pricing row 多模态视频编辑 = 3积分/5s@720p · 5积分/5s@1080p, billed per 5s of output]: genuinely cheaper than fresh 720p (−40%), but constrained — 5s/10s output only (input video must be 2–5s or 7–10s), `edit_mode` addition/swap/removal with only 1–2 images per task, prompt ≤2500 chars in `<<<video_1>>>`/`<<<image_1>>>` syntax, requires init-selection + selection-marking round-trips. Viability for a 5-character identity repair [UNVERIFIED — the 1-image swap cap makes full multi-character repair doubtful; probe before relying].
   **Designated repair for "identity drifted but motion/blocking is good"** — the exact failure of our first 4.5 demo. **A repaired segment must re-pass Gate D in full (deterministic checks + sampled frames + human full-watch of the repaired clip) before it enters assembly.** [DOC capability; FIELD result pending — validate on first use.]
9. **Copyright lottery accounting**: PASS → proceed; SENSITIVE fail → file feedback, log the loss, decide (re-roll unchanged at full cost / reword per §3 principles / soften IP markers) **with the user**, never solo.
10. **Sound**: native dialogue first (lip-sync included); voice_ids via Open-Platform API for fixed per-character voices [DOC] (CLI-only projects: voice description text + accept native rendering; TTS re-record per disliked line via MiniMax as fallback). Audio drift three tiers: ≤0.5s pass / 0.5–1.2s soft-fix (tempo ≤1.30× [FIELD on 4.5] → tail freeze → shorten line) / >1.2s back to storyboard.
11. **Post**: titles/subtitles overlaid in post (`title_overlay.py`, `assemble_final.py` reused from kling45-workflow); 4.0 can also render proper on-screen text [DOC case 8] — prefer post overlay for control, reserve in-generation text for diegetic signs (see the GUARD LINE "no text" priority note in §5).
12. **Assembly**: chain segments ≤30s (4.0 limit) via tail-frame extraction from clean versions; normalize geometry (1px mismatch breaks concat); **segment hand-off wiring — a continuation segment MUST go through omni**: API: first_frame = previous segment's final frame + ALL refer_image re-attached (identity references never carry over by themselves); CLI omni_ref_video has no first-frame slot [MEAS 12-29] — CLI chaining is pure-reference only (re-bind image_1..N, no pinned first frame); Flash chaining [UNVERIFIED]. Walking image_to_video for a continuation drops every identity reference (Rule 0). Final QC; **Gate C: final review**.

### Canonical commands (omni_ref_video CLI [MEAS 12-29] + API omni contents [DOC omni-api])

**CLI — `kling omni_ref_video` @ kling-video-v4_0, full measured parameter surface** (no first_image / tail_image / keyframe slot exists):

    kling omni_ref_video --model kling-video-v4_0 \
      --prompt "<七段式提示词：人物用 图片1..图片N 绑定身份>" \
      --elements '[{"id":"…","bindName":"…","type":"image"}]' \
      --duration 10 --aspect_ratio 16:9 --resolution 720p --hdr none \
      --imageCount 1 --prefer_multi_shots true --enable_audio true --keepOriginalSound false \
      --image ./vp.png --image ./dev1.png --image ./dev2.png --image ./qa.png --image ./hr.png
    # 槽位（CLI 实时声明 2026-12-29）：--image 按序填 image_1..image_10；--video=video_1..5；--audio=audio_1..3。
    # imageCount = 每次请求产出的视频条数（可选值 1–4，默认 1），不是定妆照张数；生成参数名以 --help 实时声明为准。

**Pre-submission inputs-log check (Rule 0, zero-cost)** — the `提交 inputs` line must list every portrait under `image_N`:

- ✅ 正确形态（示例）：`提交 inputs: image_1=vp.png, image_2=dev1.png, image_3=dev2.png, image_4=qa.png, image_5=hr.png`
- ❌ 事故形态（2026-12-29，290 灵感值）：`提交 inputs: first_image=vp.png, keyframe_1=dev1.png, …`

**API omni — `POST /omni-video/kling-4.0` contents sample** ([DOC kling-4-0-omni-api L37/L113/L136]; 图片 ≤10，图+视频+主体+音色 ≤15):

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

### v1.0 acceptance gate (two-step, pass criteria pre-registered)

1. **10s wiring validation**: one correctly-wired `omni_ref_video` multi-character run (5 characters, 10s, ≈100 灵感值). Pass = all of: submitted `inputs` lists every portrait under image_1..N (no first_image/keyframe_*); output contains exactly the declared cast (zero duplicate / zero sixth person); every character independently scored by a human watcher against its 定妆照 and passes.
2. **30s drift validation**: one 30s single-take run, same cast. Pass = zero duplicate person across the full human watch; every character's identity independently scored at start/middle/end and passes; no unanchored reappearance.
Stop rule: any fail → `kling feedback`, log the loss, fix wiring/prompt, re-probe at probe size before the next full run.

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

## 6. Templates (inherited from kling45-workflow, unchanged)

- `templates/prop-timeline-template.md` — prop/costume state table, compiled before storyboarding.
- `templates/dialogue-action-template.md` — dialogue-action order table.
- Identity binding block (new, 4.0-specific): one line per character, kept verbatim across every generation of the project.

## 7. Tools

Tool dependency: clone the sibling repo first — `git clone <kling45-workflow>` (or copy its `tools/` subtree); **version requirement v1.2.0+** (carries the 2026-12-29 DOC>MEAS corrections). Reused while that repo exists at `~/Projects/kling45-workflow`: `tools/storyboard_svg.py`, `tools/video_qc.py` (extend deterministic checks with an aspect-ratio assert), `tools/segment_chain.py` (segment chaining), `tools/assemble_final.py`, `tools/title_overlay.py`. Honest status: `tools/credit_probe.py` (price probe wrapper parsing creditsConsumed) and `tools/identity_binding.py` (identity-lock block from a character manifest) are named v1.0 build items and **do not exist yet anywhere** — until built, run probes by parsing raw CLI/API output by hand.

## 8. Pitfalls (all field-hit unless noted)

- First-frame board aspect silently sets output aspect (the 640×640 accident came from the **first-frame** board — adaptive's inheritance chain does not include per-character reference images [DOC manual L67]) → always pass explicit `--aspect_ratio 16:9` on 4.0 [FIELD on 4.5].
- Composed first frames via image models cross character features (glasses/hair migrated between two women; one character duplicated) → prefer real photos as per-character references on 4.0; if you must compose, bind per-image identity with explicit "禁止交叉混淆" and verify counts [FIELD×2 failures].
- Sampled-frame QC (1fps grid) cannot see in-motion identity drift; the user's full watch is the only reliable gate for drift [FIELD].
- Prompt-level IP-name scrubbing alone (renaming trademarked character names) did NOT dodge the output copyright scan in our probe cycle — treat the visuals as the trigger surface; don't waste credits on rewording-only retries [FIELD on 4.5; probe details in private notes, kept out of the public repo].
- Famous trademarked declaration lines in Latin script are hard triggers; localized-language phrasing passed within the same probe cycle [FIELD on 4.5; exact trigger words in private notes]. Treat every such line as guilty until probed (§3); re-probe per line on 4.0 [UNVERIFIED on 4.0].
- 480p output (4.5) makes faces waxy and amplifies drift visibility at upscale; 4.0 720p carries 2.25× the face pixels (resolution arithmetic, not a measured generation).
- Kling region split (klingai.com vs kling.ai): verify via `kling who_am_i` before any spend [DOC].
- `image_to_video` keyframes look like identity slots but are temporal frames — portraits wired into `first_image`/`keyframe_*` anchor nothing (frozen-portrait opening + free-floating faces) → multi-character runs go through `omni_ref_video` only; verify the submitted `inputs` list before paying [FIELD, 290 灵感值 lost 2026-12-29].

## 9. Sources

> **v0.9.1 起快照不入库**（版权考量，2026-12-29 拍板）：`docs/official-snapshots/` 本地保留、git 不追踪；重抓脚本 `docs/official-snapshots/fetch.sh` 与文件一一对应，抓取日期 2026-12-28/29。以下引用一律「本地路径 + 官方 URL」双写。

**快照索引**（local snapshot ↔ official URL, klingai.com/document-api）:

| local snapshot | official URL | 用途 |
|---|---|---|
| kling-4-0-manual.md | /api/usage-guide/kling-4-0 | §0 表 / §2 Rule 0 / §5（v0.9.3 尾已 curl 全量重抓：82883 B/1169 行 LF，sha256 30e24d79…，两次重抓逐字节一致；覆盖线上 100%，含 §7.2/§8/§9/§10——此前 50000 字符截断缺 253 行已修复；L47/L67/L116/L434/L582/§5.1 L359/§6.9 L830 行号引用复核未位移） |
| kling-4-0-prompt-guide-full.md | /api/usage-guide/kling-4-0-prompt-guide | §5 七段式 + case 9②（116KB，9 sections；不存在 case 10） |
| kling-4-0-prompt-guide-part1.md | 同 full URL（早期部分抓取——web_fetch_exa 20000 字符截断抓取，尾带显式截断标记；不可重抓——重抓=全文覆盖） | 历史对照（仅本地留存，勿删） |
| kling-4-0-omni-api.md | /api/video/4-0/video-omni | omni contents 全集 / 长度上限 / 引用语法（§4 Canonical） |
| kling-4-0-flash-omni-api.md | /api/video/4-0-flash/video-omni | Flash 分支 F1–F5 |
| kling-4-0-elements-api.md | /api/video/4-0/elements | Elements 主体管理（本地为人工整理版，重抓为纯 markdown） |
| kling-4-5-preview-text-to-video.md | /api/video/4-5-preview/text-to-video | §0 supersession（refer_image / aspect_ratio / 1080p 直出） |
| kling-4-5-preview-image-to-video.md | /api/video/4-5-preview/image-to-video | §0 supersession |
| kling-4-5-preview-draft-to-video.md | /api/video/4-5-preview/draft-to-video | §0 supersession |
| kling-pricing-video.md | /pricing/base/video | §1 双路径计费（生成含待编辑视频 ×2 / 多模态编辑 3积分/5s） |
| kling-multi-elements-edit-api.md | /api/video/multi-elements (+ /create-multi-elements) | §4 Step 8 Path B（fetched 2026-12-29；本地 vs 重抓差异：本地头注释 6 行含 fetched/source 注记 vs 重抓 3 行、BOM 位置差 2 处、本地图片处为 [IMAGE] 占位 vs 重抓 base64 实数据——内容等价） |
| llms-index.md | /llms.txt | 全站文档索引（本地落盘为 CRLF 行尾、线上为 LF；去 BOM + 行尾归一后内容与线上逐字节等价，差异纯为行尾——行号/条目引用不受影响） |

- Also cited without a snapshot: 音色管理 (/api/video/4-0/voice-customization).
- Measured: `kling who_am_i` (CLI 0.5.10) model/argument/inputs specs for image_to_video & omni_ref_video; price probe 3s@720p+2refs=30 灵感值.
- Field: 2026-12-28 5-character meeting-room project (4.5 Preview) — full-length single-take run passed with end-of-take identity drift; one output-stage copyright FAIL (full credit loss, logged); 16:9/1:1 sheet builds, seating/staging doctrine, copyright-lottery bisection probes. Loss/trigger details kept in private notes (untracked since v0.9.1).
- Related: kling45-workflow v1.2.0 (`~/Projects/kling45-workflow`) — pipeline methodology, QC tools, templates reused here.
