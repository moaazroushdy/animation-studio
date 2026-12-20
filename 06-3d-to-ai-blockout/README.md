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
