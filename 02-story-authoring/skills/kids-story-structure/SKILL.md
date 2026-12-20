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
