---
name: film-style-library-99
description: Pick one of 99 code-made film styles (15 categories, indexed from Lemo-Opuscar) at film-plan / ad-directing stage, then direct it with our hook, fingerprint and QC rules. Load before choosing a look for any film, Short, documentary or ad.
---

# Film Style Library — 99 styles picker

Source: Lemo-Opuscar by Lemomo (LemoLab), https://github.com/lemomo-ai/lemo-opuscar — 29,678 stars, 99 styles in 15 categories, checked 2026-12-14. Each upstream style is a STYLE.md guide plus a demo film made entirely in code, no video model. Full name/folder index: `CATALOG.md` beside this file.

## Licence — read before copying anything
- Upstream docs (every STYLE.md) are **CC BY-NC 4.0**, with an added permission: you and your film team may read, copy and adapt them to make your own films, commercial included, and include adaptations in that film's project files.
- That permission does **not** cover republishing their docs in our public repos. So this skill carries only our own picker layer (names, categories, our directing rules) and links upstream. Never paste a STYLE.md here.
- Films you make are yours, commercial included, no credit required by upstream. Code upstream is MIT; demo films/stills CC BY 4.0 with exclusions (six voice tracks, Clawd). Credit when reusing their material: "Lemo-Opuscar by Lemomo (LemoLab)" + repo link + licence name/link + say if changed.

## How to use (design stage (05-design): lock the style in the character/design bible before motion)
1. **Story first, style second.** The style fixes texture, palette, type, motion, camera grammar and sound tone — never the story, hook or payoff.
2. **Pick by job, not taste.** Teaching -> Sketch & Board / Line Diagrams. Trust/evidence -> Edit & Documentary / Instruments & Evidence. Product hero -> 3D & Miniature (Glass Product Render) or Line Diagrams (Exploded Teardown). Emotion/memory -> Painting & Illustration. Sound-off hook -> Graphic & Type. Retention loop -> Games. Numbers -> Data & Maps.
3. **Shortlist 3, test Frame 0.** Render the same Frame 0 in 3 candidate styles; keep the one readable in under 1 second at phone size with the contest visible. One style per film; mixing styles mid-film breaks fingerprint.
4. **Install upstream for the guide.** `claude plugin marketplace add lemomo-ai/lemo-opuscar` then install, or clone the repo; read `styles/<folder>/STYLE.md` there. Styles are tuned for Claude Opus/Fable class models; other models may not reproduce them — verify with a test strip, never assume.
5. **Our rules still govern.** Frame-0 hook, named-recipient share trigger, recognizable fingerprint, state change every 2-5s, centering and safe zones, QC gates. A beautiful style that fails the gate is refused.
6. **Vertical adaptation.** Upstream demos are 16:9; for 9:16 re-stage: subject centered, captions in safe zone, nothing critical bottom-third or right rail. Re-check the style's texture at 1080x1920 before committing.
7. **Image-generator styles (✦).** Manga Panels, Text Flash Cuts, Comic History Cartoon need an image tool for characters; say so before promising the film. The other 96 are code-drawn.
8. **Make it ours.** After one successful film, record our variant (palette, type, motion tweaks) as a house style note in the film project — adapted for our film, not republished upstream text.

## Examples
- Supplement ad, trust angle: Broadcast News Package or Visual Investigation frame + our story arc; product shot from Glass Product Render language, natural size.
- Stickman Short, teaching a trait: Stick-figure Explainer or Chalkboard texture over our white-figure fingerprint — style serves the channel look, never replaces it.
- Documentary 16:9: Caption News / City Symphony pacing with sourced numbers on screen.
- Kafka/tech explainer: Dark Tech Keynote or Blueprint for mechanism scenes.

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill-Climb Contract

Core mechanics: [skills/bounded-hill-climbing/SKILL.md](../../skills/bounded-hill-climbing/SKILL.md). Apply them to **film-style-library-99** — Pick one of 99 code-made film styles 15 categories, indexed from Lemo-Opuscar at film-plan / ad-directing stage, then direct it with our hook, fingerprint and QC rules. Load before choosing a look for any film, Short, do
- **Candidates:** generate diverse design candidates differing by concept, hierarchy, layout, type/colour, density, component states, and motion; screen cheaply before expensive production/judging.
- **Objective (frozen before scoring):** task comprehension 25, hierarchy 20, usability 20, trust/action 15, aesthetics/signature 10, RTL/accessibility 10.
- **Hard gates:** console clean; no overflow; contrast/focus/targets pass; all states designed; Arabic/RTL intact.
- **Evidence:** same-content mobile/desktop screenshots, task flow, deterministic checks, blind pairwise finalists; proposer and judge stay separate where feasible, with blind randomised pairwise finalists for subjective choices.
- **Budget:** micro = 3 candidates, beam 2, 1 refinement + 1 final round; standard = 5–8 screened to beam 3, max 2 refinement rounds here + max 3 final-whole rounds; deep only by explicit owner order with a written cap.
- **Refinement:** keep a diverse beam/Pareto set, change one lever at a time (declare coupled surfaces), accept only improvement above evaluator noise with no hard-gate/guardrail regression, and revert losers.
- **Stop:** target reached, 2 no-keep rounds, marginal gain inside noise/below threshold, evaluator disagreement dominates, or time/cost/render cap reached; one bounded bold jump only if budget remains.
- **Final whole:** verify the whole flow in the real browser/device sizes, including empty/error/loading states; then run the repo final-whole climb before ship/publish.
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
