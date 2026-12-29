# kling40-workflow

**General-purpose Kling 4.0 / 4.0 Flash video production workflow — all genres except song-and-dance musicals; forged on the hardest case: multi-character live-action identity anchoring (the drift killer). v0.12.0, draft quality.**

English | [简体中文](README.zh-CN.md)

![License](https://img.shields.io/badge/license-MIT-blue) ![Status](https://img.shields.io/badge/status-v0.12%20draft-orange) ![Companion](https://img.shields.io/badge/companion-kling45--workflow-blueviolet)

<p align="center"><img src="assets/banner-en.gif?v=v0.12.0" alt="kling40-workflow — 12+1-stage AI video production pipeline with 4 quality gates, cyberpunk info-flow animation" width="900"></p>

Turn any coding agent into a Kling 4.0 / 4.0 Flash video director: story → art bible & references → storyboard → generation → copyright settlement → QC → drift repair → sound → post → assembly, with four quality gates and every claim tagged by evidence level.

**Scope note**: song-and-dance musicals are the one excluded genre — the boundary is hard-defined: anything requiring **generated music** or **lip-synced singing** is out of scope (dance-free MVs and lip-sync singing included); dance choreography alone is not an exclusion reason (music is always post-produced). Everything else (live-action drama, ads, product, scenes, solo vlog…) is in scope. Multi-character live-action identity anchoring remains the **flagship doctrine** — the hardest case the workflow was forged on — but it is no longer the repo's boundary.

[Workflow definition](SKILL.md) · [Changelog](CHANGELOG.md) · [Release notes](docs/release-notes-v0.10.3.md) · [简体中文](README.zh-CN.md)

---

## Not another prompt collection

This repo answers: **how does an agent reliably turn an idea into a finished Kling 4.0 / Flash video?** Prompting is a fraction of the work; the rest — command wiring, identity anchoring, budget discipline, copyright settlement, QC gates — is what this workflow operationalizes. Every claim in [SKILL.md](SKILL.md) is tagged with its evidence level:

- **[DOC]** official documentation (klingai.com, fetched 2026-12-28/29)
- **[MEAS]** measured via CLI probes
- **[FIELD]** our own paid generation runs
- **[EXT]** third-party community / external practitioner experience — not official docs, not our own runs; re-validate before relying
- **[HYPOTHESIS]** mechanistic reconstruction consistent with community evidence — not officially documented, not directly measured; working model
- **[UNVERIFIED]** plausible but untested — probe before relying

## Core doctrine at a glance

### Rule 0 — command wiring (hard rule, zero-cost check)

Multi-character identity anchoring exists **only** in `omni_ref_video` (image_1..N bound as 图片1..N in the prompt) and Elements. `image_to_video` is a single-subject first-frame animation command: a portrait passed as `first_image` becomes a frozen opening shot, and `keyframe_1..10` are temporal frames — **not** identity references. The official manual states it outright: reference materials must go through the `/omni-video/kling-4.0` endpoint, never the dedicated image-to-video endpoint. Our own 29s demo (290 credits) died exactly this way — which is why the pre-submission check (read the CLI log's `提交 inputs` line) is a mandatory gate.

### Three-layer identity anchoring

1. **Reference images** — one frontal character sheet (定妆照) per character, bound per person in the prompt ("保持图片1相同的面容、发型与服装");
2. **Per-beat anchors** — at every timestamped beat, name the speaker and re-anchor the reference;
3. **(Optional, strongest [UNVERIFIED — ranking not measured]) Elements** — register each character once via the Open-Platform API, bind by id. Layers are enabled by availability (CLI-only projects run on layers 1–2).

### Model routing

| You need | Use |
|---|---|
| Multi-character anchoring, explicit aspect ratio, 720p+ in one pass, post-hoc character repair (video edit) | **4.0** |
| Same but ≤20s, 720p-only, cheaper probing/filter-bisecting | **4.0 Flash** |
| Simple solo scenes (short vlog / simple camera moves; each **shot** ≤30s, no continuous camera route — multi-shot hard-cut chaining supports any total length) | **this repo's simplified path** |
| Single character, complex long-take choreography (45s single take), cheap 480p draft→upscale pipeline | **[kling45-workflow](https://github.com/jacky510/kling45-workflow)** |

Full decision table with evidence tags: [SKILL.md §0](SKILL.md). Solo routing is unified across this table, the sister-repo rule of thumb, and SKILL §0: simple solo scenes (each shot ≤30s, no continuous camera route) can run on this repo's simplified path — multi-shot hard-cut chaining supports any total length; single shots >30s or needing a continuous camera route belong to kling45-workflow.

## Quick start

1. **Clone** this repo (or point your agent's skill loader at it);
2. **Read [SKILL.md](SKILL.md)** — it is the full operational definition (version single-source: frontmatter `version:`). Works with Claude Code / Codex / Cursor / Gemini CLI / Hermes Agent / any skill-capable agent;
3. **Re-fetch the official docs**: `bash docs/official-snapshots/fetch.sh` — runnable from any directory (the script locates itself); default mode downloads to a temp dir and prints a hash diff report, **replacing your local snapshots requires an explicit second run with `--apply`**; the manifest counts 12 refetchable klingai.com snapshots + 1 local-only historical file (prompt-guide-part1, not refetchable; not committed for copyright reasons — integrity hashes in SKILL.md §9);
4. **Run the 12-step pipeline** (SKILL.md §4): project setup → script → art bible → storyboard → inputs → generation (price probe first) → copyright settlement (Step 6b) → QC → drift repair → sound → post → assembly, through gates **A** (script) → **B** (refs/frames) → **D** (film QC) → **C** (final review). Gate D `--human-approved` can only be granted by you, after watching the actual deliverable.

## Repository map

- `SKILL.md` — the workflow (single version source)
- `README.zh-CN.md` — this page in Chinese
- `CHANGELOG.md`, `docs/release-notes-*.md` — history per version
- `docs/release.md` — release discipline (no unattended push/tag/release)
- `tools/` — production tools **vendored from [kling45-workflow](https://github.com/jacky510/kling45-workflow) @ 25e3086 / v1.2.1** (storyboard SVG / three-layer QC / title overlay / final assembly / API-path segment chaining; each file's header carries its provenance + adaptation notes) plus `tools/generate_banner.py` (README banner generator, adapted from kling45-workflow @ fb57c79; pure Pillow; version auto-read from SKILL.md frontmatter)
- `templates/` — prop timeline / dialogue-action order / world bible (EN + zh; world bible extended with non-character-subject anchoring per SKILL §4)
- `fonts/` — OFL fonts for Chinese rendering (MaShanZheng / LXGW WenKai, see `fonts/README.md`)
- `tests/smoke_test.py` — zero-network, zero-credit smoke suite (`python tests/smoke_test.py`)
- `LICENSE` — MIT · `ROADMAP.md` / `ROADMAP.zh-CN.md` — roadmap
- `docs/official-snapshots/fetch.sh` — re-fetch script: 12 refetchable official doc snapshots + 1 local-only historical file (snapshots themselves are local-only; temp-dir download + diff report, `--apply` to replace)

## Sister repo

Upstream: **[kling45-workflow](https://github.com/jacky510/kling45-workflow)** — the 11+1-stage / 4-gate methodology, templates, and QC tools this repo inherits (vendored in-repo since v0.12.0, source @ 25e3086); the 4.5 Preview long-take single-character pipeline. Rule of thumb (unified with the routing table above and SKILL §0): complex solo long takes (4.5 Preview) → kling45-workflow; simple solo scenes and 4.0 general production (multi-character anchoring as the flagship case) → this repo.

## Status: v0.12 draft

§0/§1 (model facts, billing) are primarily [DOC]/[MEAS]-backed and safe to use, with the few inferences annotated in place (§1's copyright-filter economics is [FIELD on 4.5] and NOT covered by this safe label); within §5, the official seven-section skeleton is safe to use, while our added sections and §5.1 carry their own tags ([FIELD on 4.5]/[EXT]). The anti-drift staging and copyright sections (§2/§3/§4) are extrapolated from one 4.5 Preview field cycle onto 4.0 — treat as strong hypotheses; non-flagship genres run the same skeleton marked [UNVERIFIED — doctrine untested] (SKILL §4 genre-adaptation table). **v1.0 requires one correctly-wired `omni_ref_video` multi-character field run** passing the acceptance gate written into SKILL.md §4 (frozen scoring, judges, stress script with hard parameters, budget cap 1,490 credits including one rerun per step and both gate probes — 3s × imageCount-2 and 3s × imageCount-1, both run and jointly interpreted; at most 6 paid submissions in total). Draft discipline: no unattended push/tag/release; every change card lands only after an acceptance card passes.
