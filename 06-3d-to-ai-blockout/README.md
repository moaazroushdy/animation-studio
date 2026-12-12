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
