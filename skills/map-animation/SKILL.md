# Map Animation — خرائط متحركة

> Original consolidated skill written for Moaaz's stack (2026-12-17, Adoption Phase A). Ideas reimplemented in own wording; no code/text copied from sources. Arabic hard veto applies wherever Arabic voice/text appears: garbled pronunciation or broken shaping rejects the piece regardless of score.

**Attribution:** iart-ai/map-animation-skills (MIT) map-lane idea; rudywizz world-map device (caution: idea only).

## When to use
Routes, zoom-to-location, territory/coverage and data-on-map beats in documentary/explainer/ads.

## Workflow
1. Data before decoration: real coordinates, real route geometry, source + date recorded per dataset; schematic maps are labelled schematic.
2. Camera grammar: establish wide → ease-in zoom to target → hold for the spoken name → route draws in travel direction → pull back to context. One move per spoken idea.
3. Labels are deterministic typesetting (never AI-drawn text); Arabic place names typeset RTL with verified shaping, placed to avoid route/UI collision.
4. Scale honesty: distances/times shown only if computed from the data; choropleth colour scales show their legend and breaks.
5. Licence ledger for basemap tiles/imagery; non-free sources refused. Offline render path preferred so tiles do not change between builds.

## Gates (non-negotiable)
- A map that implies coverage/presence the business does not have fails — geography is a claim.
- Phone-size check: smallest label readable at 390px wide or it is removed, not shrunk.

## Integration
- Runs inside existing pipelines (studio / explainer / presentation) at the named stage; it adds a lane/gate and lowers no existing rule.
- Verify output with `mp4-qa-checker` where video is produced; record evidence (report/strip/diff) in the project file.
