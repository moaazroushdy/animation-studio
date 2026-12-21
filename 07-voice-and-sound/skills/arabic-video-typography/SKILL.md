---
name: arabic-video-typography
description: Arabic on-screen text for video done right — full-glyph fonts, RTL shaping, caption size/safe zones, disclaimer placement, glyph-box QC. Use for any Arabic caption, title, lower-third or disclaimer burned into video. Sister skill: arabic-ai-voice-pronunciation (spoken Arabic); together they are the Arabic Quality System.
---

# Arabic Video Typography — الكتابة العربية على الفيديو

**Arabic Quality System (نظام جودة العربي):** this skill owns *written* Arabic on screen;
`arabic-ai-voice-pronunciation` owns *spoken* Arabic. Every Arabic video passes BOTH gates:
voice gate (pronunciation/tashkeel/transcribe-back) + typography gate (this file).
Cross-reference each other in every repo; never ship one without checking the other.

## Why text breaks (observed failures, 2026-12-14 ads)
Tiny captions, microscopic disclaimer, tofu boxes □, disconnected letters.
Causes: Latin-first font without Arabic glyphs, no shaping engine, letter-spacing,
emoji/symbols outside font coverage, text placed in platform UI zones.

## Fonts — full glyph coverage only
- **Captions/UI:** IBM Plex Sans Arabic, Noto Kufi Arabic, Tajawal Medium/Bold.
- **Headlines/hook:** Cairo ExtraBold/Black, Tajawal ExtraBold, Almarai ExtraBold.
- **Elegant/editorial:** El Messiri, Amiri (never tiny).
- All SIL OFL (Google Fonts). Verify coverage before render: Arabic block
  U+0600–U+06FF minimum; if pipeline pre-shapes, also presentation forms
  U+FB50–U+FDFF + U+FE70–U+FEFF. Check every character of the actual string
  against the font cmap (fontTools) — any missing glyph = tofu box = FAIL.
- **No emoji in burned captions** unless a color-emoji font is verified in the
  render path; emoji is the #1 tofu source. Put emoji in post caption/comment only.
- Arabic reads smaller than Latin at same size: set Arabic **10–15% larger**.

## Shaping — non-negotiable
- Complex-script engine only: HarfBuzz (Chromium/Pango/Skia/Pillow+raqm), CoreText,
  DirectWrite, or NLE with Arabic support on. Never draw Arabic char-by-char.
- Base direction explicit RTL (`direction: rtl` / `dir="rtl"`), never auto-detect
  when digits/punctuation/Latin are present. Isolate Latin/number runs (`<bdi>`).
- **letter-spacing = 0 always** (tears joins). No uppercase transform. Ligatures on.
- Animate/split **by words, never letters**. Wrap at word/phrase boundaries only.
- Line-height ≥1.5 (≥1.6 with harakat); padding ≥0.25em vertical in any mask/box
  or dots/diacritics clip. Arabic punctuation: ، ؟ ؛ — test ؟ and % position.
- One numeral system per video (123 or ١٢٣), font must contain it.

## Size floors (1080×1920 vertical)
- Hook/headline: 84–120px bold. Caption: **60–80px** (≈3.9–4.5% frame height
  per BBC vertical guidance; short-form may go bigger for ≤6 words).
- Disclaimer/legal: **≥32–36px**, never below; if it doesn't fit, shorten text,
  don't shrink font. Constant size across the video — split lines, don't auto-shrink.
- Line length: ≤42 chars (Netflix Arabic), vertical practical ~25 chars/line,
  max 2 lines. Reading speed ≤20 cps Arabic (Netflix), ≥1s per caption.
- Legibility test: view frame at phone width (~6cm) / quarter-scale thumbnail.

## Placement & safe zones (1080×1920)
- Captions: center x, baseline zone **y 1240–1480**; keep clear of right rail
  (x>900 lower half), bottom UI (y>1600: description/progress), top UI (y<220).
- Disclaimer: directly under captions on its own pill, **y≈1500–1580**, readable
  but quiet: 34px, white 90% on black 55% pill. Never in bottom UI strip,
  never over product/face/price. If shot is busy at bottom, move both up together.
- Contrast ≥4.5:1 (WCAG AA): white text + black stroke 6–8px at 1080 wide
  and/or 60–70% black box. One accent color for key word only.

## QC gate — glyph & frame check (mandatory)
1. cmap check: every char in every caption/disclaimer exists in chosen font.
2. Render 1 frame per caption; inspect at 100% and phone size: letters joined,
   order RTL, no □, no clipped dots/harakat, punctuation correct side.
