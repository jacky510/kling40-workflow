> **kling40 extension, v0.14.0.** Not vendored — this template is native to
> this repo (the CLI has no dedicated first/tail-frame slots on its parameter
> surface; the default/fallback is hard cuts and continuity is a storyboard
> responsibility, see SKILL §4 Step 4 / Step 12). **v0.18.0**: per-boundary
> handoff method is chosen from the SKILL §4 Step 12 selection table (unique
> table, no hidden switches) and recorded in the new「Handoff method」column —
> hard cut remains the default fallback row.

# Segment Handoff Template

Fill one row **per segment boundary (hard cut)** at storyboarding time,
before any generation. At Gate A and at storyboard review, check the table
line by line. The matching description in the next segment's prompt must
**copy the cell text verbatim** — paraphrasing is how continuity breaks.
State changes (wet / damaged / costume change / injured) **never reset**:
keep them consistent with the prop-timeline state-variant table. Avoid
hard-cutting between the same shot size and the same angle (jump-cut feel),
unless the boundary uses the tail-frame anchor (see rule 4 exemption).

| Boundary | Light direction / color temperature | Per-subject costume & state | Prop positions & holder | Positions / seating | Time & weather | Shot-size transition | Handoff method (SKILL Step 12 table) |
|---|---|---|---|---|---|---|---|
| S1→S2 | *key from window-left, warm 3200K* | *CHAR1: same gray work uniform, dry; CHAR2: jacket now off* | *toolbox on table, held by CHAR1* | *CHAR1 seated center, CHAR2 standing right* | *dusk, indoor workshop* | *MS → CU (size change, no jump cut)* | *hard cut (default)* |
| S2→S3 | | | | | | | |

Rules:
1. One row per hard cut; every column gets a value — "same as before" is a
   drift invitation;
2. State changes carry forward and are never reset (see prop-timeline);
3. The next segment's prompt copies these cells **verbatim** (line-by-line,
   not summarized);
4. Shot-size transitions should change size or angle (avoid identical
   framing across a hard cut). **Exemption**: a boundary that uses the
   tail-frame reference anchor waives this rule — mark the Shot-size
   transition cell as「连续衔接边界」(continuous handoff boundary).
5. Record the handoff method per boundary from the SKILL §4 Step 12 selection
   table (v0.18.0; unique table, criterion = whether the next shot needs an
   anchored character on screen): **hard cut** (default fallback) / **tail
   frame → `first_image`** (no character / empty scene / scene transition;
   pixel-exact seam, no identity needs) / **portraits + tail frame → omni
   reference slots** (anchored characters; semantic-approximation seam,
   identity pressed by the canonical portraits).

## Optional: CLI tail-frame reference anchor (kling40 extension, v0.15.0) [UNVERIFIED on 4.0 — pending 3s probe]

Where a hard cut is not acceptable (face-drift / scene-jump risk), the previous
segment's final frame can be passed to `omni_ref_video` as an **additional
reference image** — no dedicated tail-frame slot exists on the CLI (frame
slots are API-only). Anchoring strength = reference-image level, weaker than
a 4.5 pixel-level first_frame.

**v0.18.0 row mapping**: this procedure serves selection-table **row 2**
(anchored characters appear in the next shot). **Row 1** (no character /
empty scene / scene transition) reuses the same frame-extraction procedure but
passes the frame as `first_image` of the next `image_to_video` shot —
pixel-exact seam, no identity needs; the maintainer used this approach in the
2026-12-30 production cycle [FIELD 12-30 — method-use record; seam identity
not observed/recorded → [UNVERIFIED], backfill at the next production
handoff]. Full table: SKILL §4 Step 12.

1. Extract the tail frame from the approved previous segment: pull candidate frames
   from the last 0.5s and pick the sharpest one (avoids motion blur / blinks / body
   turns; aligns with reference-image spec item 6 sharpness):
   `ffmpeg -y -sseof -0.5 -i prev-segment.mp4 -vf fps=10 tail-cand-%02d.png` (~5 frames @10fps);
   inspect them and rename the sharpest to `tail-segNN.png`. If the true last frame is
   confirmed sharp, the single-frame shortcut
   `ffmpeg -y -sseof -0.05 -i prev-segment.mp4 -frames:v 1 -update 1 tail-segNN.png`
   works directly (`-sseof -0.05` measured to land on the true last frame; `-0.1` stops
   1–2 frames short [MEAS]). Check the extracted frame for platform badges/watermarks —
   a badged tail frame carries the badge forward as picture material (same root cause
   as the kling45 legacy "badged tail frame"); switch candidates or crop. Storyboard
   stage: shots that will be handed off should end in a still pose (lowers the chance
   of all candidates being blurred).
2. Slot budget: N character portraits + scene images + 1 tail frame ≤ 10
   total (`image_1..image_10`); the tail frame takes the **last** `--image`
   slot (highest 图片N). Slot budget tight? Drop the side-view portraits first
   (side views are the optional upgrade; frontal portraits are never dropped)
   [UNVERIFIED — pending 3s probe].
3. Mount checklist (verify before submitting the next segment):
   - all identity references re-attached (they never carry over — Rule 0);
   - total image count ≤ 10, tail frame is the last `--image`;
   - binding sentence present, and its 图片N matches the tail frame's slot.
4. Binding sentence template (append to the next segment's prompt):
   `图片N=上一镜末帧画面：本镜的场景、座次、光线与人物位置从图片N的画面直接开始；人物面容、发型、服装以图片1..k 为准，图片N 只提供场景、座次、光线和位置，不作为身份依据`
   (identity stays with image_1..k, per §5.1 rule 5 "state which asset wins on
   overlap" — the tail frame is not an identity source).
5. Rule 0 boundary: tail frame via the **reference-image slot = compliant**;
   via `first_image` / `keyframe` = violation (SKILL §2 Rule 0 applies verbatim).
6. Probe protocol — validate before scaling: two 3s segments A→B (generate A
   → extract tail → generate B with the tail reference; budget ≈60 灵感值 for the two 3s segments,
   actual `creditsConsumed` is the record). Check B's opening against A's
   tail (scene / seating / lighting / character positions); the probe must use the
   real cast count of the film (a 1–2 person probe cannot surface multi-person
   identity blending), and B's acceptance adds a per-character identity check against
   each character's canonical portrait — face blending and cumulative identity drift
   are the anchor's main risks. Probe fails, or
   the project does not adopt the anchor → fall back to the hard-cut
   baseline above (this table unchanged).
