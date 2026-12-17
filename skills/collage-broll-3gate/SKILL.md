# Collage B-Roll 3-Gate — كولاج ورقي بثلاث بوابات

> Original consolidated skill written for Moaaz's stack (2026-12-17, Adoption Phase A). Ideas reimplemented in own wording; no code/text copied from sources. Arabic hard veto applies wherever Arabic voice/text appears: garbled pronunciation or broken shaping rejects the piece regardless of score.

**Attribution:** pyang5166/gbro-collage-broll (MIT) 3-gate idea; Alisa0808/vox-director (MIT, thin evidence) + aijiduonadegou/Paper-Cut + tmoody1973/pasteup (MIT) merge notes.

## When to use
~5s editorial paper-collage B-roll per voiceover line, 9:16 first.

## Workflow
1. Gate 1 — Metaphor: one voiceover line → one sharp visual metaphor, approved in words before any generation. Weak metaphor dies here, free.
2. Gate 2 — Still: halftone/paper-collage still, assemble-from-empty composition, approved as a still (phone size, safe zones, no text garble) before video credits burn.
3. Gate 3 — Motion: first/last-frame video generation from the approved still; per-second QA on the result (wobble handmade, not broken; layers assemble in reading order).
4. Layer-split route: approved final image split into layers and animated deterministically is preferred when generation keeps breaking the composition.
5. Licence/asset ledger for every photo/texture; non-free refused. No channel identity imitation — collage grammar is generic editorial, execution is ours.

## Gates (non-negotiable)
- No gate skipping under deadline: an unapproved metaphor rendered is wasted credits, the exact failure this lane exists to prevent.
- Collage never carries critical Arabic text inside generated imagery; text is typeset overlay.

## Integration
- Runs inside existing pipelines (studio / explainer / presentation) at the named stage; it adds a lane/gate and lowers no existing rule.
- Verify output with `mp4-qa-checker` where video is produced; record evidence (report/strip/diff) in the project file.
