> **kling40 extension, v0.14.0.** Not vendored — this template is native to
> this repo (CLI-path hard cuts have no frame-carryover slots; continuity is
> a storyboard responsibility, see SKILL §4 Step 4 / Step 12).

# Segment Handoff Template

Fill one row **per segment boundary (hard cut)** at storyboarding time,
before any generation. At Gate A and at storyboard review, check the table
line by line. The matching description in the next segment's prompt must
**copy the cell text verbatim** — paraphrasing is how continuity breaks.
State changes (wet / damaged / costume change / injured) **never reset**:
keep them consistent with the prop-timeline state-variant table. Avoid
hard-cutting between the same shot size and the same angle (jump-cut feel).

| Boundary | Light direction / color temperature | Per-subject costume & state | Prop positions & holder | Positions / seating | Time & weather | Shot-size transition |
|---|---|---|---|---|---|---|
| S1→S2 | *key from window-left, warm 3200K* | *VP: same navy suit, dry; DEV1: jacket now off* | *cargo crate on table, held by VP* | *VP seated center, DEV1 standing right* | *dusk, indoor* | *MS → CU (size change, no jump cut)* |
| S2→S3 | | | | | | |

Rules:
1. One row per hard cut; every column gets a value — "same as before" is a
   drift invitation;
2. State changes carry forward and are never reset (see prop-timeline);
3. The next segment's prompt copies these cells **verbatim** (line-by-line,
   not summarized);
4. Shot-size transitions should change size or angle (avoid identical
   framing across a hard cut).
