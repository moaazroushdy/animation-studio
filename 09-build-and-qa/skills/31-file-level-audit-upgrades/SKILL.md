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
