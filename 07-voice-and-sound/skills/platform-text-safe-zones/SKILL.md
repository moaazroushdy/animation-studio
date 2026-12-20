---
name: platform-text-safe-zones
description: Where on-screen text, captions, hooks, disclaimers, logos and CTAs may sit on 9:16 video per platform (TikTok, YouTube Shorts, Facebook/Instagram Reels) with pixel safe zones, overlay templates and a QC gate. Mandatory whenever a video carries burned text. Sister skills: arabic-video-typography (glyphs/fonts), arabic-ai-voice-pronunciation (spoken Arabic).
---

# Platform Text Safe Zones — أماكن الكلام على الفيديو

**Pipeline gate (mandatory):** if a video contains ANY burned text (hook, caption,
subtitle, disclaimer, price, logo, CTA), this skill runs at plan stage (layout
coordinates locked before render) and at QC stage (overlay check on frames).
No text element ships outside the safe box of its target platform. Cross-posted
video uses the MASTER box (intersection of all platforms).

## Official safe zones, 1080×1920 (checked 2026-12-15)

Platforms publish safe zones for ADS; organic UI overlays sit in the same
places (minus ad CTA), so ad templates are the safe working spec. Interfaces
change without notice — re-verify before a large run, preview in-app always.

| Platform | Top clear | Bottom clear | Left | Right | Safe box |
|---|---|---|---|---|---|
| TikTok In-Feed (official template 720×1280 ×1.5) | 240 | 660 | 120 | 120; **300 from y=840 down** (button column x780–960) | x120–960, y240–1260; below y840 x≤780 |
| YouTube vertical/Shorts ads (Google diagram) | 288 | 672 | 48 | 192 | x48–888, y288–1248 |
| Meta FB/IG Reels (14%/35%/6%) | 269 | 672 (**768 with disclaimer**) | 65 | 65; right column x≥853 unsafe in lower 40% | x65–1015, y269–1248 (y≤1152 with disclaimer) |
| **MASTER cross-post (use this by default)** | **288** | **672** | **120** | **300 below y840** | **x120–888, y288–1248; below y840 x120–780** |

What covers what: top = tabs/search/status; right rail = avatar, like, comment,
save, share, sound disc; bottom = username, title/caption, sound, progress bar,
ad CTA. Long post captions shrink the zone further — keep post caption short.

## Layout coordinates (MASTER, 1080×1920) — lock before render
Text column is **left-of-centre: centre x≈450, not 540** (right rail eats the rest).
Arabic RTL text starts from the right, so the right rail is doubly dangerous.

| Element | Box (x, y) | Size |
|---|---|---|
| Hook/headline (frame 0) | x140–760, y300–560 | 84–120px ExtraBold, ≤4 words/line, 2 lines max |
| Face/eyes | y560–900, x140–760 | never under caption block |
| Disclaimer pill (persistent) | x140–760, y880–970 | 36–44px, white 90% on black 55% pill |
| Captions (burned) | x140–760, **y990–1240** | 60–80px bold, ≤25 chars/line Arabic, 2 lines |
| Lower-third name | x140–700, y760–860 | 48–60px |
| Price/CTA chip | x140–700, y300–420 or above captions | 64–84px, never right rail |
| Logo/watermark | x140–360, y300–420 | small, quiet; never bottom/right |

**Correction of earlier guidance:** captions at y1240–1480 sit UNDER platform
UI (bottom clear starts y1248). Captions must END by y1240. Disclaimer never
in bottom strip; above captions or top-safe pill.

## Typography rules (essence: Bringhurst, Lupton, Ruder, Hochuli, Santa Maria)
- Hierarchy by size/weight/space, one message per zone: hook > caption > disclaimer.
  If everything shouts, nothing reads (Lupton: hierarchy is the message order).
- Grid first (Ruder/Müller-Brockmann): fixed text column x140–760, baseline
  rhythm, same position every caption — eye should not hunt (Hochuli: detail
  serves legibility; consistency is invisible quality).
