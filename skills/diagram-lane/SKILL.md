# Diagram Lane — مخططات حية

> Original consolidated skill written for Moaaz's stack (2026-12-17, Adoption Phase A). Ideas reimplemented in own wording; no code/text copied from sources. Arabic hard veto applies wherever Arabic voice/text appears: garbled pronunciation or broken shaping rejects the piece regardless of score.

**Attribution:** ythx-101/live-panel-skill (MIT) + lazypay/Archscribe (MIT) + manim skills (adithya-s-k/manim_skill MIT; awesome-skills/manim-skill MIT) consolidated.

## When to use
Architecture/system/math diagrams for decks and explainers (Kafka, backend, finance, physics).

## Workflow
1. Spec-first: diagram defined as data (nodes, edges, labels, flow order) in JSON/code; renderer draws from spec so the diagram is editable, diffable and re-renderable.
2. Two looks, chosen per audience: LIVE-PANEL (packets on wires, ticking counters, scrolling log — systems feel alive) vs HAND-DRAWN (paper/neon sketch, editable source export). Math/mechanism accuracy goes to a Manim-style lane.
3. Animation follows explanation order: element appears when spoken, flow animates in causal direction, counters tick to real values from the spec.
4. Verification: frame-diff/overflow check (no label collisions, nothing clipped), replay-identical render, output contract checked (MP4/GIF/HTML/editable source as promised).
5. Honesty: diagram values are real or labelled illustrative; a packet animation must not imply throughput/latency the system does not have.

## Gates (non-negotiable)
- Static SVG wires are the fallback, not the default, when the concept is flow over time.
- Arabic labels typeset deterministically with shaping check; code/identifiers stay LTR inside RTL labels.

## Integration
- Runs inside existing pipelines (studio / explainer / presentation) at the named stage; it adds a lane/gate and lowers no existing rule.
- Verify output with `mp4-qa-checker` where video is produced; record evidence (report/strip/diff) in the project file.

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill-Climb Contract

Core mechanics: [skills/bounded-hill-climbing/SKILL.md](../bounded-hill-climbing/SKILL.md). Apply them to **Diagram Lane — مخططات حية** — Original consolidated skill written for Moaaz's stack 2026-12-17, Adoption Phase A. Ideas reimplemented in own wording; no code/text copied from sources. Arabic hard veto applies wherever Arabic voice/text appears: garbl
- **Candidates:** generate diverse explanation candidates differing by cold open, analogy, example, diagram, sequence, and interaction; screen cheaply before expensive production/judging.
- **Objective (frozen before scoring):** comprehension 35, retention 25, relevance/benefit 20, visual clarity 10, action/next step 10.
- **Hard gates:** topic + stake + question early; no title/agenda-first opening; facts sourced; Arabic/RTL correct where used.
- **Evidence:** timed outline, diagram contact sheet, comprehension questions, presenter/audience read; proposer and judge stay separate where feasible, with blind randomised pairwise finalists for subjective choices.
- **Budget:** micro = 3 candidates, beam 2, 1 refinement + 1 final round; standard = 5–8 screened to beam 3, max 2 refinement rounds here + max 3 final-whole rounds; deep only by explicit owner order with a written cap.
- **Refinement:** keep a diverse beam/Pareto set, change one lever at a time (declare coupled surfaces), accept only improvement above evaluator noise with no hard-gate/guardrail regression, and revert losers.
- **Stop:** target reached, 2 no-keep rounds, marginal gain inside noise/below threshold, evaluator disagreement dominates, or time/cost/render cap reached; one bounded bold jump only if budget remains.
- **Final whole:** test the full timed explanation for understanding, fatigue, and final action; then run the repo final-whole climb before ship/publish.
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
