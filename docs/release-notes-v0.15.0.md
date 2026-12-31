# Release notes — v0.15.0（2026-12-30）

Feature release. Segment continuation (tail-frame → first-frame) capability
for the CLI path, plus a project-info leak remediation sweep. Documentation
only — 0 credits, no generation.

## Added
- **CLI tail-frame reference anchor** (SKILL §4 Step 12, alongside the API-path `segment_chain.py` tool; hard-cut baseline unchanged) [UNVERIFIED on 4.0 — pending 3s probe]: extract the previous segment's final frame (`ffmpeg -y -sseof -0.05 -i prev.mp4 -frames:v 1 -update 1 tail.png`; `-sseof -0.05` measured to land on the true last frame, `-0.1` stops 1–2 frames short [MEAS]) and pass it as an **additional reference image** into `omni_ref_video`. Slot budget: N character portraits + scene images + 1 tail frame ≤ 10 (`image_1..image_10`); the tail frame takes the last `--image` slot. Prompt binding sentence: `图片N=上一镜末帧画面：本镜的场景、座次、光线与人物位置从图片N的画面直接开始`. Rule 0 boundary (verbatim): tail frame via the reference-image slot = compliant; via `first_image`/`keyframe` = violation. Probe protocol: two 3s segments A→B (budget ≈60 灵感值 for the two 3s segments = 2×3s×10/s, actual `creditsConsumed` is the record) — verify B's opening against A's tail (scene/seating/lighting/character positions) before scaling; fall back to the hard-cut baseline on failure.
- **Segment handoff template extension** (`templates/segment-handoff-template.md`, EN + zh, registered in §6): optional tail-frame anchor section — extraction command / slot budget / mount checklist / binding sentence / Rule 0 boundary / probe protocol.
- Step 4 segment-boundary wording now points to the optional anchor (hard cut remains the default); version +0.1 (segment-continuation capability = feature change); banners regenerated for both languages (`?v=v0.15.0` in both READMEs); ROADMAP Status lines (EN + zh) bumped.

## Security — project-info leak remediation
- **Examples de-projectized**: SKILL §2 reference-image binding example (real production costume description) → a generic character example (prop placeholder; appearance always per the reference images, never written into the prompt text); Field symptom sentence reworded from a cast-count phrasing to "multi-character" (count removed); Rule 0 field record and §5 API example role code → generic character wording.
- **Segment handoff template example rows de-projectized** (EN + zh): project role codes / costume / prop details → generic characters (CHAR1/CHAR2, gray work uniform, toolbox).
- **Pre-release sensitive-string scan hard gate** (`docs/release.md` red line 6): a sensitive-pattern grep must return zero hits before any public-mirror sync or release; official documentation snapshots (`docs/official-snapshots/`, Kling public content, untracked) are exempt; patterns are stored in self-excluding form so the scan does not self-match its own documentation. Repo-wide sweep result: no remaining project-identifying hits outside the remediation points above (`Th[o]r` matches were all `author`/`authorization` substring false positives; 定妆照 kept as a generic production term); frozen historical entries (released notes / old CHANGELOG entries) contained no project leaks, so no errata needed.

## Fixed — v0.15.0 in-version rework (acceptance defects D1–D9, pre-release, version stays 0.15.0)
- **Probe budget caliber** (D1): tail-frame anchor probe budget unified as "two 3s segments ≈60 灵感值" (7 places: SKILL §4 Step 12, handoff template EN+zh, CHANGELOG, ROADMAP EN+zh, these notes; 2×3s×10 credits/s, consistent with §1 unit price).
- **Wording-conflict fix** (D2): unified to "no dedicated first/tail-frame **slots** on the CLI parameter surface" (SKILL Step 4 / Step 5 / Step 12, template EN+zh headers) — coexists with the tail-frame-via-reference-image anchor without contradiction.
- **Hero-name patterns added to the leak-scan command** (D3): Th[o]r / Iron Ma[n] / Captain Ameri[c]a / Black Wido[w] / Wand[a] / Lok[i] with `\b` word-boundary self-excluding forms (`author`/`AUTHORS`/`authorization` substrings measured zero false positives [MEAS]); official-snapshots exemption unchanged.
- **README Status badges bumped to v0.15** (D4, derived from SKILL version per red line 2).
- **Per-beat anchor example de-role-titled** (D5, SKILL §2); reference-image binding example now carries no appearance details (prop placeholder only; appearance always per the reference images) (D8).
- **ffmpeg command fixed** (D6): `-y -update 1` added (no overwrite prompt / image2 pattern warning); `-sseof -0.1` → `-sseof -0.05` (measured: true last frame across 4 fps/duration configs; `-0.1` lands 1–2 frames short [MEAS]).
- Blank line before the template's new section heading (D7, EN+zh); this file: blank line added before the `## Fixed` heading and the double blank run before `## Notes` normalized to one.
- Remediation records carry zero verbatim old-string quotes (D9); this section follows the same rule.

## Notes
- Documentation only — 0 credits, no generation; anchor strength is reference-image level, weaker than a 4.5 pixel-level first_frame.
- v1.0 gate criteria and the 720p / 1,490-credit budget unchanged.
- Sister repo: [kling45-workflow](https://github.com/jacky510/kling45-workflow) (frozen; zero-touch this release).
