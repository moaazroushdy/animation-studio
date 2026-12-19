---
name: kids-story-structure
description: "بنية الحلقة القصيرة للأطفال ٣-١٠: الخطاف، الأمان، السؤال والسكتة، المنعطف القصير، الهبوط الهادي. حمّله مع hollywood-story-craft."
---
# بنية الحلقة للأطفال

مبنية على `hollywood-story-craft` (كواتس #4: الهيكل) و`attention-and-hooks` و`research/studies.md` (من kids-video-skills).

| لقطة | وظيفة | قاعدة |
|---|---|---|
| ١ | خطاف | حركة + صوت قبل ثانية. أول لقطة ≤٢.٥ث **[ممارسة]** |
| ٢-٣ | عالم ورغبة وعيب | شخصية بتريد حاجة واضحة **[مصدر: كواتس #13]** |
| ٤ | **منعطف عاطفي** | نتيجة بيحس بيها الطفل (مش بتتقال)، **قصير** (الحزن منخفض الإثارة أقل انتشاراً: Berger & Milkman) **[مصدر]** |
| ٥ | **سؤال + سكتة ≥١.٥ث** | الطفل يجاوب (Crawley: التفاعل بيزيد) **[مصدر]** |
| ٦-٧ | حل من الشخصية + refrain + فرحة | التكرار (Crawley) **[مصدر]** |
| ٨ | هبوط هادي | حركة أبطأ، صوت أقل، `calm_close` **[ممارسة]** |

## قواعد الأمان في الحكي
- **لا تخويف.** `story_check` بيفحص كلمات (مساعد، مش كافي).
- **كل مشكلة بتتحل في نفس الحلقة** (ما نسيبش cliffhanger للأقل من ٦).
- **الأخلاق متشافة** (`virtues-golden-mean`).
- **المنعطف لطيف:** وردة بتتقفل، بطن تقيلة، قلب بيتثقّل. مش ألم ولا فقد.

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill-Climb Contract

Core mechanics: [skills/bounded-hill-climbing/SKILL.md](../../../skills/bounded-hill-climbing/SKILL.md). Apply them to **kids-story-structure** — "بنية الحلقة القصيرة للأطفال ٣-١٠: الخطاف، الأمان، السؤال والسكتة، المنعطف القصير، الهبوط الهادي. حمّله مع hollywood-story-craft."
- **Candidates:** generate diverse story/script candidates differing by premise, conflict, escalation, reveal order, emotion arc, and ending; screen cheaply before expensive production/judging.
- **Objective (frozen before scoring):** hook/promise 20, retention architecture 25, emotional payoff 25, clarity 15, share/save trigger 15.
- **Hard gates:** one promise; payoff earned; no invented facts/quotes; seed fit; ending resolves or loops intentionally.
- **Evidence:** beat sheet, timed read, retention-risk map, emotion arc, blind pairwise finalists; proposer and judge stay separate where feasible, with blind randomised pairwise finalists for subjective choices.
- **Budget:** micro = 3 candidates, beam 2, 1 refinement + 1 final round; standard = 5–8 screened to beam 3, max 2 refinement rounds here + max 3 final-whole rounds; deep only by explicit owner order with a written cap.
- **Refinement:** keep a diverse beam/Pareto set, change one lever at a time (declare coupled surfaces), accept only improvement above evaluator noise with no hard-gate/guardrail regression, and revert losers.
- **Stop:** target reached, 2 no-keep rounds, marginal gain inside noise/below threshold, evaluator disagreement dominates, or time/cost/render cap reached; one bounded bold jump only if budget remains.
- **Final whole:** judge the complete timed artifact, not the outline alone; then run the repo final-whole climb before ship/publish.
- **Ledger:** record candidate, lever, evidence, score, gates, cost, keep/revert/beam decision, and next hypothesis in the repo hill-climb ledger.
- **Viral Front Gate:** before production, this skill inherits Stage 0 seed/persona, demand, one promise, packaging/opening, retention, share/save, emotion, and score/gate; no script/render before pass or logged owner override.
