---
name: safety-and-ethics
description: "الأمان النفسي والتصميم الأخلاقي: مفيش تخويف، مفيش إدمان مقصود، حدود المشاهدة، وخصوصية الطفل. حمّله من الـ brief لحد النشر."
---
# الأمان والأخلاق

## ١. ممنوعات في المحتوى
- **تخويف:** مفيش وحوش مخيفة، صراخ، مطاردات، موت، عقاب. `story_check.py` بيفحص كلمات (مساعد مش كافي) — **العين البشرية هي الفيصل**.
- **عنف مضحك:** ماشا نفسها اتوصفت إنها لقت "نقطة في الكوميديا مفيش فيها عنف" (تيريشينكو، RBTH). بناخد نفس المعيار.
- **وميض:** صفر وميض سريع (`kids_rules.json`).
- **صوت مفاجئ عالي** (jump scare): ممنوع.

## ٢. مفيش إدمان مقصود
- **مفيش cliffhanger** يخلّي الطفل يطلب الحلقة اللي بعدها بالعافية. كل حكاية بتخلص في نفسها.
- **الهبوط الهادي** مقصود: آخر ٣ ثواني بتهدّي، مش بتشدّ.
- **مفيش autoplay loop** في التصميم: الحلقة قابلة للمشاهدة مرة وتخلص.
- **حد زمني:** إشارة للأهل في الوصف (مثلاً: "حلقة واحدة قبل النوم").
- **مفيش سلوك بيتقلّد وحش من غير نتيجة:** الشخصية الفوضوية بتدفع النتيجة الطبيعية في نفس الحلقة (درس ماشا: العدل والرعاية).

## ٣. الخصوصية
- مفيش بيانات أطفال، مفيش صور حقيقية، مفيش أسماء حقيقية.
- الآيات: حقوق التلاوة موضّحة في `quran-and-hadith`.
- مفيش موسيقى محمية بحقوق: الأمبيانس بيتولّد أو مرخّص.

## ٤. الصدق في الوصف
- العنوان والوصف ما يوعدوش بحاجة الحلقة مش بتعملها.
- الصورة المصغرة صادقة (من كادر حقيقي في الحلقة).
- ما بنقولش "3D" لو الصور مولّدة.

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill-Climb Contract

Core mechanics: [skills/bounded-hill-climbing/SKILL.md](../../../skills/bounded-hill-climbing/SKILL.md). Apply them to **safety-and-ethics** — "الأمان النفسي والتصميم الأخلاقي: مفيش تخويف، مفيش إدمان مقصود، حدود المشاهدة، وخصوصية الطفل. حمّله من الـ brief لحد النشر."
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
