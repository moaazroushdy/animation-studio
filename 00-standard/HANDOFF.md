# التسليم بين الخطوات (Closa discipline)

كل خطوة بتسلّم **ملف**، مش كلام في الشات. اللي بعدها ما يبدأش قبل ما الملف يبقى موجود وكامل.

| من | إلى | الملف | شرط القبول |
|---|---|---|---|
| ٠ فكرة | ١ قصة | `01-brief-and-concept/briefs/<film>.brief.json` | ٣ خطافات مرشحة + واحد مختار + archetype |
| ١ قصة | ٢ مراقبة | `episode.spec.json` | `story_check.py PASSED` |
| ٢ مراقبة | ٣ مراجعة | `02-story-supervision/notes/<film>.supervision.md` | ٣ ملاحظات محددة على الأقل (أو "مفيش" مبرر) |
| ٣ مراجعة | ٤ bible | قرار مكتوب في `03-story-review/decisions/<film>.md` | موافق/مرفوض + السبب + الطرفين والوسط |
| ٤ bible | ٥ تصميم | `04-character-bible/<id>.md` + شيت | كل الحقول مليانة، مفيش "TBD" |
| ٥ تصميم | ٦ block-out | `look.json` (لوحة + إضاءة + عدسة) | تباين ≥٣:١، ≤٥ ألوان |
| ٦ block-out | ٧ صوت | `examples/blockout/<shot>.blockout.json` + الصور | كل لقطة ليها block-out قبل التوليد |
| ٧ صوت | ٨ حركة | `voice/lines.json` + wav | `voice_check PASSED` |
| ٨ حركة | ٩ بناء | `timeline.json` + `mix.wav` | الكابشن متزامن، السكتة موجودة |
| ٩ بناء | ١٠ نشر | mp4 + `records/<film>-gate.md` | كل فحوص G5 مسجّلة بأرقام |
| ١٠ نشر | retro | `10-release/retro/<film>.md` | الأرقام من المنصة بعد أسبوع |

## قواعد التسليم
1. **الملف بيتسلّم كامل.** "هبعته بعدين" = التسليم واقف.
2. **الملاحظات مكتوبة.** الشات بيتوه.
3. **قرار واحد، آمر واحد.** الملاحظة من أي حد، القرار من الآمر بس.
4. **مفيش رجوع لورا من غير أثر:** لو رجعت لخطوة سابقة، بتتكتب في `decisions/` ليه.

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill Climbing — every stage + final whole

Core: [skills/bounded-hill-climbing/SKILL.md](../skills/bounded-hill-climbing/SKILL.md). This repo uses bounded
candidate tournaments at every meaningful stage and again on the final whole:
diverse candidates → frozen objective + hard gates → cheap screening → diverse
beam/Pareto → one-lever refinement → keep only measured improvement above noise →
ledger → final-whole climb. Micro budget = 3 candidates/beam 2/1+1 rounds.
Standard = 5–8 screened to beam 3, max 2 refinement rounds/stage + max 3 final
rounds. Deep only by explicit owner order. Stop on target, 2 no-keep rounds,
marginal gain/noise, evaluator disagreement, or cap — never very long loops.

- **Domain:** video
- **Stage map:** Stage 0 Viral Front Gate → story/angle → character/art → storyboard → motion/transition → voice/music → edit → final whole → publish/measure
- **Every existing skill** carries a skill-specific Bounded Hill-Climb Contract.
- **Ledger:** `docs/hill-climb-ledger.md`.

**Stage 0 Viral Front Gate is mandatory before script/render:** seed viewer/persona,
demand evidence, one promise, packaging candidates, presentation/process opening,
hook, retention architecture, share/save/comment triggers, emotion arc, and
calibrated score/gate. No production before pass or logged owner override.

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
