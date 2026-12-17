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