- Measure: line length by characters not width (Bringhurst); Arabic vertical
  ≈25 chars/line, ≤2 lines (BBC vertical: 3 max, line height 3.9–4.5% of
  frame height ≈75–86px; Netflix Arabic: 42 chars landscape, 20 cps).
- Reading speed ≤20 cps Arabic, ≥0.83s per cue, sync to approved voice take.
- Contrast ≥4.5:1 (WCAG AA): white + 6–8px black stroke and/or 60–70% black
  box. One accent colour for the key word only. Test on brightest frame.
- Fonts/glyphs/RTL shaping: `arabic-video-typography` (full-glyph fonts,
  letter-spacing=0, split by words never letters, no emoji in burned text).
- Phone test: readable at ~6cm width / quarter-scale thumbnail, no zoom.

## Overlay templates + QC
- `templates/safe-zone-master-1080x1920.svg` (+ tiktok/youtube/meta variants):
  lay over any frame in editor/QC; red = covered, green = master safe box.
- `qc_safe_zones.py boxes.json` — validates every text box {name,x,y,w,h}
  against MASTER (or --platform tiktok|youtube|meta); exit 1 on violation.
- QC gate checklist: overlay on frame 0 + every caption change + disclaimer
  frame; no text in red; caption ends ≤y1240; disclaimer readable phone-size;
  glyph check per arabic-video-typography; in-app preview before publish.

## Sources (essence, checked 2026-12-15)
TikTok In-Feed safe-zone template (official file, measured ×1.5); Google Ads
vertical safe-zone diagram; Meta Ads Guide Reels 14/35/6 + disclaimer 40%;
BBC Subtitle Guidelines (vertical lines/size); Netflix Timed Text Arabic
(42 chars, 20 cps); Bringhurst *Elements of Typographic Style*; Lupton
*Thinking with Type* / *Type on Screen*; Ruder *Typographie*; Hochuli
*Detail in Typography*; Santa Maria *On Web Typography*. Own words; numbers
are platform-published or measured from platform files, labelled as such.

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill-Climb Contract

Core mechanics: [skills/bounded-hill-climbing/SKILL.md](../../../skills/bounded-hill-climbing/SKILL.md). Apply them to **platform-text-safe-zones** — Where on-screen text, captions, hooks, disclaimers, logos and CTAs may sit on 9:16 video per platform TikTok, YouTube Shorts, Facebook/Instagram Reels with pixel safe zones, overlay templates and a QC gate. Mandatory whe
- **Candidates:** generate diverse voice/audio candidates differing by performer/voice, emotion direction, pace, pause map, music/SFX, and mix; screen cheaply before expensive production/judging.
- **Objective (frozen before scoring):** intelligibility 30, emotion fit 25, dialect/pronunciation 20, rhythm 15, mix/loudness 10.
- **Hard gates:** Egyptian dialect where required; no meaning-changing pronunciation error; gender/character match; no music unless ordered/appropriate.
- **Evidence:** hardest-line audition, transcribe-back, loudness/true-peak, first-3s and closing listen; proposer and judge stay separate where feasible, with blind randomised pairwise finalists for subjective choices.
- **Budget:** micro = 3 candidates, beam 2, 1 refinement + 1 final round; standard = 5–8 screened to beam 3, max 2 refinement rounds here + max 3 final-whole rounds; deep only by explicit owner order with a written cap.
- **Refinement:** keep a diverse beam/Pareto set, change one lever at a time (declare coupled surfaces), accept only improvement above evaluator noise with no hard-gate/guardrail regression, and revert losers.
- **Stop:** target reached, 2 no-keep rounds, marginal gain inside noise/below threshold, evaluator disagreement dominates, or time/cost/render cap reached; one bounded bold jump only if budget remains.
- **Final whole:** check voice against picture beats, captions, emotion arc, and ending; then run the repo final-whole climb before ship/publish.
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
