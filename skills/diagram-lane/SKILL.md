# Diagram Lane — مخططات حية

> Original consolidated skill written for Moaaz's stack (2026-12-17, Adoption Phase A). Ideas reimplemented in own wording; no code/text copied from sources. Arabic hard veto applies wherever Arabic voice/text appears: garbled pronunciation or broken shaping rejects the piece regardless of score.

**Attribution:** ythx-101/live-panel-skill (MIT) + lazypay/Archscribe (MIT) + manim skills (adithya-s-k/manim_skill MIT; awesome-skills/manim-skill MIT) consolidated.

## When to use
Architecture/system/math diagrams for decks and explainers (Kafka, backend, finance, physics).

## Workflow
1. Spec-first: diagram defined as data (nodes, edges, labels, flow order) in JSON/code; renderer draws from spec so the diagram is editable, diffable and re-renderable.
2. Two looks, chosen per audience: LIVE-PANEL (packets on wires, ticking counters, scrolling log — systems feel alive) vs HAND-DRAWN (paper/neon sketch, editable source export). Math/mechanism accuracy goes to a Manim-style lane.
3. Animation follows explanation order: element appears when spoken, flow animates in causal direction, counters tick to real values from the spec.
4. Verification: frame-diff/overflow check (no label collisions, nothing clipped), replay-identical render, output contract checked (MP4/GIF/HTML/editable source as promised).
5. Honesty: diagram values are real or labelled illustrative; a packet animation must not imply throughput/latency the system does not have.

## Gates (non-negotiable)
- Static SVG wires are the fallback, not the default, when the concept is flow over time.
- Arabic labels typeset deterministically with shaping check; code/identifiers stay LTR inside RTL labels.

## Integration
- Runs inside existing pipelines (studio / explainer / presentation) at the named stage; it adds a lane/gate and lowers no existing rule.
- Verify output with `mp4-qa-checker` where video is produced; record evidence (report/strip/diff) in the project file.
