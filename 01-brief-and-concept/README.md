# ٠١ · الفكرة والـ brief

**البوابة: G0.** مفيش رسم ولا توليد قبل ما الـ brief يبقى معتمد.

## المطلوب في `brief.json`
- `one_line`: جملة واحدة: مين عايز إيه، وإيه اللي بيتغيّر.
- `age_band`: 3-6 أو 6-10 (أو 3-10 مع ملاحظة).
- `virtue`: `{name, mean, excess, deficiency}` — من `virtues-golden-mean`.
- `hook_candidates`: **٣ خطافات** كل واحد بنوعه (archetype: مفاجأة / سؤال / حركة / صوت / تحويل). **تختار واحد قبل ما أي كادر يتولد.**
- `refrain`: جملة/لحن بيتكرر.
- `places`: المكان، وليه المكان ده بيدّي إحساس معيّن (مش "أوضة افتراضية").
- `promise`: إيه اللي الوعد اللي الحلقة بتوعد بيه، وإزاي بتوفيه.
- `viral_note` و`attention_note`: من `viral-mechanics` و`attention-and-hooks`.
- `demand`: العبارة اللي القصة عنها، وملف السحب وتاريخه، والدليل (hits / best_position / in_eg_trends)،
  وسطر واحد: القصة دي تقدر توفي الوعد ده؟ وعبارة العنوان ونتيجة `check`. من `skills/search-demand`.
  **G0 مش بيعدي من غيرها.**

## قواعد صارمة
1. **فكرة واحدة.** لو الجملة فيها "وكمان" → فكرتين، وواحدة تطلع.
2. **مفيش مكان افتراضي.** المكان جزء من الإحساس.
3. **الملابس/العلامة المميزة** لكل شخصية قبل أول صورة.
4. **٣ خطافات، واحد بيختار.** مش خطاف واحد وخلاص.

## القوالب
`templates/brief.template.json`

## السكيلز
- `skills/viral-mechanics` — الانتشار وآلياته.
- `skills/attention-and-hooks` — أول ٣ ثواني، الفجوة، الإيقاع.
- `skills/search-demand` — الأهل بيدوروا على إيه فعلاً، ومنه موضوع القصة وعبارة العنوان. `pull_search_demand.py` جوه نفس المجلد.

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
