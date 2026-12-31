# kling40-workflow

**Turn any coding agent into a Kling 4.0 / 4.0 Flash video director.** General-purpose by design — every genre except song-and-dance musicals — and forged on the hardest case: multi-character live-action identity anchoring, the drift killer.

> A production workflow for AI agents: story → art bible & references → storyboard → generation → copyright settlement → QC → drift repair → sound → post → assembly, with four quality gates, every claim tagged by evidence level. The **documents are audited / review-hardened** (measured against live official docs, hash-verified snapshots, a 50-leg zero-credit smoke suite, eight external-review cycles); the **multi-character doctrine is field-proven by the 2026-12-30 production cycle**; v1.0 now awaits the archived acceptance scorecard (production-cycle path — see [End-to-end validation](#end-to-end-validation)).

English | [简体中文](README.zh-CN.md)

![License](https://img.shields.io/badge/license-MIT-blue) ![Status](https://img.shields.io/badge/status-v0.18%20draft-orange) ![Companion](https://img.shields.io/badge/companion-kling45--workflow-blueviolet)

<p align="center"><img src="assets/banner-en.gif?v=v0.18.0" alt="kling40-workflow — 12+1-stage AI video production pipeline with 4 quality gates, cyberpunk info-flow animation" width="900"></p>

From a one-line idea to a finished Kling 4.0 / Flash video. Your agent runs the whole pipeline; you make the calls at four gates.

[Workflow definition](SKILL.md) · [Changelog](CHANGELOG.md) · [Roadmap](ROADMAP.md) · [简体中文](README.zh-CN.md)

---

## Not another prompt collection

Kling repos almost all answer "how do I write this prompt". This repo answers a different question:

**How does an AI agent reliably turn an idea into a finished Kling 4.0 / Flash video?**

Prompting is a fraction of the work. The rest — command wiring, identity anchoring, budget discipline, copyright settlement, QC gates, drift repair — is what actually blocks an agent from finishing a video alone. That is everything this workflow operationalizes. And because agent workflows collect confident nonsense fast, every claim in [SKILL.md](SKILL.md) is tagged with its evidence level:

- **[DOC]** official documentation (klingai.com; snapshots re-fetchable and hash-verified)
- **[MEAS]** measured via CLI probes
- **[FIELD]** our own paid generation runs
- **[EXT]** third-party community / external practitioner experience — not official docs, not our own runs; re-validate before relying
- **[HYPOTHESIS]** mechanistic reconstruction consistent with community evidence — not officially documented, not directly measured; working model
- **[UNVERIFIED]** plausible but untested — probe before relying

## Three things — the documents are audited / review-hardened, the doctrine is awaiting field validation

### 1. An agent-first, 12+6b-step workflow with four gates

Project setup → script → art bible & references → storyboard → inputs → generation (price probe first) → **copyright settlement (Step 6b, after every generation)** → QC → drift repair → sound → post → assembly (long videos chain ≤30s segments). Four acceptance gates — **A** script review / **B** refs & frames review / **D** film QC / **C** final review — lock quality layer by layer; Gate D `--human-approved` can only be granted by you, after watching the actual deliverable. [SKILL.md](SKILL.md) is the full operational definition.

The workflow's most expensive lesson is encoded as **Rule 0 (hard rule, zero-cost check)**: multi-character identity anchoring exists **only** in `omni_ref_video` (references bound as 图片1..N) and Elements — never in `image_to_video`, whose `first_image` is just a frozen opening shot. Our own 29s demo died exactly this way and cost **290 credits** — the portraits silently degraded into a static first frame. That real-credit accident is why the pre-submission check (read the CLI log's `提交 inputs` line) is a mandatory gate on every submission.

### 2. A genre-adaptation table: six genres × three rule tiers

One pipeline skeleton; per-genre doctrine in a single table ([SKILL.md §4](SKILL.md)) — for each genre, which rules to **keep**, which **idle harmlessly** (default: drop them), and which **must be disabled**:

| Genre | Status |
|---|---|
| Multi-character live-action drama (flagship) | doctrine field-proven on 4.5 Preview + the 2026-12-30 4.0 production cycle (scorecard archive pending) |
| Solo live-action (vlog / narration / solo drama) | [UNVERIFIED] — skeleton applies, doctrine untested |
| Product / advertising | [UNVERIFIED] — e.g. the "no text" guard is **disabled** here (packaging text is the point) |
| Empty scenes / environments | [UNVERIFIED] — identity layers re-target scene anchoring |
| Stylized animation | [UNVERIFIED] — the photoreal lock is inverted into a style declaration |
| Non-human characters (pets / mascots / robots) | [UNVERIFIED] — subject counting includes non-human cast |

We mark the untested rows instead of pretending they are proven — the table ships with the honest labels built in.

### 3. Evidence grading + snapshot integrity governance

- Every claim tagged `[DOC] / [MEAS] / [FIELD] / [EXT] / [HYPOTHESIS] / [UNVERIFIED]` at point of use — no silent folklore;
- Official documentation is snapshotted and governed: `bash docs/official-snapshots/fetch.sh` re-fetches the 12 refetchable klingai.com snapshots into a temp dir, prints a hash diff report against the manifest, and replaces local files **only** on an explicit second `--apply` run (a fourth file, part1, is local-only for copyright reasons; its absence is a warning, not a blocker). A SPA HTML fallback page masquerading as HTTP 200 is detected and rejected (header-only scan). Derived/curated local files (elements / multi-elements / llms-index) are kept on `--apply` **only when they already exist** — on a fresh clone all 12 files are written. Requires GNU coreutils / GNU sed (macOS: `brew install coreutils gnu-sed`);
- Released changelog entries and release notes are frozen — corrections land as dated errata, and `docs/release.md` defines the discipline (no unattended push/tag/release; every change card lands only after an acceptance card passes).

## Quick start

### Give your agent the workflow (recommended)

- **Skill-capable hosts** (Claude Code, OpenClaw, Hermes Agent, …): drop [SKILL.md](SKILL.md) into the skills directory (Claude Code: `.claude/skills/kling40-workflow/`; OpenClaw uses the same Agent Skills format);
- **AGENTS.md-native hosts** (OpenAI Codex, OpenCode, Cursor, …): point the agent at [AGENTS.md](AGENTS.md) — it bridges straight into SKILL.md and the docs.

Then say:

> I want a 30-second live-action short: five friends at a late-night food stall, one continuous take

> ⚠ **[UNVERIFIED] hardest-case example**: five subjects + one 30s continuous take is the single hardest scenario in this repo and **has never been run on 4.0 as a synthetic validation run** — the doctrine was validated by the real 2026-12-30 production cycle instead ([End-to-end validation](#end-to-end-validation)). Expect your agent to propose the doctrine-compliant alternative (hard-cut shot list) before committing to a single take.

The agent runs the pipeline, asks for your sign-off at each gate, and probes prices before any paid submission.

### Use the tools directly

Zero-dependency (Python 3.10+ standard library + [ffmpeg](https://ffmpeg.org) on PATH; the `assemble_final.py render-text` subcommand additionally needs [Pillow](https://pypi.org/project/pillow/)). Verify the whole toolchain first with the zero-network, zero-credit smoke suite:

```bash
# 50-leg smoke suite: runs every tool on synthetic data. Zero network, zero credits.
python tests/smoke_test.py

# SVG storyboard: shot JSON -> visual storyboard (auto pagination, camera glyphs)
python tools/storyboard_svg.py shots.json -o storyboard.svg

# Film QC: deterministic checks auto-passed (duration/resolution/aspect); optional AI vision review.
# rc=2 (INCOMPLETE) is EXPECTED here — fail-closed by design: it becomes rc=0 only with
# --human-approved after a human has watched the actual deliverable.
python tools/video_qc.py qc.json

# Finishing: audio ducking / title cards / fade-out / tail-frame concat, one command
python tools/assemble_final.py build assemble.json

# Calligraphy title overlay: detect freeze points, overlay one character per freeze
# (hard gate: freeze count must equal --chars count)
python tools/title_overlay.py cut.mp4 --chars 食 --font fonts/MaShanZheng-Regular.ttf --out titled.mp4

# Long-film segment chaining — API path only in this repo (CLI segments hard-cut by doctrine);
# --dry-run prints the plan without writing anything
python tools/segment_chain.py seg01-clean.mp4 --dry-run
```

The five production tools are **vendored from [kling45-workflow](https://github.com/jacky510/kling45-workflow) @ 25e3086 / v1.2.1** (each file's header carries its provenance + adaptation notes); bundled Chinese fonts are SIL OFL 1.1, free for commercial use — see [fonts/README.md](fonts/README.md).

ffmpeg install: **Windows** — download from [ffmpeg.org](https://ffmpeg.org) (or `winget install Gyan.FFmpeg`), add `bin` to PATH manually, verify with `ffmpeg -version`; **macOS** — `brew install ffmpeg`; **Linux** — not yet validated by this project, a distro package should work.

## Host capability matrix

This project is agent-first, but hosts differ in what they can do:

**Hard requirement — your agent must be able to execute local commands** (`ffmpeg` + the official Kling CLI). Hosts that cannot run commands cannot produce a video with this workflow.

| Host | Skill entry | Runs local commands | Shows generated images |
|---|---|---|---|
| Claude Code | SKILL.md (`.claude/skills/`) | ✔ | File paths — open them locally to review frames |
| OpenAI Codex | AGENTS.md (native) | ✔ | File paths |
| OpenCode | AGENTS.md (native) | ✔ | File paths |
| Cursor | AGENTS.md (native) | ✔ | File paths |
| OpenClaw | SKILL.md (same Agent Skills format) | ✔ | Host-dependent (paths or inline) |
| Hermes Agent | SKILL.md | ✔ | Embedded inline (best) |

Chat-only hosts **without local execution** (e.g. the ChatGPT web app) cannot produce a video with this workflow — at most script/plan assistance.

> Evidence note: this matrix is **ported from kling45-workflow and has not been re-verified host-by-host on this repo** [UNVERIFIED] — treat rows as expectations to confirm on your own host, not measured results.

Tooling note: generation goes through the official Kling CLI. The **MCP path is [UNVERIFIED]** — the Rule 0 pre-submission check depends on CLI log output, so use the CLI until the MCP path is verified.

## Scope & measured parameters

**In scope**: every genre except song-and-dance musicals — the boundary is hard-defined: anything requiring **generated music** or **lip-synced singing** is out (dance-free MVs and lip-sync singing included); dance choreography alone is not an exclusion reason (music is always post-produced). Live-action drama, ads, product films, scenes, solo vlogs, animation, non-human characters — all in.

**Which model when** (full decision table with evidence tags: [SKILL.md §0](SKILL.md)):

| You need | Use |
|---|---|
| Multi-character anchoring, explicit aspect ratio, 720p+ in one pass, post-hoc character repair | **4.0** |
| Same but ≤20s, 720p-only, cheaper probing/filter-bisecting | **4.0 Flash** |
| Simple solo scenes (each **shot** ≤30s, no continuous camera route; hard-cut chaining supports any total length) | **this repo's simplified path** |
| Single character, complex 45s long-take choreography, cheap 480p draft→upscale pipeline | **[kling45-workflow](https://github.com/jacky510/kling45-workflow)** |

**Measured on Kling 4.0 / Flash** (CLI surface; genre-specific craft rules live in the [SKILL.md §4](SKILL.md) genre-adaptation table):

| Item | Measured |
|---|---|
| Single-generation limit | 4.0: 3–30s · 4.0 Flash: 3–20s |
| 720p price | 10 credits/second (3s probe with 2 reference images = 30 credits) |
| Acceptance path | **production-cycle acceptance** (SKILL §4) — real production run + archived scorecard; no dedicated synthetic gate budget |
| Open price probes | per-reference-image pricing and imageCount>1 linearity — confirmed opportunistically on the next production/probe spend |
| Credit prices | drift with membership tier — re-probe before budgeting |

> 4.0 picks resolution at generation (720p / 1080p / 4K, HDR on 1080p/4K) and has **no draft→upscale tier** — that two-step pipeline (480p draft → 1080p final) is 4.5 Preview's affordability path. Platform portals: Kling international = [kling.ai](https://kling.ai) · Kling China = [klingai.com](https://klingai.com); accounts, credit pools and pricing are separate per region — probe the region you will actually publish in.

## End-to-end validation

**Current status: documents audited / review-hardened; field validation pending.** Concretely —

- **Validated today, zero credits**: 50-leg smoke suite over the vendored toolchain (synthetic data, zero network, all passing); template parse-validation trio (release-package `parseFlags` re-run / fake-`kling` argv tokenization / dummy-model live probe); official-doc snapshot hashes vs. manifest; leak and checklist audits on every release.
- **Banked in real credits**: one **290-credit mis-wired run** — portraits passed to `image_to_video` instead of `omni_ref_video`, producing a frozen-poster video. This single accident produced Rule 0 and the mandatory `提交 inputs` pre-submission check.
- **Validated in production — the acceptance path (SKILL §4)**: the multi-character doctrine is judged by the **2026-12-30 production cycle** (real cast, real duration, continuous observation, natural stress beats, wiring defect caught and closed in production). The two-step synthetic gate (10s/30s validation runs, frozen budget) was retired in v0.18.0 as redundant against real production observation. **What remains for v1.0 is the archived acceptance scorecard — an open human step** (the user + one non-participant score independently, take-the-lower, per-character worst moment ≥4; agents never score; template `templates/acceptance-scorecard.md`). There is **no AI-generated sample film in this repo yet**; the production cycle's films stay in private archives (de-projectization red line).

## Documentation

| Document | Contents |
|---|---|
| [SKILL.md](SKILL.md) | Full workflow definition — model facts, billing, anti-drift doctrine, pipeline, acceptance gates (agent entry point; version single source) |
| [AGENTS.md](AGENTS.md) | Bridge for AGENTS.md-native hosts (same content map, lands in SKILL.md) |
| [CHANGELOG.md](CHANGELOG.md) / `docs/release-notes-v*.md` | History per version (released entries frozen; errata only) |
| [docs/release.md](docs/release.md) | Release discipline: pre-push checks, mirror sync checklist, facade rules |
| [templates/](templates/) | Prop timeline / dialogue-action order / world bible (fill-in ready) |
| [templates/zh/](templates/zh/) | Chinese versions of the templates |
| [tests/smoke_test.py](tests/smoke_test.py) | Zero-network, zero-credit smoke suite (50 legs) |
| [docs/official-snapshots/fetch.sh](docs/official-snapshots/fetch.sh) | Official-doc snapshot re-fetch + integrity report (12 refetchable + 1 local-only) |
| [fonts/README.md](fonts/README.md) | Bundled OFL fonts and their license sources |
| [ROADMAP.md](ROADMAP.md) | Future-release candidates |

## Disclaimer

- This project is **not affiliated with** Kuaishou Kling. "Kling" is used descriptively; all trademarks belong to their owners. Parameters are third-party independent measurements — platform rules prevail.
- Follow your platform's AI-content labeling rules when publishing; the workflow's copyright-settlement step (Step 6b) screens outputs but does not replace your own rights diligence.
- This repository currently contains **no AI-generated sample film**; all doctrine beyond the tagged official/measured facts is explicitly labeled with its evidence level — check the tags before relying.

## License

[MIT](LICENSE)
