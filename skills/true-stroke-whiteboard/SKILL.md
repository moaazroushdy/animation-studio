# True-Stroke Whiteboard — سبورة بضربات حقيقية

> Original consolidated skill written for Moaaz's stack (2026-12-17, Adoption Phase A). Ideas reimplemented in own wording; no code/text copied from sources. Arabic hard veto applies wherever Arabic voice/text appears: garbled pronunciation or broken shaping rejects the piece regardless of score.

**Attribution:** hi-nikola/hand-drawn-explainer-video-nikola (Apache-2.0) honest-split idea.

## When to use
Whiteboard/hand-drawn explainer where drawing itself is the retention device.

## Workflow
1. Honest split, declared per scene: TRUE-STROKE route (line extraction → skeleton/stream strokes drawn continuously, region by region, earlier content retained) vs PROGRAM route (HTML/SVG/GSAP cards). Never pass a panning still or fade-in off as drawing.
2. Semantic islands: compose in regions (e.g. left island completes, then right); the hand/stroke order follows the spoken order of ideas.
3. Stroke timing is word-synced: the keyword finishes drawing as it is spoken; drawing ahead of narration kills the reveal.
4. Arabic keywords are deterministic typeset overlays, never hand-drawn glyphs; hand style may frame them, not form them.
5. Final checks: real video/audio/subtitle streams, scene boundaries clean, last frame holds the complete board for recap.

## Gates (non-negotiable)
- If stroke extraction produces broken/double lines at phone size, simplify the source art — do not speed past the defect.
- Whiteboard is a lane, not a default: if the idea needs data precision, use diagram-lane instead.

## Integration
- Runs inside existing pipelines (studio / explainer / presentation) at the named stage; it adds a lane/gate and lowers no existing rule.
- Verify output with `mp4-qa-checker` where video is produced; record evidence (report/strip/diff) in the project file.
