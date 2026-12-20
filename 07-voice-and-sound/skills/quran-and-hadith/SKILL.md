---
name: quran-and-hadith
description: "خطوة إلزامية في أي إنتاج فيه آية أو حديث: الآية بتتسمع بصوت الشيخ مشاري راشد العفاسي (مش بصوت الراوي)، والملف بيتحقق منه، والنص بيتعرض على الشاشة، والاعتماد بيظهر، والأمبيانس بيتخفّض تحتها. والحديث بنص ومصدر. حمّله في مرحلة الصوت (G4) وقبل الـ QA."
---
# الآيات والأحاديث: بصوت الشيخ، لا بصوت الراوي

## ١. القاعدة الأساسية (قرار صاحب المشروع)
- **أي آية قرآنية في أي فيديو بتتسمع بصوت الشيخ مشاري بن راشد العفاسي.** مفيش راوي بيقرا آية. مفيش "تقليد صوت".
- **الآية مش موسيقى خلفية، ومش بتتمطّط** (لا atempo ولا asetune ولا تكرار ولا قص).
- **نص الآية بيتعرض على الشاشة** بنفس الرسم بالتشكيل، **والاعتماد ظاهر**.

## ٢. مصادر الصوت (الاتنين متحققين هنا)
| الطريقة | التفاصيل | تحقق |
|---|---|---|
| **API** | `https://api.alquran.cloud/v1/ayah/5:11/ar.alafasy` → `data.audio` = `https://cdn.islamic.network/quran/audio/128/ar.alafasy/680.mp3` (رقم الآية العام). | ✅ اتحقق: 5:11 = 680، 128kbps، 33.42s |
| **CDN مباشر** | `https://cdn.islamic.network/quran/audio/{bitrate}/{edition}/{number}.mp3`، والـ number من ١ لـ ٦٢٣٦. https://legacy.alquran.cloud/cdn | ✅ |
| **everyayah** | `https://everyayah.com/data/Alafasy_128kbps/SSSAAA.mp3` (سورة ٣ أرقام + آية ٣ أرقام) — 5:11 = `005011.mp3` | ✅ اتحقق: نفس المدة بالظبط (33.422s) ونفس الحجم |
| **قايمة البصمات** | `https://everyayah.com/data/Alafasy_128kbps/000_checksum.md5` | ✅ md5 لـ 005011 = `fa5dbfd862c602a2caf20b51616bb9f8` مطابق |
| **نص الآية** | `https://api.alquran.cloud/v1/ayah/5:11/quran-uthmani` (بالتشكيل الكامل) | ✅ |

## ٣. الخطوة العملية
```bash
python3 tools/ayah_audio.py 5:11 --out assets/verses
```
الأداة بتنزّل من مصدرين، بتقارن المدة، وبتقارن البصمة بقايمة everyayah، وبتكتب `005011.json` (النص، المدة، sha256، الاعتماد، المصادر).
**ملف الصوت مش بيتحط في الريبو** (حقوق التلاوة للتالي). بيتنزّل لكل إنتاج، والـ `verse_gate` بيتأكد إنه نفس الملف المتحقق منه بـ sha256.

## ٤. التركيب في المونتاج
```bash
python3 tools/mix_verse.py --ambience amb.wav --verse assets/verses/005011.mp3 --start 12 --duck-db 14 --out mix.wav
```
- الآية بتتأخر بالـ `adelay` بس — **مفيش أي فلتر بيغيّر صوتها**.
- الأمبيانس بيتخفّض **≥١٢dB** بنزول ناعم ٠.٥ث قبل و٠.٨ث بعد.
- بيطلع `mix.versestem.wav` (الآية لوحدها في مكانها) عشان الـ gate يقارنها بالأصل.
- **اتحقق:** التخفيض المقاس = ١٤.٠dB بالظبط، والـ stem مطابق للأصل.

## ٥. البوابة
```bash
python3 tools/verse_gate.py spec.json --assets assets/verses --stem mix.versestem.wav
```
بترفض:
- ملف مش موجود أو sha256 اتغيّر،
- نص الكابشن مش مطابق حرف بحرف لنص الـ API (بالتشكيل)،
- الكابشن مش مغطّي مدة التلاوة كلها،
- `time_stretch`/`pitch_shift`/`loop`/`role != recitation`,
- تخفيض أقل من ١٢dB،
- كلام راوي/شخصية فوق وقت التلاوة،
- سطر بيقرا جزء من الآية،
- اعتماد ناقص،
- حديث من غير مصدر/رابط أو بيتقرا بصوت الراوي.

## ٦. الاعتماد على الشاشة
> تلاوة الشيخ مشاري بن راشد العفاسي

بيظهر في كارت النهاية (ويفضّل تحت النص طول ما هو معروض). المصدر والنسخة بيتسجّلوا في `assets/verses/SSSAAA.json`.

## ٧. الحقوق (لازم تتقال)
- **نص القرآن**: "تستخدمه وتخزّنه وتعرضه بحرية، بشرط إنه يفضل زي ما هو بالتشكيل، وما يتخلطش بنص تاني ممكن يتلبس عليه، وتذكر المصدر." https://alquran.cloud/terms-and-conditions
- **التلاوات**: "حقوقها للتالين. تقدر تعمل streaming وembed وتنزّل للاستخدام الشخصي والتعليمي. **لو حطيتها في منتج تجاري، التاليين ممكن يطلبوا إزالتها.**" **[مصدر: نفس الشروط]**
- **يعني:** قناة بتكسب فلوس = احتمال تجاري. **قرار صاحب المشروع** إنه يتواصل/يتأكد قبل الاعتماد على التلاوة في محتوى ممنّج. الريبو بيسجّل ده صريح، مش بيخفيه.
- **الحديث:** مفيش تسجيل صوتي متحقق منه في المصادر اللي راجعناها. فالقاعدة: **نص على الشاشة + المصدر والرابط**، وما يتقراش بصوت الراوي افتراضياً. لو صاحب المشروع عايز تسجيل بشري، ده قراره وبيتسجّل.

## ٨. مراجعة بشرية إلزامية
- **نص الآية يراجعه إنسان** (تشكيل، نسخة، حدود الآية) قبل النشر.
- **مطابقة الملف للآية** بتتأكد من البصمة، لكن **السمع** لسه مطلوب.

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill-Climb Contract

Core mechanics: [skills/bounded-hill-climbing/SKILL.md](../../../skills/bounded-hill-climbing/SKILL.md). Apply them to **quran-and-hadith** — "خطوة إلزامية في أي إنتاج فيه آية أو حديث: الآية بتتسمع بصوت الشيخ مشاري راشد العفاسي مش بصوت الراوي، والملف بيتحقق منه، والنص بيتعرض على الشاشة، والاعتماد بيظهر، والأمبيانس بيتخفّض تحتها. والحديث بنص ومصدر. حمّله في مرح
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
