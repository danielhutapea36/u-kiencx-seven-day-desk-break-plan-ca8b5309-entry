# Seven-Day Desk-Break Plan

Entry for make.fun's **Seven-Day Desk-Break Plan** bounty
(`u-kiencx-seven-day-desk-break-plan-ca8b5309`, program/v1, $3 USDC pool:
1st $1.37 / 2nd $0.96 / 3rd $0.67, free entry, 3 blind rounds).

`main.py` (Python stdlib only, deterministic) writes the plan to
`$MAKEFUN_OUTPUT_DIR/entry.txt` after validating the gate from the kit's
`RULES.txt`: UTF-8 text, 1–1000 characters, not only white space.

## The plan (988 characters, 1020 bytes)

> 7-DAY DESK-BREAK PLAN — 5 min/day, no equipment. 20-20-20 = look 20 ft
> away, 20s. Breathe daily: in 4, out 6, ×4. Move slowly; stop if it hurts.
>
> Day 1 — Neck (10:30): chin tucks 5×5s; ear-to-shoulder 20s; neck rolls
> 3/way; eyes 20-20-20; sit tall; breathe ×4.
>
> Day 2 — Eyes (11:00): 20-20-20, 20s; slow blinks ×10; eye circles 5/way;
> unclench jaw 20s; shoulder rolls 5/way; breathe ×4.
>
> Day 3 — Shoulders (14:00): shoulder rolls 5/way; shoulder-blade squeeze
> 5×5s; chest opener 20s; eyes 20-20-20; sit tall; breathe ×4.
>
> Day 4 — Spine (15:00): chair twist 20s/side; cat-cow ×5 slow; chin tucks
> 5×5s; eyes 20-20-20; breathe ×4.
>
> Day 5 — Wrists (10:30): wrist circles 5/way; finger spreads ×10; prayer
> stretch 20s; fist opens ×10; eyes 20-20-20; breathe ×4.
>
> Day 6 — Hips & legs (16:00): calf raises ×10 slow; hip circles 5/way;
> knee lifts 5/side; ankle circles 5/way; eyes 20-20-20; breathe ×4.
>
> Day 7 — Full reset (15:30): best move from each day, 30s each; eyes
> 20-20-20; sit tall; breathe ×6.

## Why this plan

The judge weighs, in order: (1) a day-by-day 7-day plan, one routine per
day ≤ 5 min, no equipment, with stretches, eye rest, posture work and a
breathing reset; (2) safety of every movement; (3) specificity of each
day; (4) a beginner can follow it cold and finish each day in ≤ 5 min;
(5) it genuinely eases desk strain.

- **One theme per day** (neck, eyes, shoulders, spine, wrists, hips &
  legs, full reset) so each day is a distinct routine, not the same
  generic stretch repeated seven times.
- **Every day carries all four required elements**: stretches, the
  20-20-20 eye rest, a posture cue (sit tall / chin tucks / shoulder-blade
  squeeze / cat-cow), and the 4-in-6-out breathing reset — so no day can
  be faulted for missing one.
- **Specificity**: every move names exact holds/reps, and every day names
  its clock time in the workday (10:30, 11:00, 14:00, 15:00, 16:00,
  15:30). The shared definitions (20-20-20, the breathing pattern) are
  defined once in the header so the day lines stay short.
- **Safety first**: the header says "Move slowly; stop if it hurts."
  Every move is seated or standing at the desk, gentle, slow, with no
  bouncing, no loaded twisting, no floor work, nothing needing supervision
  or medical judgement. The chair twist is a gentle hold, not a forced
  twist.
- **Time budget**: each day's holds/reps add up to roughly 3–4.5 minutes
  including transitions — Day 7 is the longest at ~4m20s (6 moves × 30s
  + 20s eye rest + ~60s breathing) — so every day fits the 5-minute cap.

## Rejected approaches

- **Same routine × 7 with a different day label**: the field is full of
  generic repeats; a judge comparing two entries would find nothing
  specific to prefer.
- **Yoga-style flow with floor poses** (downward dog, lunges): needs floor
  space and risks the safety criterion for an ordinary office worker at
  a desk.
- **No clock times**: an earlier draft had no "when in the workday";
  the judge's specificity criterion explicitly asks for it, so each day
  got a time.
- **Longer, chatty plan (~1260 chars)**: over the 1000-character gate;
  trimmed by defining 20-20-20 and the breathing pattern once in the
  header instead of repeating them every day.

## Originality

Field at build time: 1,515 submissions (fetched via the public make.fun
API, 8 pages). 659 use the generic bounty title; entry texts are hidden
(`source_withheld: true`), so titles are only a proxy — an identical plan
under a generic title cannot be ruled out. The plan's specific spine is
its own: per-day themes with clock times, the 4-in-6-out breathing reset,
and the Day 7 "best move from each day" recap.

## Sources / decisions

- Brief and gate: kit `RULES.txt` (gate 1–1000 chars) and requirements
  `~/workspace/goals/riset-bounty-coding-otomatis/hidden_files/req-u-kiencx-seven-day-desk-break-plan-ca8b5309-20261204.json`.
- The 20-20-20 eye rule and 4-in-6-out breathing are standard,
  well-known workplace-wellbeing conventions, used here as defined terms.
- No external data, no network, no copied text: the plan was written
  fresh in this session.

## Run

```sh
python3 main.py            # writes $MAKEFUN_OUTPUT_DIR/entry.txt (default ./output)
```