3. Safe-zone overlay check (right rail + bottom UI simulated).
4. Disclaimer readable at phone size without zoom; placement not over product.
5. Sister gate: spoken line matches caption text; pronunciation per
   `arabic-ai-voice-pronunciation`.

## Timing, karaoke, burned vs SRT
- Captions sync to the **approved voice take** (ASR word timings of that take,
  human-corrected), never to the script alone — takes drift. Sister skill §8
  produces the transcript; this skill consumes it.
- Karaoke highlight follows spoken order (right to left) by word color/box;
  never split glyphs or insert spaces. If a tool breaks joins, disable karaoke
  for Arabic and use clean cues.
- Burned-in for Shorts/Reels/TikTok; also upload SRT/VTT (UTF-8,
  `HH:MM:SS,mmm`) where supported (YouTube). Disable platform auto-captions
  when burned captions exist, where allowed (double text).
- Caption spelling is standard/readable dialect; phonetic voice hacks
  (ينطأ، أُدّامك) never appear on screen — they live in `voice.txt` only.

## Sources (essence, accessed 2026-12-15)
- BBC Subtitle Guidelines / Netflix Timed Text (Arabic): 42 chars, 2 lines,
  20cps, vertical line-height 3.9–4.5%.
- Arabic motion typography practice: word-level animation, no letter-spacing,
  RTL isolation, line-height ≥1.5, Cairo/Tajawal/Plex Arabic choices.
- Quranic typography reference: HarfBuzz shaping, size floors 4.5–7% (9:16),
  wrap at phrase boundaries.
- Font coverage studies: Noto Sans Arabic / IBM Plex Sans Arabic fullest glyph
  sets; Cairo/Tajawal lighter subsets — verify per string.

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill-Climb Contract

Core mechanics: [skills/bounded-hill-climbing/SKILL.md](../../../skills/bounded-hill-climbing/SKILL.md). Apply them to **arabic-video-typography** — Arabic on-screen text for video done right — full-glyph fonts, RTL shaping, caption size/safe zones, disclaimer placement, glyph-box QC. Use for any Arabic caption, title, lower-third or disclaimer burned into video. Sis
- **Candidates:** generate diverse text/script candidates differing by angle, wording, structure, rhythm, typography, and call to action; screen cheaply before expensive production/judging.
- **Objective (frozen before scoring):** clarity 30, audience fit 25, retention/persuasion 20, correctness 15, readability/safe-zone fit 10.
- **Hard gates:** correct Arabic shaping/RTL; selective tashkeel only; no broken glyphs; claims truthful; text inside safe zones.
- **Evidence:** rendered-frame glyph check, read-aloud/transcribe-back where spoken, safe-zone overlay, blind pairwise; proposer and judge stay separate where feasible, with blind randomised pairwise finalists for subjective choices.
- **Budget:** micro = 3 candidates, beam 2, 1 refinement + 1 final round; standard = 5–8 screened to beam 3, max 2 refinement rounds here + max 3 final-whole rounds; deep only by explicit owner order with a written cap.
- **Refinement:** keep a diverse beam/Pareto set, change one lever at a time (declare coupled surfaces), accept only improvement above evaluator noise with no hard-gate/guardrail regression, and revert losers.
- **Stop:** target reached, 2 no-keep rounds, marginal gain inside noise/below threshold, evaluator disagreement dominates, or time/cost/render cap reached; one bounded bold jump only if budget remains.
- **Final whole:** check words with visuals, voice, timing, and platform overlays together; then run the repo final-whole climb before ship/publish.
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

<!-- text-placement-reel-2026-12-21 -->
## Text Placement — أماكن الكتابة (owner order 2026-12-21, reel عبدالرحمن خالد)
Mandatory at plan + QC via `07-voice-and-sound/skills/platform-text-safe-zones/SKILL.md` (all video repos EXCEPT explainer;
reel gave positions qualitatively, pixels = measured MASTER 1080x1920):
- TEXT HOOK at TOP: pill/banner x140-760, y300-420; 2-line hook may extend
  to y560 only if pill zone insufficient — declare which; never below eye line.
- EYE-LINE LOCK: eyes y≈640 (band y600-700, face y560-900), eye y within
  ±20px across cuts AND zoom/punch-in; zoom scales around the eye line.
- CAPTIONS lower-middle: x140-760, y990-1240, word-by-word synced.
- GREEN SAFE ZONE: MASTER x120-888, y288-1248 (below y840 x120-780).
- RED ERROR ZONE = HARD VETO / QC hard fail: top y<288, bottom y1248-1920,
  right rail x780-1080 below y840 — no text, no eyes/face-critical, no
  product-critical content there under any circumstances.
Source: https://www.facebook.com/reel/1546305397326050/ (2026-12-14 as shown).
