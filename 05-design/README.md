# ٠٥ · التصميم والإخراج الفني (G2)

**المطلوب قبل التوليد:** شيت شخصية معتمد + `look.json`.

## الخطوات
1. املأ `04-character-bible/TEMPLATE.md` لكل شخصية.
2. ولّد **شيت شخصية** (زوايا + تعبيرات) بـ `tools image create`. اعتمده أو ارفضه.
3. اكتب `look.json`: الخلفية، لون الشخصية الأساسي، ≤٥ ألوان مميزة، الإضاءة، العدسة، عمق الميدان.
4. شغّل `python3 tools/animation_gate.py spec.json` — بيرفض لو التباين <٣:١ أو الألوان >٥.
5. اختبر الألوان بعمى الألوان (deuteranopia/protanopia) قبل الموافقة.

## السكيلز
- `skills/character-design-art-direction`
- `skills/kids-colour`
- `skills/fine-arts-character-drawing` (بوابة جمال الشخصية: rubric avg ≥8، ولا محور <7، وحظر Kindergarten Figure)

## المستهدف البصري
Pixar-like: إضاءة سينمائية دافية، ألوان مشبعة ناعمة، أشكال مدوّرة، وجوه معبّرة، عمق ميدان ضحل. **الصور المولّدة بتقرّب، مش 3D حقيقي.**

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
