# Release notes — v0.17.0（2026-12-31）

Named build items from the ROADMAP delivered: `tools/credit_probe.py`,
`tools/identity_binding.py`, and the `video_qc.py` aspect-ratio assert.
Pure local code + docs — 0 credits, no generation, nothing field-tested yet.

## Added

- **`tools/credit_probe.py` — price-probe wrapper (SKILL §1 iron rule, toolized)**:
  - `parse` — reads `creditsConsumed` from a kling task JSON or submission log
    (recursive JSON walk + text-regex fallback), back-computes credits/second
    (output seconds = duration × imageCount; the linear-billing caliber is stated
    in the output and stays pending the gate's double-probe confirmation), and
    reconciles against the SKILL §1 anchors — 4.0 720p = 10 灵感值/s [MEAS],
    4.5 480p = 4 [MEAS], with the two gate probe anchors folded in (3s probe ≈ 30,
    30s × imageCount 2 ≈ 600). Deviation beyond ±5% prints MISMATCH (stop and
    escalate; no self-adjustment). Unprobed tiers (Flash / 4.0 1080p / 4K) report
    the measured rate only and skip reconciliation ([UNVERIFIED]).
  - `run` — builds the full 3s probe argv per §4 Template A plus a budget
    estimate. **Dry-run by default: it only prints. Explicit `--execute` is
    required to actually call the kling CLI.** Unprobed tiers refuse to estimate.
    Every run prints the Rule 0 reminder (references go through `--image` only,
    never `first_image` / `keyframe_*`).
  - Tests feed fixtures only (0 credits); no test path ever invokes the CLI.
- **`tools/identity_binding.py` — character manifest → identity-lock block**:
  input is a JSON/YAML manifest (name / slot / type = face|product|scene|nonhuman /
  portrait = frontal|side / optional per-item color & costume canon / optional
  tail_frame / optional dialogue beats). Output (EN + zh, examples de-projectized:
  角色A/角色B), five sections:
  ① ACTIVE REFERENCES duty statements (each ending with a 100%-match
  preservation clause); ② one binding sentence per character (§2 layer-1 caliber:
  **appearance items are omitted when not given; when given they must match the
  canonical photo item by item** [FIELD 12-30]); ③ per-beat IDENTITY RE-ANCHORS
  lines using the four typed templates verbatim (face / product / scene /
  non-human subject); ④ slot-budget accounting (N portraits + scene + tail frame
  ≤ 10, image_1..image_10; over-budget triggers the v0.16.0 C6 drop-order
  warning — side views dropped first, frontal portraits never [UNVERIFIED —
  pending 3s probe], with a side-only drop list and a renumber reminder; if
  still short after dropping every side view it says stop); ⑤ the Rule 0
  compliance line (reference-image slots on `omni_ref_video` only; never
  first_image / keyframe_*; verify the「提交 inputs」line before submitting).
- **`tools/video_qc.py` — aspect-ratio assert (planned since v0.11.0)**: the
  deterministic layer now accepts `expect.aspect_ratio` (e.g. `"16:9"`) and
  compares the ffprobe width/height ratio against the declared ratio (±2%
  encoder-rounding tolerance, square-pixel caliber). A mismatch is a
  **deterministic FAIL and is never downgraded** (the v1.1.6 fail-closed
  close-out applies: upscale_allowed=false, exit code 1, `--human-approved`
  does not override); no-video-stream and unparseable declarations also FAIL.
  Falsification leg: the same aspect config against the v0.16.0 tool produces
  zero aspect lines and lets a mismatched clip through as INCOMPLETE — the new
  tool fails it (rc=1).
- **Smoke suite +4 legs (46 → 50)**: credit_probe parse (rate 10/s + deviation
  +0.00% / drift +10% → MISMATCH / Flash → [UNVERIFIED]), credit_probe run
  dry-run (full argv + 30/600 anchor estimates + Rule 0 line + unknown-tier
  estimate refusal; zero network, zero credits), identity_binding (two-character
  example, all five sections, both appearance calibers, slot budget 2/10, and
  the over-budget C6 warning with a side-only drop list / all-frontal stop),
  video_qc aspect (320x180 vs 16:9 → PASS; vs 1:1 → FAIL).

## Notes

- SKILL §7 rewritten (five → six tools; credit_probe / identity_binding move
  from "do not exist anywhere" to delivered; the hand-parsing probe step is
  retired) + §6 binding-block pointer to the new generator. Version +0.1 (new
  tools are a functional change). README badges (EN/zh) and banner `?v=` bumped
  to v0.17.0; ROADMAP EN/zh "Next" item 4 (named build items) moved into Done
  and the Status line bumped — the v0.16.0 Status lag (still v0.15.0) is
  corrected in the same pass.
- 0 credits, no generation; SKILL §4 v1.0-gate clauses untouched (the v0.11.0
  planned aspect assert is now delivered, but gate parameters/budget stay
  frozen); kling45-workflow zero-touch; not pushed, not tagged (maintainer 回合
  发布). The C8-leftover multi-shot vs single-shot copyright-scan contradiction
  remains open (route probe), untouched per card.
