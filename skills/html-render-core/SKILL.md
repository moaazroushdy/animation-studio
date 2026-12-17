# HTML Render Core — رندر حتمي من HTML

> Original consolidated skill written for Moaaz's stack (2026-12-17, Adoption Phase A). Ideas reimplemented in own wording; no code/text copied from sources. Arabic hard veto applies wherever Arabic voice/text appears: garbled pronunciation or broken shaping rejects the piece regardless of score.

**Attribution:** heygen-com/hyperframes (Apache-2.0) deterministic HTML→MP4 idea; gloweaseco-leo/hyperdirector lint idea; Universaljojo/html-to-mp4 (MIT).

## When to use
Code films/decks where frame-addressable, seekable HTML animation renders to MP4 deterministically.

## Workflow
1. Single clock: one rAF/timeline drives everything; animation state is a pure function of time t so any frame can be seeked, diffed and re-rendered identically.
2. Lint before render: overflow, text collision, safe-zone violation, missing font/asset, non-deterministic calls (random/Date) unseeded — lint failure blocks render.
3. Frame-addressable edits: change one beat, re-render only affected range, diff frames before/after to prove nothing else moved.
4. Rebuild-and-diff for references: recreate a reference beat in HTML, compare frame-by-frame, record deltas; the diff report is the teardown proof.
5. Export contract stated per project (resolution, fps, codec, loudness) and verified by mp4-qa-checker after render.

## Gates (non-negotiable)
- Deterministic means replay-identical: two renders of the same input must match frame hashes, or the core is not trusted for series work.
- HTML convenience never lowers Arabic shaping, safe-zone, or motion-curves gates.

## Integration
- Runs inside existing pipelines (studio / explainer / presentation) at the named stage; it adds a lane/gate and lowers no existing rule.
- Verify output with `mp4-qa-checker` where video is produced; record evidence (report/strip/diff) in the project file.
