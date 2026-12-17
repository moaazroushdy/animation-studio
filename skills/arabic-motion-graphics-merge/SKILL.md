# Arabic Motion Graphics Merge — موشن جرافيك عربي RTL

> Original consolidated skill written for Moaaz's stack (2026-12-17, Adoption Phase A). Ideas reimplemented in own wording; no code/text copied from sources. Arabic hard veto applies wherever Arabic voice/text appears: garbled pronunciation or broken shaping rejects the piece regardless of score.

**Attribution:** sudadom/arabic-motion-graphics-skill (MIT) RTL-native pattern idea, merged under Moaaz's Arabic gates.

## When to use
Arabic RTL reels, explainers and logo reveals (Remotion/HTML/code render).

## Workflow
1. RTL is structural, not mirrored LTR: reading order, progress direction, chart axes, and entrance sides follow Arabic reading; numbers/dates keep their correct embedded direction.
2. Shaping verification before trust: render test strings (ligatures, diacritics, mixed Arabic+digits+Latin brand names) and inspect at 200% before building scenes.
3. Word-only masks/reveals: split Arabic by words, never by characters, so ligatures never break mid-animation.
4. Typography gate unchanged: approved fonts, minimum sizes at phone width, safe zones, contrast; motion never carries text through platform UI zones.
5. Voice pairing: golden-announcer delivery + pronunciation gate; captions match spoken words exactly, timed to word level where feasible.

## Gates (non-negotiable)
- Hard veto: broken shaping, tofu, or garbled pronunciation rejects the piece at any score, any deadline.
- An RTL pattern borrowed from any source is admitted only after passing the shaping test strings in our renderer.

## Integration
- Runs inside existing pipelines (studio / explainer / presentation) at the named stage; it adds a lane/gate and lowers no existing rule.
- Verify output with `mp4-qa-checker` where video is produced; record evidence (report/strip/diff) in the project file.
