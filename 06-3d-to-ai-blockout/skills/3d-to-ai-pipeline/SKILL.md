---
name: 3d-to-ai-pipeline
description: "خطوة الـ 3D-to-AI زي ما Reallusion AI Studio بتعملها: تثبيت الشخصية والوضعية والكاميرا والإضاءة في 3D أولاً، بعدين توليد موجّه بالـ block-out. مع تشيك ليست، وأدوات، وقائمة صريحة بإيه اللي يشتغل عندنا النهاردة وإيه اللي محتاج برنامج 3D أو خدمة مدفوعة. حمّله في كل لقطة قبل التوليد."
---
# من 3D لـ AI: تثبيت قبل التوليد

**القاعدة:** ما بنولّدش صورة من prompt ونتمنى. بنحط **block-out** (مجسّمات بسيطة: الشخصية، الوضعية، الكاميرا، العدسة، الإضاءة، المكان) وبعدين التوليد بيتبع الـ block-out. ده اللي بيحل مشكلة **ثبات الشخصية**.

## ١. إزاي Reallusion AI Studio بتعملها (المصدر اللي بنكمّل عليه)
- الخطوات المنشورة (v1.1.3): A) **AI Actors** — شيت شخصية متعدد الزوايا عشان الثبات، ولو معاك 3D من Character Creator / iClone بتحوّله AI Actor. B) **صور**: من الـ 3D viewport أو نص أو تعديل. C) **فيديو**: من الـ 3D viewport، أو إطار أول/أول+آخر، أو مراجع، أو **Smart Shot Boards**. D) **Talking Actors** (TTS/استنساخ صوت/صوت مسجّل). E) **Upscale**. https://manual.reallusion.com/ai-studio/workflow.htm
- الموقع الرسمي: "3D-Guided AI Image & Video Gen" — تحكّم في الكاميرا من الـ 3D، ومكتبة ٣D previs، و"AI Actors" بتحافظ على الهوية، و٥٠٠٠+ أصل 3D جاهز. https://ai.reallusion.com/ai-studio
- **حاجات مهمة نعرفها:** الخدمة **سحابية** ومبنية على خطط ونقاط (AI Points)، وفي خطة مجانية. https://ai.reallusion.com/plans.html و https://manual.reallusion.com/ai-studio/ui/account-setting.htm — و"الاستخدام التجاري غير المقيّد" في خطط مدفوعة. **يعني ده مش حاجة بنشغّلها محلياً.**
- **اللي بناخده منها بالظبط:** الترتيب (3D أولاً ← توليد موجّه) + **شيت الشخصية كمرجع** + **previz للكاميرا** + **إطار أول/آخر** للحركة. ده اللي بنطبّقه، مش نبدأ من الصفر.

## ٢. التقنية اللي ورا "التوليد الموجّه"
| الأداة | اللي بتعمله | المصدر |
|---|---|---|
| **ControlNet** | بتضيف تحكّم مكاني (عمق depth، حواف canny، وضعية pose/openpose...) على موديل نص-لصورة. بتنسخ بلوكات الموديل الأصلي لنسخة "مقفولة" ونسخة "بتتدرّب". | Zhang, Rao & Agrawala 2023, https://arxiv.org/abs/2302.05543 |
| **IP-Adapter** | بتخلّي **صورة** تبقى prompt جنب النص، فتحافظ على هوية الشخصية. | Ye et al. 2023, https://arxiv.org/abs/2308.06721 |
| **LoRA** | تدريب خفيف بيعدّل الموديل عشان يتعلم ستايل/شخصية. | Hu et al. 2021, https://arxiv.org/abs/2106.09685 |
| **Blender → depth ControlNet** | block-out بسيط في Blender ← مخرج عمق ← ControlNet ← رندر نهائي. | https://tenitsky.com/guides/blockout-to-render-blender-stable-diffusion/ |
| **ComfyUI ControlNet** | preprocessors للعمق والحواف والوضعية، وربط الموديلات. | https://docs.comfy.org/tutorials/controlnet/controlnet |

## ٣. التشيك ليست (كل لقطة)
- [ ] **شيت الشخصية** معتمد ومحدّث في `04-character-bible/`.
- [ ] **block-out** مكتوب كـ JSON في `examples/blockout/` (الشخصية، الوضعية، الكاميرا، العدسة، الإضاءة، المكان).
- [ ] **صور التحكم** متولّدة: `layout.png` (للعرض/المراجعة)، `depth.png`، `edges.png`، `pose.png`.
- [ ] **الكاميرا والعدسة** مكتوبين (مثلاً 35mm) ومطابقين للقطة اللي قبلها في نفس المشهد.
- [ ] **الإضاءة** مكتوبة (اتجاه المفتاح، ارتفاع، نعومة) وثابتة في المشهد.
- [ ] **التوليد** بياخد (شيت + block-out + prompt) ويطلّع صورة واحدة.
- [ ] **مراجعة بصرية بالعين**: الشخصية هي هي؟ الوضعية زي الـ block-out؟ الإضاءة زي المكتوب؟
- [ ] **لو الشخصية اتغيّرت**: نرفض ونعيد، مش نقبل "قريب كفاية".
- [ ] اللقطة النهائية بتتسجّل مع بصمة (hash) الصور اللي اتولدت منها.

