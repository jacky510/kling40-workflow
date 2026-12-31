# Release notes — v0.18.0（2026-12-31）

The v1.0 acceptance gate is thinned to the **production-cycle acceptance
path**, and Step 12 gains the unique handoff-method selection table.
Maintainer call (2026-12-31, items 1+2 first): the 2026-12-30 production run
substantively validated the multi-character identity-anchoring doctrine, and
the tail-frame handoff method lacked a first_image branch boundary.
SKILL substantive revision → version +0.1. Not pushed, not tagged (maintainer
release round).

## Changed

- **A — v1.0 gate → production-cycle acceptance path (SKILL §4)**: the
  doctrine-validation evidence is re-judged as the 2026-12-30 production
  cycle — real cast, real duration, continuous observation, natural stress
  beats, and the wiring defect caught and closed inside production (evidence
  refs: SKILL §2 [FIELD 12-30] + CHANGELOG [0.16.0] C1/C8; not re-expanded
  here). **Two items retired**: ① the 30s `--imageCount 2` double-sample
  both-must-pass rule (double-sample control is redundant against the
  multi-shot production observation already banked); ② the zero-IP acceptance
  film (synthetic zero-IP samples add little information over the real
  production cycle). The two-step synthetic main run, its frozen 1,490-credit
  budget and the gate probe double-run protocol retire with the gate;
  wiring/parameter checks fold into the per-submission production checks and
  the price-probe confirmation items fold into Open probes. Historical
  entries keep the old numbers per the freeze policy.
- **A — scoring standard kept verbatim**: 1–5 anchors unchanged,
  per-character full-film worst moment ≥4, user + one non-participant scoring
  independently with take-the-lower; opening/middle/end sample points become
  observation rows only. The v1.0 prerequisite is rewritten to
  "production-cycle evidence archived + acceptance scorecard archived" —
  **an open human step; agents never score**.
- **A — new acceptance scorecard template**
  `templates/acceptance-scorecard.md` (EN + zh, registered in §6):
  per-character rows × time points (opening / middle / end + the deciding
  full-film worst-moment row) × two reviewer columns + take-the-lower column
  + verdict row (≥4 passes); one-line canonical-portrait side-by-side method
  note; example row uses the generic character 角色A; the sheet itself marks
  the open-human-step boundary (agents must not fill any cell).
- **B — Step 12 handoff-method selection table** (the single table; criterion
  = whether the next shot needs an anchored character on screen; hard cut
  stays the default fallback): ① no character / empty scene / scene
  transition → extracted tail frame as the next `image_to_video` `first_image`
  (pixel-exact seam, no identity needs; compliance boundary stated — Rule 0
  bans putting canonical portraits into first_image/keyframe as identity
  references, a scene tail frame is not that case; the maintainer used this
  approach in the 2026-12-30 production [FIELD 12-30 — method-use record];
  seam identity not observed/recorded → [UNVERIFIED], backfill at the next
  production handoff); ② anchored characters on screen → canonical portraits
  图片1..k + tail frame 图片N via `omni_ref_video` reference slots (current
  practice; semantic-approximation seam via the binding sentence, identity
  pressed by the portraits; [UNVERIFIED on 4.0 — pending 3s probe]); ③
  `keyframe_1..10` is single-subject motion choreography / timeline nodes
  only (manual §6.9/L47/L116: the keyframe entry accepts no reference
  material and is mutually exclusive with omni). API-side dedicated-slot
  chaining (omni first_frame/last_frame + refer_image) kept with its [DOC]
  tags. Segment-handoff templates (EN + zh) gain a「handoff method」column
  pointing each boundary at its table row.

## Notes

- Version +0.1 (SKILL substantive revision; single source = frontmatter).
  README badges (EN/zh) and banner `?v=` bumped to v0.18.0; ROADMAP EN/zh
  Status lines bumped, a v0.18.0 Done bullet added, and Next item 1 rewritten
  (v1.0 gate → production-cycle path + scorecard). This file is
  `docs/release-notes-v0.18.0.md`. History-frozen entries untouched;
  red-line-6 leak scan zero hits; `bash tools/selfcheck.sh` ALL GREEN
  (50 smoke legs). No scoring was performed on anyone's behalf (the scorecard
  remains an open human step); not pushed, not tagged.
