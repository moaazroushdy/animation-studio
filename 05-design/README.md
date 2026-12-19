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
