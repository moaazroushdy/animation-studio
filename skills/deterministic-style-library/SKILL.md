# Deterministic Style Library — مكتبة ستايلات بالكود

> Original consolidated skill written for Moaaz's stack (2026-12-17, Adoption Phase A). Ideas reimplemented in own wording; no code/text copied from sources. Arabic hard veto applies wherever Arabic voice/text appears: garbled pronunciation or broken shaping rejects the piece regardless of score.

**Attribution:** doorlessai/explainer-video (MIT) template-library idea; deenukhan/animation-styles (MIT) style-audition idea.

## When to use
Explainer/SaaS/CLI/Shorts pieces where crisp text/data beats AI-video garble.

## Workflow
1. Catalogue styles as parameter sets, not copies: palette, type scale, grid, motion grammar, transition set, caption treatment. Inspired-by only — never a channel's identity, assets, or signature layout (originality rule).
2. Each style entry ships: 16:9 and 9:16 native layouts (reframe by layout rules, not crop), safe-zone map, sample beat rendered in both aspects.
3. Style audition: render the SAME 5-second beat in 3-5 candidate styles, judge side-by-side at phone size, record why the winner won in the project file.
4. Text/data are programmatic (Canvas/SVG/Three.js) so numbers, labels and Arabic shaping stay exact; AI imagery only where garble cannot hurt meaning.
5. Overlap QA: automated bounding-box collision check for text vs text and text vs platform UI before render; collisions fail the build.
6. Version styles; a published series locks its style version so later library edits never silently change its look.

## Gates (non-negotiable)
- A style that cannot pass Arabic shaping + safe-zone checks is not admitted to the library.
- Count discipline: claim only styles actually built and auditioned, never the source library's count.

## Integration
- Runs inside existing pipelines (studio / explainer / presentation) at the named stage; it adds a lane/gate and lowers no existing rule.
- Verify output with `mp4-qa-checker` where video is produced; record evidence (report/strip/diff) in the project file.
