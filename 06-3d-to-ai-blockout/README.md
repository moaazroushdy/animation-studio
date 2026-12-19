# ٠٦ · block-out 3D ← توليد موجّه

**الفكرة (من Reallusion AI Studio):** نثبّت 3D أولاً، بعدين التوليد بيتبع. ده اللي بيحل ثبات الشخصية.

## الخطوات
```bash
python3 tools/blockout.py examples/blockout/nono-s4.blockout.json --out examples/blockout/out
```
بيطلع: `layout.png` (للعرض)، `depth.png`، `edges.png`، `pose.png` — صور تحكم للقطة.

بعدها:
```
tools image edit --reference-images [شيت الشخصية, layout.png] --prompt "..."
```

## اللي بيشتغل هنا النهاردة
| الحاجة | الحالة |
|---|---|
| block-out 2D بعمق/حواف/pose (`tools/blockout.py`) | ✅ شغّال |
| شيت شخصية (`tools image create`) | ✅ شغّال |
| توليد لقطة من شيت + layout (`tools image edit` smart) | ✅ شغّال (تعديل موجّه، **مش ControlNet**) |
| ControlNet depth/pose حقيقي، ComfyUI، Blender | ❌ مش متاح هنا (مفيش GPU/torch/Blender) |
| Reallusion AI Studio (فيديو موجّه بالـ 3D) | ❌ خدمة سحابية مدفوعة |
| فيديو من صورة | ❌ مفيش موديل فيديو في السلسلة |

**التفاصيل والمصادر:** `skills/3d-to-ai-pipeline/SKILL.md`

## مثال محفوظ
`examples/blockout/` فيه block-out للقطتين ٤ و٧ من اسكتش ٠١ + الصور الناتجة + شيت الشخصية.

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
