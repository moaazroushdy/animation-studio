---
name: voice-casting-and-narration
description: "الصوت: إزاي نختار أصوات مختلفة فعلاً (مش راوي واحد مسطّح)، وإزاي الراوي يحكي للأطفال ٣-١٠، وإزاي نفحص ده بأرقام مش بالذوق بس. حمّله في مرحلة الصوت (G4) وقبل المونتاج."
---
# الأصوات والراوي

## ١. الفشل اللي بنمنعه
**راوي واحد بنغمة واحدة لكل حاجة.** ده واحد من الفشلين اللي اترفضوا. الطفل ما بيعرفش مين بيتكلم، والإحساس ما بيوصلش.

## ٢. المصادر
| المصدر | اللي بنقوله | علامة |
|---|---|---|
| Fernald 1985, *Four-month-old infants prefer to listen to motherese*, Infant Behavior and Development | الرضّع بيفضّلوا الكلام الموجّه للطفل (نغمة أعلى، تنويع أكبر) على الكلام العادي. https://doi.org/10.1016/s0163-6383(85)80005-9 | **[مصدر]** |
| Cooper & Aslin 1990, *Preference for infant-directed speech in the first month*, Child Development 61(5) | التفضيل موجود من أول شهر. https://academic.oup.com/chidev/article-abstract/61/5/1584/8293748 | **[مصدر]** |
| Crawley et al. 1999 (Blue's Clues) | التكرار والتفاعل بيرفعوا الانتباه والفهم. https://doi.org/10.1037//0022-0663.91.4.630 | **[مصدر]** |
| Glen Keane | الصوت بيأثر على الشخصية نفسها (شكلها وإيقاعها). https://movieweb.com/glen-keane-talks-tangled/ | **[مصدر]** |
| Variety 2021 | الأداء في الأنيميشن = صوت + جسم. https://variety.com/2021/film/awards/onward-soul-over-the-moon-croods-1234893471/ | **[مصدر]** |

## ٣. قواعد الكاستينج (تشغيلية)
1. **صوتين على الأقل** في الحلقة: راوي + شخصية، أو أكتر. `animation_gate.py` بيرفض أقل من كده.
2. **فرق واضح:** ≥٣ نصف نغمة في الطبقة **أو** ≥٢٠ كلمة/دقيقة في السرعة، وإلا يعتبروا صوت واحد. (نفس الفحص.)
3. **لكل شخصية بروفايل صوت** في الـ spec: `pitch_st` (نصف نغمة نسبة لـ ١٠٠ هرتز)، `rate_wpm`، `timbre` (وصف).
4. **الراوي دافي وهادي**، مش مذيع. النغمة أعلى شوية من الكلام العادي (Fernald) بس مش صراخ.
5. **كل سطر له انفعال وطاقة (١-٥)**. الـ spec لازم فيه ≥٣ انفعالات مختلفة ومدى طاقة ≥٢، وما فيش أكتر من سطرين ورا بعض بنفس المتكلم/الانفعال/الطاقة.
6. **سكوت مقصود** في السؤال (≥١.٥ث) — الراوي بيسأل وبيسكت فعلاً.

## ٤. الراوي للأطفال: إيه اللي بنعمله
- **جمل قصيرة** (٤-٧ كلمات)، كلمة واحدة جديدة على الأكثر.
- **النغمة بتتحرك** مع المعنى؛ الجملة الواحدة ليها بداية ونهاية مختلفين.
- **ما بنقراش آية ولا حديث.** الآيات بصوت الشيخ العفاسي (`quran-and-hadith`).
- **ما بنوصفش الإحساس اللي الصورة بتقوله** ("هو زعلان" والشخصية زعلانة قدامنا) — الصورة بتعمل شغلها.

## ٥. الفحص (أرقام، مش ذوق)
```bash
python3 tools/voice_check.py voice.wav --lines lines.json
```
- بيقيس F0 بالـ autocorrelation على الأجزاء المنطوقة.
- **انحراف النغمة < ١.٥ نصف نغمة = مسطّح** (رفض).
- مع `lines.json` (متكلم + بداية/نهاية): **فرق وسيط النغمة بين متكلمين < ٢ نصف نغمة = بيبانوا صوت واحد** (رفض).
- الحدود قواعد تشغيل مبدئية (`rules/animation_rules.json`) و**ما تغنيش عن السمع**.

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill-Climb Contract

Core mechanics: [skills/bounded-hill-climbing/SKILL.md](../../../skills/bounded-hill-climbing/SKILL.md). Apply them to **voice-casting-and-narration** — "الصوت: إزاي نختار أصوات مختلفة فعلاً مش راوي واحد مسطّح، وإزاي الراوي يحكي للأطفال ٣-١٠، وإزاي نفحص ده بأرقام مش بالذوق بس. حمّله في مرحلة الصوت G4 وقبل المونتاج."
- **Candidates:** generate diverse voice/audio candidates differing by performer/voice, emotion direction, pace, pause map, music/SFX, and mix; screen cheaply before expensive production/judging.
- **Objective (frozen before scoring):** intelligibility 30, emotion fit 25, dialect/pronunciation 20, rhythm 15, mix/loudness 10.
- **Hard gates:** Egyptian dialect where required; no meaning-changing pronunciation error; gender/character match; no music unless ordered/appropriate.
- **Evidence:** hardest-line audition, transcribe-back, loudness/true-peak, first-3s and closing listen; proposer and judge stay separate where feasible, with blind randomised pairwise finalists for subjective choices.
- **Budget:** micro = 3 candidates, beam 2, 1 refinement + 1 final round; standard = 5–8 screened to beam 3, max 2 refinement rounds here + max 3 final-whole rounds; deep only by explicit owner order with a written cap.
- **Refinement:** keep a diverse beam/Pareto set, change one lever at a time (declare coupled surfaces), accept only improvement above evaluator noise with no hard-gate/guardrail regression, and revert losers.
- **Stop:** target reached, 2 no-keep rounds, marginal gain inside noise/below threshold, evaluator disagreement dominates, or time/cost/render cap reached; one bounded bold jump only if budget remains.
- **Final whole:** check voice against picture beats, captions, emotion arc, and ending; then run the repo final-whole climb before ship/publish.
- **Ledger:** record candidate, lever, evidence, score, gates, cost, keep/revert/beam decision, and next hypothesis in the repo hill-climb ledger.
- **Viral Front Gate:** before production, this skill inherits Stage 0 seed/persona, demand, one promise, packaging/opening, retention, share/save, emotion, and score/gate; no script/render before pass or logged owner override.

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
