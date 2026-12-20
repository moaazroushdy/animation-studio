---
name: attention-and-hooks
description: "الانتباه والاحتفاظ: أول ٣ ثواني، الفجوة المعرفية (open loop)، الإيقاع، كسر النمط، وإزاي الانتباه بيقل على طول فيديو قصير. مبني على مصادر مسمّاة مع فصل واضح بين المثبت والتخمين. حمّله في الـ brief وفي كتابة الخطاف."
---
# الانتباه والخطاف والاحتفاظ

## ١. مصادر
| المصدر | اللي نقدر نقوله | علامة |
|---|---|---|
| Loewenstein 1994, *The Psychology of Curiosity*, Psychological Bulletin 116(1) | الفضول بيتفسّر كـ"حرمان معرفي" بيجي من إدراك **فجوة** في المعرفة. الفضول مكثّف وسريع الزوال. https://www.cmu.edu/dietrich/sds/docs/loewenstein/PsychofCuriosity.pdf | **[مصدر]** |
| Anderson & Levin 1976, *Young Children's Attention to Sesame Street*, Child Development 47(3) | انتباه ١-٤ سنين للتلفزيون بيزيد مع السن، وبيعلى مع صفات سمعية وبصرية معينة وبيقل مع غيرها (الملخص ما بيحدد أنهي). https://doi.org/10.2307/1128198 | **[مصدر]** |
| Crawley et al. 1999, Blue's Clues, J. Educational Psychology 91(4) | لما أطفال ٣-٥ شافوا نفس الحلقة ٥ أيام: النظر للشاشة فضل عالي، التفاعل زاد، الفهم اتحسّن. https://doi.org/10.1037//0022-0663.91.4.630 | **[مصدر]** |
| Ghibellini & Meier 2025, meta-analysis, *Humanities and Social Sciences Communications* 12:962 | **ما لقوش** ميزة ذاكرة للمهام غير المكتملة (Zeigarnik). لقوا ميل عام **لاستئناف** المهام المقاطعة (Ovsiankina). https://www.nature.com/articles/s41599-025-05000-w | **[مصدر]** |
| Mark, *Attention Span* (٢٠٢٣) | الباحثة بتقول إن متوسط الانتباه على أي شاشة حوالي ٤٧ ثانية (من موقعها). **قياس على الكبار في شغلهم، مش على الأطفال ولا الفيديو.** https://gloriamark.com/attention-span/ | **[مصدر محدود]** |
| Lillard & Peterson 2011, Pediatrics 128(4) | ٩ دقايق من كرتون **سريع الإيقاع** وقّعت أداء ٦٠ طفل عمر ٤ سنين في مهام الوظائف التنفيذية مقارنة بكرتون تعليمي أو الرسم. (دراسة واحدة، صغيرة.) https://pubmed.ncbi.nlm.nih.gov/21911349/ | **[مصدر]** |

## ٢. اللي بنعمله بناءً عليها
1. **الخطاف = فجوة صغيرة + حركة.** في أول ٣ ثواني: حركة/صوت + سؤال أو غموض صغير ("وردة مقفولة بتلمع"). **[ممارسة مبنية على Loewenstein]**
2. **ما نعتمدش على Zeigarnik.** فكرة "الحلقة المفتوحة بتفضل في الدماغ" ما اتأكدتش في الـ meta-analysis. بنستخدم **الميل للاستئناف** بشكل محدود: **كل فجوة بنقفلها في نفس الحلقة** (للأطفال تحت ٦، ما نسيبش cliffhanger). **[مصدر + ممارسة]**
3. **الإيقاع المعتدل، مش المحموم.** Lillard & Peterson تحذّر من السريع جداً. **اللقطات ٢-٤ث (٣-٦) و٣-٦ث (٦-١٠)** هي نقطة بداية مبدئية، **مش** من دراسة. **[ممارسة]**
4. **التكرار مقصود.** (Crawley) جملة/لحن ٢-٣ مرات. **[مصدر]**
5. **كسر النمط (pattern interrupt)**: مفاجأة بصرية أو صوتية صغيرة كل ١٠-١٥ث، وليها **سبب في القصة**. **[ممارسة/فرضية]** ما لقيناش دراسة محكّمة على المصطلح ده. هو مصطلح صناعة.
6. **منحنى الانتباه على فيديو قصير:** بنتوقع أكبر خسارة في أول ثواني وبعدين منحنى أهدى. **[فرضية]**. القياس الحقيقي: تقرير "audience retention" في YouTube Studio. https://support.google.com/youtube/answer/9314415 . ده بيتقاس بعد النشر (`10-release`).
7. **الهبوط الهادي** آخر ١٠ ثواني: الانتباه "بيتسلّم" للنوم/اللعب، مش بيتشدّ. (`09-build-and-qa/safety-and-ethics`). **[ممارسة]**

## ٣. شكل الحلقة بالوقت (٢٥-٣٥ ث)
| وقت | وظيفة | مثال من الاسكتشات |
|---|---|---|
| ٠-٢ث | خطاف | نونو ينط + وردة بتلمع |
| ٢-٩ث | عالمنا والرغبة | نونو مستعجل |
| ٩-١٣ث | منعطف (حزن قصير) | يشد الوردة فتتقفل |
| ١٣-١٦ث | سؤال + سكتة ١.٥ث | "نعمل إيه؟" |
| ١٦-٢٣ث | حل وفرحة عالية | يرويها مع توتة |
| آخر ٣ث | هبوط هادي | يتثاءبوا |

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill-Climb Contract

Core mechanics: [skills/bounded-hill-climbing/SKILL.md](../../../skills/bounded-hill-climbing/SKILL.md). Apply them to **attention-and-hooks** — "الانتباه والاحتفاظ: أول ٣ ثواني، الفجوة المعرفية open loop، الإيقاع، كسر النمط، وإزاي الانتباه بيقل على طول فيديو قصير. مبني على مصادر مسمّاة مع فصل واضح بين المثبت والتخمين. حمّله في الـ brief وفي كتابة الخطاف."
- **Candidates:** generate diverse opening/title/hook candidates differing by tension, stake, question, proof, and process-first entry; screen cheaply before expensive production/judging.
- **Objective (frozen before scoring):** topic clarity in 2s 25, stakes 25, open question 20, seed fit 15, payoff honesty 15.
- **Hard gates:** muted viewer knows topic + stake + question; no logo/agenda/greeting first; no clickbait mismatch.
- **Evidence:** muted first-2s frames, title/Frame 0 pair, seed-viewer read, blind pairwise; proposer and judge stay separate where feasible, with blind randomised pairwise finalists for subjective choices.
- **Budget:** micro = 3 candidates, beam 2, 1 refinement + 1 final round; standard = 5–8 screened to beam 3, max 2 refinement rounds here + max 3 final-whole rounds; deep only by explicit owner order with a written cap.
- **Refinement:** keep a diverse beam/Pareto set, change one lever at a time (declare coupled surfaces), accept only improvement above evaluator noise with no hard-gate/guardrail regression, and revert losers.
- **Stop:** target reached, 2 no-keep rounds, marginal gain inside noise/below threshold, evaluator disagreement dominates, or time/cost/render cap reached; one bounded bold jump only if budget remains.
- **Final whole:** check the opening against retention curve risk and the ending payoff; then run the repo final-whole climb before ship/publish.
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
