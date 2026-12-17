# Lottie + Pixel2Motion — شعارات متحركة خفيفة

> Original consolidated skill written for Moaaz's stack (2026-12-17, Adoption Phase A). Ideas reimplemented in own wording; no code/text copied from sources. Arabic hard veto applies wherever Arabic voice/text appears: garbled pronunciation or broken shaping rejects the piece regardless of score.

**Attribution:** nolangz/pixel2motion (MIT) + diffusionstudio/lottie (MIT) consolidated.

## When to use
Raster logo → semantic SVG → animated reveal / production Lottie for channel & product branding.

## Workflow
1. Vectorize semantically: mark, dot, wordmark as separately addressable parts, not one traced blob; each part named for choreography.
2. Fit evidence before animation: overlay/IoU comparison against the raster + curve-smoothness check; a logo that drifted from the original fails, however pretty.
3. Choreography per part with motion-curves-gate easing; reveal ≤2s for intros, loop-safe for loaders/icons; scrub player review before export.
4. Lottie export contract: file size budget, no unsupported effects, tested in target (web/mobile/deck) — a Lottie that only plays in the authoring tool is not delivered.
5. Brand lock: colours/wordmark from brand files exactly; animation never redraws or 'improves' the logo.

## Gates (non-negotiable)
- Trademark care: only our/licensed logos; a client's logo reveal needs their asset + approval.
- Arabic wordmarks: shaping verified in the vector itself, never outlined from a broken render.

## Integration
- Runs inside existing pipelines (studio / explainer / presentation) at the named stage; it adds a lane/gate and lowers no existing rule.
- Verify output with `mp4-qa-checker` where video is produced; record evidence (report/strip/diff) in the project file.
