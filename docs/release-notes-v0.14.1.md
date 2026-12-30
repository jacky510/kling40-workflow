# Release notes — v0.14.1（2026-12-30）

Patch release. Two fixes to v0.14.0 found by independent acceptance, plus doc alignment:

## Fixed
- **video_qc `issue_level` fail-closed regression (R2)**: QC entries with an explicit `level: "defect"` can only be exemption-downgraded to `review`; hedge words / empty text can no longer reclassify an explicit defect into `review`/`none`. 3 new smoke assertions; suite stays at 45 legs, `selfcheck.sh` ALL GREEN.
- **Doc alignment D1 (R1)**: `intended_effects` examples now use literal exemptable-keyword text（打斗带重影 / 云层撕裂）; documented that synonym rewrites (e.g. 多重残影 does not contain the contiguous substring 重影) do **not** trigger exemption. release-notes-v0.14.0 false assertion corrected.

## Notes
- Documentation/QC-tool work only — 0 credits, no generation.
- v1.0 gate criteria and the 720p / 1,490-credit budget unchanged.
- Sister repo: [kling45-workflow](https://github.com/jacky510/kling45-workflow) (frozen; kling40-side fork registered in video_qc provenance header).
