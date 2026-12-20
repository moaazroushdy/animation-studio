# Closa Layers & Character Motion — الليرز وحركة الشخصيات ببصمة Closa

Standing user order 2026-12-17: professional drawings, layered scenes,
character movement synced to the story, Closa fingerprint strongest, and
all storytelling skills present and well-employed for directing/explaining.
Builds on `closa-animation-only` (never lowers it).

## Closa fingerprint lock (strongest layer, never diluted)
- Gold C + ascending arrow on black; gold/black palette leads every frame:
  60% deep black world, 30% gold-lit materials/rim light, 10% accent
  (red #FF3B30 for danger/anger, amber #FFAA3C for triumph) — accent
  never outshines gold.
- One series = one character design + palette + line/render style, held
  word-for-word in every prompt/shot (style/cast/place locks).
- Professional illustration standard: clean construction, consistent
  proportions, readable silhouette at 168px, deliberate lighting/shadow,
  no crude code-drawn stand-ins presented as final.

## Layer stack (every shot declares its layers)
1. **L0 Background world** — place, depth, atmosphere; slowest parallax.
2. **L1 Midground props** — story objects the beat acts on.
3. **L2 Character rig** — hero/villain, rigged parts (head, torso, arms,
   legs, prop) so movement is articulated, not whole-image sliding.
4. **L3 Foreground FX** — particles, light streaks, speed lines, glow;
   fastest parallax, never covering faces/hands.
5. **L4 Text/captions** — safe zones only (x120–888, y288–1248;
   captions y990–1240), word-only Arabic shaping, one emphasis word.
Parallax rule: layers move at different rates on camera moves; a flat
single-plane image with zoom is NOT layered animation.

## Character movement synced to story beats
- Every beat = one seeable action: anticipation (wind-up) → action →
  follow-through/settle; squash/stretch and easing (no linear robot
  motion), arcs not straight lines, secondary motion (cloth, hair, prop).
- Motion reset every ~2s; longest still <=3s; image motion must land ON
  the narration beat (beat-sync-editing + narration-measured-cuts):
  the visual payoff frame hits with the spoken emphasis word.
- Emotion in body before face: posture, weight shift, hands tell the
  arc (defeat slump → suppressed tension → upright certainty).
- Flow lanes: last-frame chaining, character sheet + frame 0 first;
  code/2D lanes: rigged parts + motion-curves-gate easing checks.

## Storytelling skills — present and employed in directing
| Stage | Skill employed | Job in the film |
|---|---|---|
| Idea | roblox-story-system | strange-rule hook, weakness-saves, twist; uniqueness gate vs viral premises |
| Idea | animated-story-studio | true stories verified in 2 sources, narrator-only, style/cast/place locks |
| Script | viral-stickman-shorts | why/how beats, hook first line, shot every ~2s |
| Script/voice | emotional-voice-storytelling | emotion arc + voice-direction sheet per beat |
| Voice | egyptian-golden-announcer-voice + arabic-ai-voice-pronunciation | golden Egyptian delivery, audition hardest line, transcribe-back, garbled = veto |
| Packaging | viral-thumbnails + legendary-viral-shorts | counted title, 0–4 word hook, share trigger in-video, loop ending |
| Explaining | explainer / diagram-lane (when teaching a skill) | analogy + example + diagram per concept, layers carry the diagram |
Directing rule: name which storytelling skill drives each stage in the
plan; a skill parked as a file is not employed.

## Pipeline wiring
Idea (storytelling skills + uniqueness) → Script (beats = layered
actions, emotion arc) → Plan (layer stack + rig + locks declared) →
Render (parallax, rigged motion, beat-synced) → QC gate → Publish.
QC gate (all must pass):
- [ ] Layer stack present; parallax on camera moves; no flat zoom-only
- [ ] Character rig articulated; anticipation/follow-through visible
- [ ] Motion lands on narration beats; reset ~2s; still <=3s
- [ ] Professional drawing standard; silhouette readable at 168px
- [ ] Closa gold/black fingerprint leads; accent <=10%
- [ ] Story readable muted; storytelling skill named per stage
- [ ] Arabic voice/text gates pass (veto stands above score)

## Gate rules (skills/gate_rules.src.json)
- `closa.layers_required` = true
- `closa.parallax_required` = true
- `closa.rigged_character_motion` = true
- `closa.beat_synced_motion` = true
- `closa.fingerprint_gold_black_lead` = true
- `closa.storytelling_skill_per_stage` = true

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill-Climb Contract

Core mechanics: [skills/bounded-hill-climbing/SKILL.md](../bounded-hill-climbing/SKILL.md). Apply them to **Closa Layers & Character Motion — الليرز وحركة الشخصيات ببصمة Closa** — Closa Layers & Character Motion — الليرز وحركة الشخصيات ببصمة Closa
- **Candidates:** generate diverse edit/transition candidates differing by cut point, motion direction, sound bridge, rhythm, and information reveal; screen cheaply before expensive production/judging.
- **Objective (frozen before scoring):** comprehension 25, retention/state change 25, continuity 20, emotion 15, technical cleanliness 15.
- **Hard gates:** no still/dead gap beyond format limit; cuts on meaning/beat; no confusing camera chaos; captions/audio stay synced.
- **Evidence:** frame strip around cuts, motion QA, loudness/sync checks, muted and sound-on review; proposer and judge stay separate where feasible, with blind randomised pairwise finalists for subjective choices.
- **Budget:** micro = 3 candidates, beam 2, 1 refinement + 1 final round; standard = 5–8 screened to beam 3, max 2 refinement rounds here + max 3 final-whole rounds; deep only by explicit owner order with a written cap.
- **Refinement:** keep a diverse beam/Pareto set, change one lever at a time (declare coupled surfaces), accept only improvement above evaluator noise with no hard-gate/guardrail regression, and revert losers.
- **Stop:** target reached, 2 no-keep rounds, marginal gain inside noise/below threshold, evaluator disagreement dominates, or time/cost/render cap reached; one bounded bold jump only if budget remains.
- **Final whole:** watch the full sequence for rhythm, fatigue, and payoff timing; then run the repo final-whole climb before ship/publish.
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
