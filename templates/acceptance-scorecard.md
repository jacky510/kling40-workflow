# Acceptance Scorecard — production-cycle path

> **kling40 extension, v0.18.0.** Not vendored — native to this repo.
> The scoring standard itself (1–5 anchors, per-character full-film worst
> moment ≥4, two independent reviewers taking the lower score) is **frozen**
> and defined in SKILL §4 "production-cycle acceptance path"; this file is its
> recording sheet. Filling and archiving this sheet is an **open human step**:
> the user and one non-participant score — agents never score, never
> self-grant, and must not fill any cell of this sheet.

Film / production cycle: ____________　Date watched: ____________
Declared cast count: ____　Total duration: ____　Resolution / aspect: ____
Reviewer A (the user): ____________　Reviewer B (non-participant): ____

**Method (one line)**: watch the full film; at each sample point AND at the
full-film worst moment, compare each character side by side against their
canonical portrait (定妆照) and score 1–5. Only the **full-film worst moment**
row decides (the opening / middle / end rows are observation records).

## Per-character scores

| Character | Opening | Middle | End | Full-film worst moment (describe it) | Reviewer A (1–5) | Reviewer B (1–5) | Lower of the two |
|---|---|---|---|---|---|---|---|
| 角色A *(example row)* | 5 | 4 | 4 | *e.g. hairline slightly off at 00:42* | 4 | 4 | **4** |
| 角色B | | | | | | | |
| *(one row per character)* | | | | | | | |

Anchor definitions (frozen — verbatim from SKILL §4): **5** = same person, no
visible difference; **4** = same person overall, slight differences on close
look (hairline/accessory level), recognizable at a glance; **3** = visible
difference at a glance (face shape or hairstyle off), still identifiable as
the same character; **2** = severe drift, side-by-side needed to confirm the
same person; **1** = different person or blended faces.

## Verdict

| Item | Reviewer A | Reviewer B | Lower of the two | Verdict |
|---|---|---|---|---|
| Worst「lower」score across all characters (the deciding number) | | | ____ | **≥4 → PASS · <4 → FAIL** |

Rules:

1. The deciding number = min over characters of the lower reviewer score on
   the full-film worst-moment row. Sample-point rows never decide.
2. Reviewers score independently — no discussion until both sheets are
   archived; the lower of the two scores is the recorded value.
3. A PASS verdict + the production-cycle evidence archive are the two
   prerequisites for bumping the repo to v1.0 (SKILL §4). A FAIL verdict is a
   documented failure mode — record it as such; do not re-score silently.
4. Archive the completed sheet with the production-cycle evidence. Agents
   must not fill, simulate, or pre-fill any score in this sheet.
