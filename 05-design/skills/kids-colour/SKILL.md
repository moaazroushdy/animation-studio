---
name: kids-colour
description: "الألوان والتباين اللي الأطفال ٣-٦ و٦-١٠ بيستجيبوا ليه فعلاً، وإيه اللي بيتعبهم أو بيلخبطهم، وقواعد إمكانية الوصول. مبني على دراسات مسمّاة + WCAG. حمّله في التصميم (G2) وفي الجرّيد."
---
# ألوان الأطفال

## ١. اللي البحث بيقوله
| المصدر | اللي نقدر نقوله | علامة |
|---|---|---|
| Boyatzis & Varghese 1994, *Children's Emotional Associations with Colors*, J. Genetic Psychology 155(1) | ٦٠ طفل عمرهم ٥ و٦.٥ سنة: ردود إيجابية للألوان **الفاتحة/المشرقة** (وردي، أزرق، أحمر) وسلبية للغامقة (بني، أسود، رمادي)؛ والتفاعل الإيجابي مع الفاتح بيزيد مع السن؛ البنات أكتر تفضيلاً للفاتح، والأولاد أكتر ارتباطاً إيجابياً بالغامق. https://pubmed.ncbi.nlm.nih.gov/8021626/ | **[مصدر]** |
| Franklin, Bevis, Ling & Hurlbert 2010, *Biological components of colour preference in infancy*, Developmental Science 13(2) | أطفال ٤-٥ شهور بيبصّوا أطول للدرجات **المحمّرة** وأقصر للأخضر. (مش دليل على تفضيل أطفال ٦ سنين.) https://pubmed.ncbi.nlm.nih.gov/20136931/ | **[مصدر]** |
| Zentner 2001 | الأطفال الصغار بيربطوا الألوان بإيموشنز بدرجة عالية (بحسب الملخصات؛ التفاصيل في الورقة). https://eprints.whiterose.ac.uk/id/eprint/5953/ | **[مصدر]** |
| National Eye Institute, Color Blindness | الرجال أكتر عرضة بكتير من الستات لعمى الألوان (خصوصاً الأحمر-الأخضر). **الرقم الشائع "١ من ١٢" مش متحقق منه هنا، فمش بنقوله.** https://www.nei.nih.gov/eye-health-information/eye-conditions-and-diseases/color-blindness | **[مصدر]** |
| WCAG 2.1 SC 1.4.1 Use of Color | اللون **مش** الوسيلة الوحيدة لنقل المعلومة: لازم شكل أو نص كمان. https://www.w3.org/WAI/WCAG21/Understanding/use-of-color.html | **[مصدر]** |
| Ralph Eggleston color scripts (MoMA / AWN) | سكربت الألوان بيثبّت قوس الإحساس قبل الإنتاج؛ بيستخدمه استوديو بيكسار كأداة تخطيط. https://www.moma.org/audio/playlist/192/2581 و https://www.awn.com/animationworld/ralph-eggleston-talks-inside-out | **[مصدر]** |

## ٢. قواعد التشغيل
1. **الألوان الفاتحة للفرح، الغامقة للحزن/الهدوء.** **[مصدر: Boyatzis]** — بنستخدم الغامق في لحظة المنعطف وبس.
2. **لون واحد بيشد الانتباه في الكادر** (الوردة، الكورة). باقي الألوان بتخدمه. **[ممارسة]**
3. **تباين الشخصية مع الخلفية ≥ ٣:١** (أقل من نص الحد الموصى به للنص، لأن الشخصية مش نص). `animation_gate.py` بيفحصها. **[ممارسة]**
4. **ما تعتمدش على اللون لوحده:** الحاجة المهمة ليها **شكل أو صوت أو نص** كمان (WCAG). **[مصدر]**
5. **اختبر بـ deuteranopia/protanopia** قبل الموافقة (G2). **[ممارسة مبنية على NEI]**
6. **ألوان ناعمة مش فسفورية:** التشبّع العالي جداً بيتعب العين على شاشة الموبايل. **[ممارسة]**
7. **قوس لوني للحلقة:** بداية دافية، منعطف أغمق وأبرد شوية، نهاية دافية. (زي color script.) **[مصدر: Eggleston]**
8. **حد أقصى ٥ ألوان مميزة** في لوحة الحلقة. `animation_gate.py` بيرفض الزيادة. **[ممارسة]**

## ٣. سن ٣-٦ مقابل ٦-١٠
| ٣-٦ | ٦-١٠ |
|---|---|
| ألوان قليلة جداً (٣-٤)، تباين عالي، خلفيات بسيطة | ألوان أكتر، تفاصيل بيئة أكتر |
| اللون = علامة تعريف الشخصية | اللون = مزاج ومكان |
| ما فيش رمزية لونية معقّدة | ممكن رمزية بسيطة (أحمر = خطر واضح) |
| **تحذير:** نفس الألوان الحمرا/الصفرا اللي بتشد الانتباه لازم تتوازن، لأن الحلقة كلها ما تبقاش صرخة | إيقاع لوني أهدى، ومساحة للعين ترتاح |

## ٤. اللي بيتعب أو بيلخبط
- **تباين ضعيف** بين الشخصية والخلفية (أهم مشكلة، وبتخلي الطفل يفقد الشخصية).
- **وميض سريع** — ممنوع تماماً (`kids_rules.json`).
- **خلفية مزدحمة** ورا شخصية صغيرة.
- **الاعتماد على اللون** لتمييز حاجتين (لطفل عنده عمى ألوان).
- **ألوان متشابهة** لشخصيتين في نفس الكادر (الطفل بيلخبطهم).

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill-Climb Contract

Core mechanics: [skills/bounded-hill-climbing/SKILL.md](../../../skills/bounded-hill-climbing/SKILL.md). Apply them to **kids-colour** — "الألوان والتباين اللي الأطفال ٣-٦ و٦-١٠ بيستجيبوا ليه فعلاً، وإيه اللي بيتعبهم أو بيلخبطهم، وقواعد إمكانية الوصول. مبني على دراسات مسمّاة + WCAG. حمّله في التصميم G2 وفي الجرّيد."
- **Candidates:** generate diverse art/visual candidates differing by silhouette, composition, palette, lighting, camera, pose, and motion language; screen cheaply before expensive production/judging.
- **Objective (frozen before scoring):** beauty/appeal 25, story clarity 25, character consistency 20, motion readability 15, production feasibility 15.
- **Hard gates:** no crude placeholder as final; character/style locks preserved; anatomy/hands/text checked; safe zones respected.
- **Evidence:** contact sheet, character/style lock comparison, motion strip, mobile-size review, blind pairwise; proposer and judge stay separate where feasible, with blind randomised pairwise finalists for subjective choices.
- **Budget:** micro = 3 candidates, beam 2, 1 refinement + 1 final round; standard = 5–8 screened to beam 3, max 2 refinement rounds here + max 3 final-whole rounds; deep only by explicit owner order with a written cap.
- **Refinement:** keep a diverse beam/Pareto set, change one lever at a time (declare coupled surfaces), accept only improvement above evaluator noise with no hard-gate/guardrail regression, and revert losers.
- **Stop:** target reached, 2 no-keep rounds, marginal gain inside noise/below threshold, evaluator disagreement dominates, or time/cost/render cap reached; one bounded bold jump only if budget remains.
- **Final whole:** judge art inside the timed sequence with voice, captions, and platform UI; then run the repo final-whole climb before ship/publish.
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
