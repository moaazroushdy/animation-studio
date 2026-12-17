# 29 — Accessibility, Provenance & Incremental Render

From deep audit of 713 unique repos in awesome-claude-video-skills.

## Rules
- Accessibility: captions always, contrast measured, RTL checked, no meaning by color alone, audio-description notes for visual-only beats.
- Provenance: every asset (image/font/music/SFX/model) gets source, license, date, allowed use in a ledger; unknown license = do not ship.
- Incremental: cache scene renders by content hash; re-render changed scenes only; record time/cost per scene and total.
- Proof gallery: keep proof frame + one failure example per style; compare before approval.
- Analytics: map retention drops to scene/event ledger; change one variable per iteration.

## QC gate 15
FAIL if captions missing, contrast unmeasured, any asset license unknown, or full re-render done without cache check.
