> **Vendored from kling45-workflow @ 25e3086 (v1.2.1), 2026-12-29. 新增「Subject anchoring for non-character subjects」一节（本仓 §4 类型适配表的模板化：产品/场景/非人主体锚定字段）；其余逐字节一致。**

# World Bible Template

Fill in once per project, then copy **verbatim** into every generation prompt. Canon wording admits no synonyms — models drift on paraphrase. Appearance-text exception [FIELD 12-30]: appearance wording may be omitted, or if written must match the canonical reference photo item by item (measured: prompt text inconsistent with the reference photos biases the anchoring; writing appearance text per se was never proven harmful). 简体中文：[zh/world-bible-template.md](zh/world-bible-template.md)

Example values come from a fictional demo project (*Star Courier* — courier on an outpost base); replace with your own.

## A0 · Palette & render style (exact values, not adjectives)

- Render: `3D stylized CG / 2D hand-drawn / photoreal`
- Sky zenith: `#1B3A6B indigo` → Horizon: `#FF8C42 signal orange`
- Key light: `cold white floodlight, 6500K`
- Forbidden: `warm daylight yellows, saturated red`

## A1 · Landmarks

A landmark identifiable in every shot: `twin comm towers with red beacon lights` — never omitted for composition.

## A2 · Structures / vegetation (form-uniqueness)

One structure type: `rusted solar-panel arrays`; ground: `iron-gravel sand with abandoned pipes`.

## A3 · Light

`Cold top light + ground strip reflections; dust motes visible only in backlight`.

## A4 · Atmosphere rules

Allowed: `thin ground-level dust haze for depth layering`. Forbidden: `thick fog filling the midground`.

## A5 · Three-layer depth (QC hard gate)

Far = `comm towers / ring belt`; mid = `subject + terrain`; near = `gravel / pipe details`. Missing any layer = fail.

## Subject canon table

| Subject | Canon wording (verbatim into prompts) | Uniqueness bans | Banned words (drift evidence) |
|---|---|---|---|
| *rusty sentry mech* | *"rust-orange plated mech body + cyan single-eye scan band; cyan appears only in the eye band"* | no all-body glow, no humanoid face, tracks never vanish | "robot" (renders as a clean humanoid) |
| *courier Ace* | *"silver-grey courier uniform, blue ring badge on chest, black gloves; same uniform throughout"* | no costume change, no age drift | "astronaut" (renders white spacesuit) |

**No synonyms.** If a subject has a unique signature color ("cyan only in the eye band"), also write "X appears only in Y" + "never all-body X" — otherwise the model spreads the accent color across the whole body.

**Head-count & co-presence**: exact count per shot; mirrors/water: "exactly 1 person + their reflection, no second pair of hands".

## Subject anchoring for non-character subjects (kling40 extension)

kling40 covers all genres beyond dialogue drama — when the film's repeating subjects are **products, scenes, or non-human characters**, the canon table anchors those the same way faces are anchored: logo distortion / packaging drift / bottle-proportion skew fail exactly like face drift (§4 type adaptation table).

| Subject type | Reference (replaces the character sheet) | Canon wording must pin | Re-anchor cadence |
|---|---|---|---|
| *product* | multi-angle packaging shots (front / side / detail) | same logo, packaging layout, proportions; "X appears only on the packaging face" | every shot |
| *scene / empty shot* | environment stills (wide + one detail) | landmark + ground/material wording verbatim; cross-segment continuity rides on the same reference images | every segment |
| *non-human character (pet / mascot / robot)* | multi-angle subject reference shots | shape features + accessories; count via `EXACTLY <N> SUBJECTS` (N counts non-human subjects) | every shot |

Brand / on-package text: in-generation brand text distorts easily — prefer post overlay; the third-party IP ban does not apply to your own trademark, but platform auto-scan may still flag it [UNVERIFIED] → run the 3s probe first.

## B2 · Costume & prop canon (must match the prop timeline table)

- `silver-grey courier uniform / matte-silver alloy crate (blue ring indicator light) / black gloves` — replace with your own; one canon entry per recurring costume/prop, no synonyms.

## C · Hard rules (numbered; QC checks each)

1. Palette lock across the film; 2. atmosphere rules as written; 3. form-uniqueness; 4. three-layer depth = QC hard gate; 5. approved in-frame deviations persist, never re-rolled; 6. cross-scene carried items named explicitly; 7. BGM decided by the user, never the agent.

## D · Exempt on-screen text

Register every string allowed on screen (e.g. countdown digits). Unregistered = no on-screen text. Model-generated (Chinese) text is always garbled — titles go through post-rendered PNG + overlay.

## E · Prop timeline

Reference [prop-timeline-template.md](prop-timeline-template.md) — its canon column must match this file's B2 section.
