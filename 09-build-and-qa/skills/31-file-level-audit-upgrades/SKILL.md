---
name: 31-file-level-audit-upgrades
description: Upgrades from file-level audit of 713 video-skill repos (42,038 skill/pipeline/QC files read) — texture/lighting, sound mix/master, acting, approval + cold-audience tests, publishing package, scene types, rights ledger, derivatives. QC gate 16.
---
# 31 — File-Level Audit Upgrades (QC Gate 16)
Evidence: `research/file-level-audit-713.md`. Own-words essence only; no external code/text copied.

## Visual richness (restraint rules)
- Texture: one grain/paper/halftone layer max, opacity low enough that text contrast still passes; texture never behind captions.
- Lighting/depth: one key light direction per scene, soft shadow under hero, depth-of-field blur only on background layer; hero stays sharp.
- Particles: event-tied only (celebration, impact, magic), ≤1s bursts, never continuous confetti over explanation.
- Masking/matting: clean edges checked at 200% zoom on proof frame; no halo/fringe on hero or product.

## Sound chain (before loudness gate)
Order: de-noise → de-click/de-ess → EQ presence → compression → music/SFX ducking under voice (-12dB min) → limiter → loudness/true-peak measure. Sound design: whoosh on travel, impact on landing, riser only before payoff; silence beat before reveal. Emotion/prosody direction per line (SSML/tags where engine supports), verified by transcribe-back.

## Acting
Face: blink every 2-4s, brows/mouth change with emotion beat, gaze follows hero token. Gesture: point at the element being named, hands rest otherwise. Eye contact with camera only at hook, question, CTA.

## Approval + audience tests (gate 16, all recorded)
1. Proof-frame approval before full render (style, character, text zones).
2. Cold-audience 5-second test: stranger states topic + promise from first frame/5s, else rework hook.
3. Silent test: story understandable muted (captions + visual events carry meaning).
4. First-frame test: works as thumbnail/cover at 168px, 0-4 word hook, no title duplication.

## Publishing package (delivered with every video)
Title promise ≤8 words + 2 alternates, description with chapters/timestamps + sources, tags/keywords from trend brief, pinned-comment question, end-screen/next-video link plan, posting slot rationale, aspect variants (16:9 master + 9:16 + 4:5/1:1 safe crops checked, not blind center-crop).

## Scene types library
Screen recording (cursor zoom + highlight ring, hide private data), code animation (typing + syntax highlight, one line focus), map animation (route draw + pin drop), comparison split-screen (same scale both sides), countdown/timer only when time is the story.

## Editing moves
Silence removal with 80-120ms breath kept; jump cuts only on energy beats, never mid-word; speed ramp into/out of hero action, normal speed on explanation. Captions: burn-in for feed + SRT sidecar; reading speed ≤17 chars/sec Arabic, max 2 lines, word-timed.

## Rights ledger (extends skill 29)
Every font, music track, stock clip, image: source, license, attribution needed, expiry. No ledger row = asset not used.

## Derivatives (after master passes QC)
Scene detection + highlight extraction for Shorts/clips, repurpose pack (vertical clip, quote card, audiogram for podcast), batch/programmatic variants only from approved template + data, each variant re-checked by gate 16 tests 2-4.

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill-Climb Contract

Core mechanics: [skills/bounded-hill-climbing/SKILL.md](../../../skills/bounded-hill-climbing/SKILL.md). Apply them to **31-file-level-audit-upgrades** — Upgrades from file-level audit of 713 video-skill repos 42,038 skill/pipeline/QC files read — texture/lighting, sound mix/master, acting, approval + cold-audience tests, publishing package, scene types, rights ledger, de
- **Candidates:** generate diverse production/QC candidates differing by workflow, check order, evidence capture, threshold, and repair lever; screen cheaply before expensive production/judging.
- **Objective (frozen before scoring):** defect detection 35, false-alarm control 20, speed/cost 15, evidence quality 15, learning value 15.
- **Hard gates:** hard gates cannot be averaged away; no fake scores; calibrated probability only; final artifact verified in real environment.
- **Evidence:** frame/evidence strip, gate ledger, before/after metrics, calibration log; proposer and judge stay separate where feasible, with blind randomised pairwise finalists for subjective choices.
- **Budget:** micro = 3 candidates, beam 2, 1 refinement + 1 final round; standard = 5–8 screened to beam 3, max 2 refinement rounds here + max 3 final-whole rounds; deep only by explicit owner order with a written cap.
- **Refinement:** keep a diverse beam/Pareto set, change one lever at a time (declare coupled surfaces), accept only improvement above evaluator noise with no hard-gate/guardrail regression, and revert losers.
- **Stop:** target reached, 2 no-keep rounds, marginal gain inside noise/below threshold, evaluator disagreement dominates, or time/cost/render cap reached; one bounded bold jump only if budget remains.
- **Final whole:** verify the shipped/published whole and feed measured outcomes into the next climb; then run the repo final-whole climb before ship/publish.
- **Ledger:** record candidate, lever, evidence, score, gates, cost, keep/revert/beam decision, and next hypothesis in the repo hill-climb ledger.
- **Viral Front Gate:** before production, this skill inherits Stage 0 seed/persona, demand, one promise, packaging/opening, retention, share/save, emotion, and score/gate; no script/render before pass or logged owner override.

<!-- incomplete-list-open-loop:v1 -->
## Incomplete-List Open Loop (owner order 2026-12-19)
Where a list/table/checklist genuinely fits, consider the empty-table
retention pattern (`skills/incomplete-list-open-loop/SKILL.md`): Frame 0
shows a titled incomplete table/list/scale with named rows, muted-readable
(topic + stakes + open question in 2s, presentation-opening and
process-first compatible); rows fill one by one on beats, strongest/verdict
row last, completed table held at the end. Adaptation here: verdict/evidence table fills on story beats; strongest row last.
Declare row count + fill times in the brief/plan; every promised row paid
off, no fake/padded rows, safe-zone/168px readability, SFX or deliberate
silence per row fill. Bounded hill-climb tournament on list title, row
order, fill timing; measure stayed/VVSA, APV/completion, rewatch, share/save
vs comparable work, one variable per test. Evidence: Logan Forsyth breakdown
(8.3M -> 43.9M creator-reported repost example, not controlled proof).

<!-- hook-taxonomy-mandatory:v1 -->
## Hooks Mandatory (owner order 2026-12-20)
Every video/output here MUST pass the hook gate
(`skills/hook-taxonomy-mandatory/SKILL.md`, 36 hook types:
anticipation, fake-out, danger, curiosity gap, incomplete list,
process-first, before/after, impossible number, villain, confession,
wrong-answer, countdown, comparison, shock, question, pattern
interrupt, audio/text hooks, and more). No script/render without
declared hook: types, source scene, Frame 0, 0-4 word text, first
line, first sound, open question, stakes, partial/full payoff times.
STORY LAW: open at the MOST EXCITING scene (cold open / in medias
res), withhold its outcome, then rewind/continue and return to that
scene for payoff; never setup/greeting/logo/title/definition first.
Muted 2s: topic+stakes+question. Hill-climb 5-8 hook TYPES -> beam 3
-> blind pairwise; partial payoff ~25%, re-hook 40-60%, full payoff +
callback. Adaptation here: most-exciting-scene cold open for stories; anticipation/fake-out/danger where they fit; wisdom/verdict as payoff. Truth/Arabic veto;
measure VVSA/stayed + APV/completion, predicted vs realised logged.
Evidence: Sam Foundation reel anticipation/fake-out/danger (creator
claim, lead-magnet engagement, not proof); no hook guarantees virality.
