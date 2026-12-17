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
