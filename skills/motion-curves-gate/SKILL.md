# Motion Curves Gate — بوابة منحنيات الحركة

> Original consolidated skill written for Moaaz's stack (2026-12-17, Adoption Phase A). Ideas reimplemented in own wording; no code/text copied from sources. Arabic hard veto applies wherever Arabic voice/text appears: garbled pronunciation or broken shaping rejects the piece regardless of score.

**Attribution:** hughminhphan/motion-kit (MIT) easing/duration idea; hacimertgokhan/geomotion (MIT) line-morph merge note.

## When to use
Every code-rendered film/deck: motion quality gate before render sign-off.

## Workflow
1. Easing chosen per move type, named in the plan: entrances decelerate, exits accelerate, emphasis overshoots slightly, camera moves ease both ends. Linear motion needs written justification.
2. Duration derived from travel distance + element size, not a global default; long travel gets more time, micro-moves stay snappy. Record the numbers per beat.
3. Reactions over uniform staggers: elements respond to the hero action with varied delays; identical stagger on everything reads as template.
4. Anticipation + settle: important moves wind up and settle; nothing stops dead unless the stop is the joke/impact.
5. Motion-strip proof: contact strip across each beat reviewed at phone size; judder, overshoot clipping, and text-in-motion illegibility fail the gate.
6. Line-morph transitions (shape A becomes shape B) preferred over cuts when the story is transformation.

## Gates (non-negotiable)
- Motion never fights narration: the eye lands where the voice is, on the spoken word.
- Reduced-motion respect for deck/web versions: provide a calm variant where the platform allows.

## Integration
- Runs inside existing pipelines (studio / explainer / presentation) at the named stage; it adds a lane/gate and lowers no existing rule.
- Verify output with `mp4-qa-checker` where video is produced; record evidence (report/strip/diff) in the project file.
