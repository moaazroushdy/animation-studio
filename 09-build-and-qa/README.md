# ٠٩ · البناء والـ QA (G5)

## الترتيب
1. رندر اللقطات من الـ block-out المولّد.
2. مونتاج على الـ timeline في الـ spec (الإطارات هي المصدر).
3. مزج الصوت (`mix.wav`).
4. **الفحص:**
```bash
python3 tools/animation_gate.py  sketches/<dir>/episode.spec.json
python3 tools/story_check.py     sketches/<dir>/episode.spec.json
python3 tools/motion_check.py    film.mp4 --spec sketches/<dir>/episode.spec.json
python3 tools/voice_check.py     voice.wav --lines voice/lines.json
python3 tools/verse_gate.py      episode.spec.json --stem mix.versestem.wav   # لو فيه آية
```
5. سجّل النتيجة في `records/<film>-gate.md` بأرقام.

## السكيلز
- `skills/qa-gate`
- `skills/safety-and-ethics`

## الفشلان المرفوضان (دايماً أول فحصين)
1. **صور ثابتة من غير حركة.**
2. **راوي واحد مسطّح.**

<!-- incomplete-list-open-loop:v1 -->
## Incomplete-List Open Loop (owner order 2026-12-19)
Where a list/table/checklist genuinely fits, consider the empty-table
retention pattern (`skills/incomplete-list-open-loop/SKILL.md`): Frame 0
shows a titled incomplete table/list/scale with named rows, muted-readable
(topic + stakes + open question in 2s, presentation-opening and
process-first compatible); rows fill one by one on beats, strongest/verdict
row last, completed table held at the end. Adaptation here: verdict/evidence table fills on story beats; strongest row last.
Declare row count + fill times in the brief/plan; every promised row paid
off, no fake/padded rows, safe-zone/168px readability, SFX or deliberate
silence per row fill. Bounded hill-climb tournament on list title, row
order, fill timing; measure stayed/VVSA, APV/completion, rewatch, share/save
vs comparable work, one variable per test. Evidence: Logan Forsyth breakdown
(8.3M -> 43.9M creator-reported repost example, not controlled proof).

<!-- hook-taxonomy-mandatory:v1 -->
## Hooks Mandatory (owner order 2026-12-20)
Every video/output here MUST pass the hook gate
(`skills/hook-taxonomy-mandatory/SKILL.md`, 36 hook types:
anticipation, fake-out, danger, curiosity gap, incomplete list,
process-first, before/after, impossible number, villain, confession,
wrong-answer, countdown, comparison, shock, question, pattern
interrupt, audio/text hooks, and more). No script/render without
declared hook: types, source scene, Frame 0, 0-4 word text, first
line, first sound, open question, stakes, partial/full payoff times.
STORY LAW: open at the MOST EXCITING scene (cold open / in medias
res), withhold its outcome, then rewind/continue and return to that
scene for payoff; never setup/greeting/logo/title/definition first.
Muted 2s: topic+stakes+question. Hill-climb 5-8 hook TYPES -> beam 3
-> blind pairwise; partial payoff ~25%, re-hook 40-60%, full payoff +
callback. Adaptation here: most-exciting-scene cold open for stories; anticipation/fake-out/danger where they fit; wisdom/verdict as payoff. Truth/Arabic veto;
measure VVSA/stayed + APV/completion, predicted vs realised logged.
Evidence: Sam Foundation reel anticipation/fake-out/danger (creator
claim, lead-magnet engagement, not proof); no hook guarantees virality.
