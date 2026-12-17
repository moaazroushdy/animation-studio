# MP4 QA Checker — فحص أي فيديو قبل النشر

> Original consolidated skill written for Moaaz's stack (2026-12-17, Adoption Phase A). Ideas reimplemented in own wording; no code/text copied from sources. Arabic hard veto applies wherever Arabic voice/text appears: garbled pronunciation or broken shaping rejects the piece regardless of score.

**Attribution:** vincentsch/explainroo (MIT) checker idea; general-group render-QA entries (MIT/Apache-2.0).

## When to use
Any finished MP4 (ours or reference) before publish/upload/spend.

## Workflow
1. Probe container: duration, fps, resolution, codecs, audio streams present; fail on missing audio when script expects voice.
2. Frame scan at fixed interval + scene cuts: flag black, blank/single-colour, frozen (near-identical consecutive), and duplicated-tail frames with timestamps.
3. Audio scan: integrated loudness (target -14 LUFS ±1 for Shorts unless platform spec says otherwise), true-peak ≤ -1 dBTP, silence gaps >0.8s inside speech, clipping count.
4. Text legibility: OCR/sample frames at phone size (390px wide); smallest critical text must stay readable; check safe zones (x120-888, y288-1248 on 1080x1920) and platform UI occlusion.
5. Script-vs-heard diff: transcribe final audio (ASR), diff against locked script word-by-word; missing/changed meaning words = fail, filler diffs listed.
6. Cover/frame-0 check: first frame is the designed cover, not black/fade-in; last frame is the designed end state, not a cut mid-motion.
7. Emit one report: PASS/FAIL per check, timestamped defects, exact fix owner (render/audio/captions). No silent pass: unchecked item = FAIL-UNVERIFIED.

## Gates (non-negotiable)
- Never mark done from a single screenshot; this checker is the minimum, motion-strip review still applies.
- Re-run after every re-export; a fix that changes duration invalidates caption timing until re-diffed.

## Integration
- Runs inside existing pipelines (studio / explainer / presentation) at the named stage; it adds a lane/gate and lowers no existing rule.
- Verify output with `mp4-qa-checker` where video is produced; record evidence (report/strip/diff) in the project file.