## ٤. إيه اللي بنقدر نشغّله **النهاردة** في المكان ده (بصراحة)
| الحاجة | حالتها هنا |
|---|---|
| `tools/blockout.py` (block-out 2D بعمق + حواف + pose) | **شغّال ومُختبَر** — بيولّد صور تحكم من JSON. مش 3D حقيقي: مجسّمات بترتيب العمق (painter's algorithm)، مفيش عدسة ولا ظلال حقيقية. |
| شيت الشخصية من `tools image create` | **شغّال ومُختبَر** (شيت نونو/توتة في `examples/blockout/`). |
| توليد اللقطة من (شيت + layout) بـ `tools image edit` (smart) | **شغّال ومُختبَر على لقطتين.** ده **تعديل موجّه بـ prompt ومرجع صور**، **مش ControlNet**: مفيش ضمان بيكسل-لبيكسل على الوضعية. النتيجة بقت قريبة جداً في التجربتين، لكن ده مش قياس. |
| ControlNet depth/pose/canny حقيقي | **مش متاح هنا**: مفيش GPU، مفيش torch، مفيش ComfyUI/A1111، ومفيش Blender (bpy مش بينتظم). محتاج جهاز بـ GPU أو خدمة. |
| Reallusion AI Studio (3D-guided video, talking actors) | **مش متاح هنا**: خدمة سحابية بخطط مدفوعة، ومحتاج حساب و3D assets من CC/iClone. |
| فيديو من صورة (image-to-video) | **مش متاح هنا**: مفيش موديل فيديو في السلسلة. الحركة في استوديونا بتيجي من **الـ animatic والرندر**، مش من فيديو مولّد. |
| ffmpeg (تحويل، مونتاج، فحص حركة/صوت) | **شغّال**. |

## ٥. حدود لازم تتقال
- **الصور المولّدة بتحاكي شكل بيكسار، مش أنيميشن 3D حقيقي.** أي حد بيقرا الريبو لازم يعرف ده.
- block-out 2D بيحل **الوضعية والتكوين**، مش بيحل **الالتفاف الحقيقي** (لو الشخصية لفّت، الـ block-out لازم يتعمله من الأول).
- ثبات الشخصية في التجربتين كان كويس لأن المرجع **شيت واحد**؛ مش ضمانة على ١٠٠ لقطة من غير مراجعة.

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill-Climb Contract

Core mechanics: [skills/bounded-hill-climbing/SKILL.md](../../../skills/bounded-hill-climbing/SKILL.md). Apply them to **3d-to-ai-pipeline** — "خطوة الـ 3D-to-AI زي ما Reallusion AI Studio بتعملها: تثبيت الشخصية والوضعية والكاميرا والإضاءة في 3D أولاً، بعدين توليد موجّه بالـ block-out. مع تشيك ليست، وأدوات، وقائمة صريحة بإيه اللي يشتغل عندنا النهاردة وإيه اللي
- **Candidates:** generate diverse art/visual candidates differing by silhouette, composition, palette, lighting, camera, pose, and motion language; screen cheaply before expensive production/judging.
- **Objective (frozen before scoring):** beauty/appeal 25, story clarity 25, character consistency 20, motion readability 15, production feasibility 15.
- **Hard gates:** no crude placeholder as final; character/style locks preserved; anatomy/hands/text checked; safe zones respected.
- **Evidence:** contact sheet, character/style lock comparison, motion strip, mobile-size review, blind pairwise; proposer and judge stay separate where feasible, with blind randomised pairwise finalists for subjective choices.
- **Budget:** micro = 3 candidates, beam 2, 1 refinement + 1 final round; standard = 5–8 screened to beam 3, max 2 refinement rounds here + max 3 final-whole rounds; deep only by explicit owner order with a written cap.
- **Refinement:** keep a diverse beam/Pareto set, change one lever at a time (declare coupled surfaces), accept only improvement above evaluator noise with no hard-gate/guardrail regression, and revert losers.
- **Stop:** target reached, 2 no-keep rounds, marginal gain inside noise/below threshold, evaluator disagreement dominates, or time/cost/render cap reached; one bounded bold jump only if budget remains.
- **Final whole:** judge art inside the timed sequence with voice, captions, and platform UI; then run the repo final-whole climb before ship/publish.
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
