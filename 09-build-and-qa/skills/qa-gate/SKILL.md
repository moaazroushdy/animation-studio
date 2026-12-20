---
name: qa-gate
description: "بوابة الجودة النهائية قبل النشر: تشيك ليست بتفشل الفشلين المرفوضين (صور ثابتة، صوت واحد مسطّح)، وبقية الفحوص بالملف الناتج نفسه مش بالخطة. حمّلها في G5 وقبل أي نشر."
---
# بوابة الجودة (G5)

**قاعدة:** كل فحص بيتقاس على **الملف الناتج** (mp4/wav)، مش على النية في الخطة.

## ١. الفشلان المرفوضان (أول فحصين، دايماً)
### أ) صور ثابتة من غير حركة
- [ ] **قبل الرندر:** `animation_gate.py` — كل لقطة فيها حركة شخصية/وجه، مش كاميرا بس، وحركة الشخصية ≥٦٠٪ من كل لقطة، و≥٧٥٪ من الفيلم.
- [ ] **بعد الرندر:** `motion_check.py` — مفيش لقطة فيها ≥٥٠٪ إطارات متجمدة.
- [ ] **بالعين:** شريط إطارات (motion strip) لكل لقطة: هل الشخصية بتتحرك؟ هل الوش بيتغيّر؟ (الأداة بتمسك التجمّد، مش بتميّز حركة شخصية من حركة كاميرا على صورة ساكنة.)

### ب) راوي واحد مسطّح
- [ ] **قبل التسجيل:** `animation_gate.py` — ≥٢ أصوات بفرق واضح، ≥٣ انفعالات، مدى طاقة ≥٢، ما فيش ٣ أسطر ورا بعض بنفس الأداء.
- [ ] **بعد التسجيل:** `voice_check.py` — انحراف النغمة ≥١.٥ نصف نغمة، وفرق وسيط النغمة بين المتكلمين ≥٢.
- [ ] **بالأذن:** اسمع الحلقة من غير صورة. تعرف مين بيتكلم؟

## ٢. بقية الفحوص
- [ ] **قواعد الأطفال:** `kids_gate.py` (طول اللقطة، الخطاف ≤٢.٥ث، السكتة ≥١.٥ث، التكرار، الوميض = ٠، الخاتمة الهادية).
- [ ] **القصة:** `story_check.py` (الأخلاق متشافة، مفيش وعظ، مفيش تخويف).
- [ ] **الآيات:** `verse_gate.py` (لو فيه آية) — صوت العفاسي، نص مطابق، كابشن مغطّي، تخفيض، اعتماد.
- [ ] **التتابع البصري:** الشخصية هي هي في كل اللقطات؟ (قارن مع شيت الشخصية.)
- [ ] **الألوان:** تباين الشخصية/الخلفية ≥٣:١، ≤٥ ألوان مميزة، اختبار عمى الألوان.
- [ ] **الصوت:** الأمبيانس مش عالي فوق الكلام، السكتة في السؤال موجودة، مفيش clipping.
- [ ] **الكابشن:** ≤٤ كلمات (٣-٦) / ≤٦ (٦-١٠)، ظاهر، متزامن، مقروء على الموبايل.
- [ ] **مشاهدة صامتة:** من غير صوت — الفكرة توصل؟
- [ ] **مشاهدة على سماعة موبايل:** الكلام مسموع؟
- [ ] **الهبوط:** آخر ٣ ثواني أهدى من اللي قبلها؟

## ٣. السجل
كل فحص بيتكتب في `09-build-and-qa/records/<film>-gate.md` بالتاريخ، الأرقام اللي اتقرت، والملف اللي اتقاس. **"عدّى" من غير رقم = مش عدّى.**

## Symptom→Cause→Fix gate (2026-12-16)
Mandatory skill: `09-build-and-qa/skills/symptom-cause-fix-diagnostics/SKILL.md`. Score Promise/Tension/Know/Teach/Feel Seen/Yourself/Past Results 0/1/2 before release; primary row = 2. Relevance/trust judged by parents/teachers; comment and buyer asks target adults only, never children; safety vetoes outrank the score. Post-release diagnosis uses denominators, comparable median, earliest broken stage, rival causes, one-variable decision.

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill-Climb Contract

Core mechanics: [skills/bounded-hill-climbing/SKILL.md](../../../skills/bounded-hill-climbing/SKILL.md). Apply them to **qa-gate** — "بوابة الجودة النهائية قبل النشر: تشيك ليست بتفشل الفشلين المرفوضين صور ثابتة، صوت واحد مسطّح، وبقية الفحوص بالملف الناتج نفسه مش بالخطة. حمّلها في G5 وقبل أي نشر."
- **Candidates:** generate diverse design candidates differing by concept, hierarchy, layout, type/colour, density, component states, and motion; screen cheaply before expensive production/judging.
- **Objective (frozen before scoring):** task comprehension 25, hierarchy 20, usability 20, trust/action 15, aesthetics/signature 10, RTL/accessibility 10.
- **Hard gates:** console clean; no overflow; contrast/focus/targets pass; all states designed; Arabic/RTL intact.
- **Evidence:** same-content mobile/desktop screenshots, task flow, deterministic checks, blind pairwise finalists; proposer and judge stay separate where feasible, with blind randomised pairwise finalists for subjective choices.
- **Budget:** micro = 3 candidates, beam 2, 1 refinement + 1 final round; standard = 5–8 screened to beam 3, max 2 refinement rounds here + max 3 final-whole rounds; deep only by explicit owner order with a written cap.
- **Refinement:** keep a diverse beam/Pareto set, change one lever at a time (declare coupled surfaces), accept only improvement above evaluator noise with no hard-gate/guardrail regression, and revert losers.
- **Stop:** target reached, 2 no-keep rounds, marginal gain inside noise/below threshold, evaluator disagreement dominates, or time/cost/render cap reached; one bounded bold jump only if budget remains.
- **Final whole:** verify the whole flow in the real browser/device sizes, including empty/error/loading states; then run the repo final-whole climb before ship/publish.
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
