[简体中文](ROADMAP.zh-CN.md) | English

# ROADMAP

Status: v0.13.0 — theory framework complete (self-contained repo); field validation pending.

## Done

- **v0.9 → v0.10.3 — six external-review cycles closed**: pipeline doctrine (12 stages + Step 6b, 4 gates), genre adaptation table, evidence-tier labels, history-freeze governance (released notes immutable — dated errata only; `SKILL.md` is the single current-caliber source).
- **v0.11.0 — positioning throughout §5 + fetch.sh disk-safety**: one reference per subject/asset (人物=定妆照 / 产品=包装图 / 场景=环境图 / 非人主体=多角度参考照); seat-map & anti-feature-mixing rules triggered by **subject count ≥2** (not by genre); no-dialogue branch with ambient-sound declaration; probe double-confirmation downgrade (at most 6 paid submissions); `fetch.sh` disk-safety (temp-dir download, dual hash, HTML-fallback-page detection, atomic `--apply`) + §5 template parameterization (subject/asset typing, per-shot anchor sentence templates).
- **v0.12.x — repo self-containment + honest README**: five production tools vendored from kling45-workflow @ 25e3086 (each file carries a provenance header + per-file adaptation notes; `segment_chain.py` **rewritten to the Step 12 doctrine** — CLI hard-cut segment boundaries, tail-frame chaining API-only); six templates vendored (world bible extended with **non-character-subject anchoring fields**); OFL fonts vendored (`fonts/`); smoke suite adapted and green locally (42 legs); MIT `LICENSE`; bilingual ROADMAP (this file); bilingual README rewritten to the sibling-repo six-element standard with the honest status framing.
- **v0.13.0 — eighth external-review round closed**: `fetch.sh` third-party usability (part1 absence downgraded to a warning; derived/curated files kept **only when they already exist** — fresh clones now receive all 12 files; `--apply` TOCTOU hash check; header-only HTML scan; timestamped manifest history); AGENTS.md dual-path opening (use-the-repo vs change-the-repo) with env/test/artifact sections; internal-only terms removed from public files; MCP recommendation corrected to [UNVERIFIED]; `upscale_allowed` semantics documented + neutral alias `proceed_allowed`; §5 parameterization completed (subject/asset wording, optional +DIALOGUE, typed IDENTITY RE-ANCHORS line, 主体锁 unification, "同类锚定素材 ≥2" trigger); `tools/selfcheck.sh` — one command for all mechanical pre-commit checks (smoke + leak grep + mirror-checklist self-check).

## Current

- v0.13.0: the repo no longer depends on a sibling checkout at runtime; all mechanical pre-commit checks are one command (`tools/selfcheck.sh`). Quality remains **draft** — the flagship doctrine (multi-character identity anchoring) is extrapolated from one 4.5 Preview field cycle; non-flagship genres run the same skeleton marked [UNVERIFIED — doctrine untested].

## Next

1. **v1.0 gate — field validation**: one correctly-wired `omni_ref_video` multi-character run against the frozen acceptance gate (SKILL §4; budget cap 1,490 credits incl. one rerun per step and both gate probes; at most 6 paid submissions) → verdict → v1.0 (or documented failure modes).
2. **Official video continuation** (官方续拍, listed as 即将上线 in the 4.0 manual): when generally available and probed, re-evaluate Step 11/12 — model-native continuation may replace hard-cut concat chaining and may relax the 30s single-segment ceiling. Do not adopt before it is generally available and probed.
3. **Genre-extension doctrine → field evidence**: the product/ad, empty-scene, and non-human-character rows in the §4 adaptation table are [UNVERIFIED]; convert to [FIELD] one genre at a time (3s probes first).
4. **Named build items**: `tools/credit_probe.py` (price-probe wrapper parsing creditsConsumed) and `tools/identity_binding.py` (identity-lock block from a character manifest) — still do not exist anywhere; `video_qc.py` aspect-ratio assert in the deterministic checks.
5. **examples/**: to be curated from field-test artifacts — deliberately absent before first runs.

## Non-goals

- Song-and-dance musicals (audio-first inversion; the sibling kling45-workflow ROADMAP carries its variant pipeline).
- Unattended push/tag/release (release discipline: `docs/release.md`).
