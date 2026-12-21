# Animation Studio — استوديو أنيميشن أطفال

خط إنتاج واحد لحكايات أطفال من **٣ لـ ١٠ سنين**: من فكرة، لقصة متوافق عليها، لتصميم، لـ block-out، لصوت، لحركة، لـ QA، لنشر. كل خطوة **سكيل**، وكل بوابة ليها **سؤال واحد** و**دليل مكتوب**.

مبني على تلات حاجات:
1. **انضباط المراحل والتسليم** من خط Closa (٣ خطافات مرشحة قبل أي كادر، مرجع واحد للصور، صوت قبل الـ beat grid، بوابة بتقيس الملف الناتج، مشاهدة على ٣٦٠px وبصوت مقفول وعلى سماعة موبايل).
2. **سكيلز الأطفال** اللي اتكتبت قبل كده (صوت، ألوان، إيقاع، أمان).
3. **أنواع السكيلز** من استوديو الستيكمان (ستوري، أتنشن، ديزاين، كوستيوم، إنتاج، سينماتوغرافي، إضاءة، لون وجرّيد، حركة، مونتاج، صوت، فويس-سينك، QA، ماركتنج، عوامل نجاح، تفكيك فيديو) — **معاد تعبئتها للأطفال، مش منسوخة**.

والأساس التقني: **3D-to-AI** زي ما Reallusion AI Studio بتعملها — نثبّت الوضعية والكاميرا والإضاءة في block-out الأول، وبعدين التوليد بيتبع. ده اللي بيحل ثبات الشخصية.

---

## الخط: إيه اللي بيحصل بالترتيب

```
٠ فكرة  →  ١ قصة  →  ٢ مراقبة  →  ٣ مراجعة  →  ٤ bible  →  ٥ تصميم
        →  ٦ block-out  →  ٧ صوت  →  ٨ حركة/مونتاج  →  ٩ بناء + QA  →  ١٠ نشر  →  retro
```

| # | الخطوة | المجلد | البوابة | إيه معنى "موافق عليه" |
|---|---|---|---|---|
| ٠ | الفكرة والـ brief | `01-brief-and-concept/` | **G0** | جملة واحدة (مين عايز إيه، وإيه اللي بيتغيّر)، فضيلة معرّفة كوسط بين طرفين، **٣ خطافات مرشحة** وواحد مختار بنوعه، مكان له سبب، refrain. لو الجملة فيها "وكمان" = فكرتين. |
| ١ | تأليف القصة | `02-story-authoring/` | — | `episode.spec.json` فيه هيكل "كان يا ما كان" الست جمل، رغبة/عيب/خطر، لقطة منعطف ليها `consequence`، سؤال وسكتة ≥١.٥ث، وهبوط هادي. **`story_check.py` لازم يعدّي.** |
| ٢ | مراقبة القصة | `02-story-supervision/` | — | ٣-٧ ملاحظات محددة على اللقطات، كل واحدة بسؤال للمؤلف (مش حل جاهز). المراقب ما بيكتبش القصة. |
| ٣ | مراجعة القصة | `03-story-review/` | **G1** | قرار مكتوب: موافق/بشروط/مرفوض. الموافقة إن القصة **بتعمل اللي وعدت بيه**، والأخلاق **متشافة** مش متقالة. أي خطبة = رفض. |
| ٤ | Character bible | `04-character-bible/` | — | ورقة لكل شخصية بأرقام مقاسة (نسب، ألوان بالكود، تعبيرات، صوت) ومصدر كل رقم. مفيش "TBD". |
| ٥ | التصميم والإخراج الفني | `05-design/` | **G2** | شيت شخصية معتمد + `look.json`: تباين ≥٣:١، ≤٥ ألوان مميزة، سيلويت يتقري، اختبار عمى ألوان. |
| ٦ | block-out 3D ← توليد موجّه | `06-3d-to-ai-blockout/` | — | كل لقطة ليها block-out (وضعية + كاميرا + عدسة + إضاءة + مكان) قبل التوليد، وصور التحكم (depth/edges/pose) متولّدة. |
| ٧ | الصوت | `07-voice-and-sound/` | **G4** | ≥٢ أصوات بفرق واضح، ≥٣ انفعالات، مدى طاقة ≥٢، مفيش ٣ أسطر بنفس الأداء. الآية بصوت **الشيخ مشاري راشد العفاسي** ومتحقق منها. |
| ٨ | الحركة والمونتاج | `08-motion-and-edit/` | — | جسم ← عين ← بوق، anticipation وhold وfollow-through، مفيش لقطة ساكنة، الكاميرا لوحدها مش حركة. |
| ٩ | البناء و QA | `09-build-and-qa/` | **G5** | كل فحص على **الملف الناتج** برقم: مفيش إطارات متجمدة، مفيش راوي مسطّح، كابشن مقروء، مشاهدة صامتة وسماعة موبايل. |
| ١٠ | النشر | `10-release/` | **G6** | عنوان ووصف وصورة مصغرة **صادقين**، اعتماد التلاوة ظاهر، إشارة للأهل. بعدها retro بأرقام المنصة. |

**التفاصيل:** `00-standard/GATES.md` (البوابات) و `00-standard/HANDOFF.md` (التسليم بين الخطوات).

---

## اللي جوه

### عشر اسكتشات جاهزة للإنتاج — `sketches/`
كل اسكتش: عنوان، **الخطاف في أول ثواني**، **المنعطف العاطفي**، **الهبوط الهادي**، السن، **فضيلة معرّفة كوسط بين طرفين**، أخلاق **بتتشاف مش بتتقال**، و **spec كامل بالإطارات والحركة والأصوات والكابشن**.

| # | العنوان | السن | الفضيلة |
|---|---|---|---|
| ٠١ | نونو والوردة اللي بتفتح | 3-6 | الصبر |
| ٠٢ | كورة سلمى الحمرا | 3-6 | الكرم |
| ٠٣ | دبدوب والكوبري الخشب | 3-6 | الشجاعة |
| ٠٤ | لولو والأصيص اللي اتكسر | 6-10 | الصدق |
| ٠٥ | غيومة الغضبانة | 3-6 | الحلم |
| ٠٦ | بامبو والكعكة الكبيرة | 3-6 | الاعتدال |
| ٠٧ | أرجوحة الدور | 6-10 | العدل |
| ٠٨ | حمزة وبرج العلب | 6-10 | التواضع |
| ٠٩ | الصندوق المقفول | 6-10 | الفضول الأمين |
| ١٠ | بوبو وليلة النجوم الهادية | 3-6 | القناعة والشكر |

كلهم عدّوا `story_check.py` و `animation_gate.py`. الفهرس: `sketches/INDEX.md`.

### السكيلز (كل واحدة SKILL.md بمصادرها)
| السكيل | فين | بيعمل إيه |
|---|---|---|
| `viral-mechanics` | `01-brief-and-concept/skills/` | الانتشار: العاطفة عالية الإثارة، STEPPS، MAYA، واقع المنصة |
| `attention-and-hooks` | `01-brief-and-concept/skills/` | أول ٣ ثواني، الفجوة المعرفية، الإيقاع، كسر النمط، منحنى الانتباه |
| `search-demand` | `01-brief-and-concept/skills/` | الأهل بيدوروا على إيه فعلاً (اقتراحات يوتيوب وجوجل + تريندز مصر، بتاريخ)؛ موضوع القصة وعبارة العنوان |
| `hollywood-story-craft` | `02-story-authoring/skills/` | إزاي بيكسار/ديزني بتبني: القصة الأول، البساطة، الجاذبية، story reel، Braintrust |
| `kids-story-structure` | `02-story-authoring/skills/` | بنية الحلقة القصيرة للأطفال |
| `masha-engagement-deconstruction` | `02-story-authoring/skills/` | تشريح ماشا والدب وميكانيكا الجذب + مواصفات الشخصية + تحويلها للقيم |
| `virtues-golden-mean` | `02-story-authoring/skills/` | جدول الفضائل كوسط بين طرفين، وإزاي تتعرض كنتيجة |
| `performance-and-emotion` | `02-story-authoring/skills/` | التمثيل: الجسم، العين، الحواجب، الوضعية، التوقيت، الـ hold، الجاذبية |
| `character-design-art-direction` | `05-design/skills/` | تصميم شخصية تتعرّف عليها في لحظة + شخصية تلعب ضدها + عالم + اتساق |
| `kids-colour` | `05-design/skills/` | ألوان ٣-٦ و٦-١٠، التباين، عمى الألوان |
| `3d-to-ai-pipeline` | `06-3d-to-ai-blockout/skills/` | block-out ← توليد موجّه، ControlNet/IP-Adapter، تشيك ليست، **وقائمة صريحة بإيه اللي شغّال النهاردة** |
| `voice-casting-and-narration` | `07-voice-and-sound/skills/` | كاستينج، الراوي، وفحص الصوت المسطّح |
| `quran-and-hadith` | `07-voice-and-sound/skills/` | الآية بصوت العفاسي، تحقق، تخفيض، اعتماد، حقوق |
| `qa-gate` | `09-build-and-qa/skills/` | بوابة الجودة بالفشلين المرفوضين |
| `safety-and-ethics` | `09-build-and-qa/skills/` | مفيش تخويف، مفيش إدمان مقصود |

### الأدوات (كلها مُختبَرة — `python3 tests/run_tests.py`)
| الأداة | بتعمل إيه |
|---|---|
| `tools/story_check.py` | بوابة القصة: هيكل، فضيلة، نتيجة، مفيش وعظ، مفيش تخويف |
| `tools/animation_gate.py` | بوابة الـ spec: **حركة** (مفيش لقطة كاميرا بس) + **أصوات** (مفيش راوي مسطّح) + قواعد الأطفال |
| `tools/kids_gate.py` | قواعد الأطفال: طول اللقطة، الخطاف، السكتة، التكرار، الوميض، الخاتمة |
| `tools/motion_check.py` | فحص الملف الناتج: إطارات متجمدة |
| `tools/voice_check.py` | فحص الصوت: انحراف النغمة، الفرق بين المتكلمين |
| `tools/blockout.py` | block-out من JSON: layout + depth + edges + pose |
| `tools/ayah_audio.py` | تنزيل آية العفاسي + تحقق من مصدرين + بصمة md5 |
| `tools/mix_verse.py` | تركيب التلاوة + تخفيض الأمبيانس (من غير أي تغيير في صوت التلاوة) |
| `tools/verse_gate.py` | بوابة الآيات والأحاديث |

```bash
python3 tests/run_tests.py          # ٣٣ اختبار
python3 sketches/build.py           # يولّد الـ specs و INDEX
```

---

## الشكل البصري المستهدف (ولازم يبقى واضح)
المستهدف: **Pixar-like** — إضاءة سينمائية دافية، ألوان مشبعة ناعمة، أشكال مدوّرة جذابة، وجوه معبّرة، عمق ميدان ضحل.

**الصور المولّدة بتقرّب من الشكل ده، مش أنيميشن 3D حقيقي.** مفيش موديل 3D ولا GPU هنا. اللي بيشتغل فعلاً:

| الحاجة | الحالة هنا |
|---|---|
| شيت شخصية + لقطة من (شيت + block-out) | ✅ شغّال (`tools image create` / `edit`) — مثالين في `examples/blockout/` |
| block-out بعمق/حواف/pose | ✅ شغّال (`tools/blockout.py`) — بس 2D بعمق، مش 3D حقيقي |
| ControlNet depth/pose، ComfyUI، Blender | ❌ محتاج جهاز بـ GPU |
| Reallusion AI Studio (فيديو موجّه بالـ 3D) | ❌ خدمة سحابية بخطط مدفوعة |
| فيديو من صورة | ❌ مفيش موديل فيديو في السلسلة |

**مثالين حقيقيين:** `examples/blockout/two-shots-contact.jpg` — لقطتين من اسكتش ٠١، نفس الشخصية، نفس الشيت، block-out مختلف. **اتنين مش عشرة: مش دليل إحصائي، دليل إن الطريقة بتشتغل.**

---

## الفشلان اللي الريبو ده اتبنى عشان يمنعهم
1. **صور ثابتة من غير حركة.** `animation_gate` بيرفض أي لقطة مفيهاش حركة شخصية (كاميرا بس = صورة ثابتة)، و`motion_check` بيمسك الإطارات المتجمدة في الملف الناتج.
2. **راوي واحد مسطّح.** `animation_gate` بيرفض أقل من صوتين أو أقل من ٣ انفعالات، و`voice_check` بيقيس النغمة في الملف الناتج.

---

## الآيات والأحاديث
أي آية **بصوت الشيخ مشاري بن راشد العفاسي**، مش بصوت الراوي. الملف بيتحقق من مصدرين + بصمة md5، والنص بيتعرض بالتشكيل، والأمبيانس بيتخفّض ≥١٢dB، والتلاوة **ما تتمططش ولا تتقص ولا تبقى موسيقى خلفية**. الخطوة دي في `07-voice-and-sound/` وبوابة `tools/verse_gate.py`.

**ملاحظة حقوق:** شروط alquran.cloud بتقول إن التلاوات حقوقها للتالين، والاستخدام الشخصي والتعليمي مسموح، لكن **المنتج التجاري ممكن التالي يطلب إزالته**. القرار لصاحب المشروع.

---

## اللي **مش** متحقق منه
في `research/UNVERIFIED.md`. أهمها: رقم "١ من ١٢" لعمى الألوان (مش مثبت في مصدر رسمي)، "أخطر مسلسل" لماشا (خبر من غير مصدر)، "إدمان ماشا" (مفيش تشخيص)، أرقام نسب ماشا (مفيش مصدر علني)، و"٢٢ قاعدة بيكسار" (دي نقاط Emma Coats الشخصية مش قواعد بيكسار الرسمية).

المصادر كلها في `research/SOURCES.md`، وكل قاعدة في السكيلز متعلّمة **[مصدر]** أو **[ممارسة]** أو **[فرضية]**.

## الترخيص
الكود والوثائق: MIT (`LICENSE`). الصور في `examples/` مولّدة للعرض. التلاوات مش في الريبو.

## Roblox Story System (added 2026-12-17)
Skill: `skills/roblox-story-system/SKILL.md` — channel brand kit + 4-niche formula library (In This Town / Huss Huss Huss / Stand / Karma), uniqueness engine, idea-prompt and upload-package rules. Pipeline: idea (niche+uniqueness gate) -> script (hook sentence 1, <=4 characters/places, seeable beats) -> packaging (5 counted titles, pinned comment) -> publish checklist. Gate additions never lower existing rules: hook <=3s, rule visible Frame 0, twist/callback ending, no "Roblox" in name/handle/logo.


## Closa Layers & Character Motion (2026-12-17)
Skill: `skills/closa-layers-character-motion/SKILL.md` — layered scenes (background/mid/character-rig/foreground-FX/text), parallax, rigged beat-synced character movement, professional drawing standard, Closa gold/black fingerprint leads, storytelling skills (roblox-story-system, animated-story-studio, viral-stickman-shorts, emotional-voice) employed per directing stage. Gate: layers+parallax+rig+beat-sync required.

## Fine-Arts Character Drawing wiring (2026-12-17)
Skill: `skills/fine-arts-character-drawing/SKILL.md` — user conditional order ("ولو طلعت حلوة حطها فى البايبلاين بتاع كل الفيديو ريبوز واعمل كومييت"), condition MET: v3 character art passed the beauty rubric (Sami avg ~8.8, Leila ~8.9; appeal/anatomy/silhouette/expression/color/consistency all ≥8). **Character-art QC gate — mandatory whenever a film/explainer has drawn or generated characters, before render/publish:** the character sheet is scored on the beauty rubric (appeal / anatomy / silhouette / expression / color / consistency), **avg ≥8 and no axis <7**, else regenerate/rework — no publish below the bar. **Kindergarten Figure ban:** crude code-drawn figures are banned as final art; generated/painted art at the beauty bar is mandatory (code may composite, rig and animate approved art, never originate final character drawing below the bar). Never lowers existing rules.


## Presentation Opening Gate (owner 2026-12-18)
Mandatory `presentation-opening-video`: first 2 seconds muted stranger knows topic+stakes+open question. No title/logo/agenda first. Gates G-OPEN-1..6.

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill Climbing — every stage + final whole

Core: [skills/bounded-hill-climbing/SKILL.md](skills/bounded-hill-climbing/SKILL.md). This repo uses bounded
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

## First-Time-Right Art (owner order 2026-12-19)
Mandatory before any art/visual production in this repo: read and apply
`docs/FIRST_TIME_RIGHT_ART.md` — style bible + proof frame, 5–8 art-direction
candidates screened to beam 3, blind pairwise finalists, beauty rubric
avg>=8/no axis<7, Docker-terminal golden anchor, no full render/build before
proof frame passes, predicted-vs-owner-verdict ledger. Openings: 5–8 candidates,
muted first-2s topic+stakes+open question. Every transition declares intentional
SFX or deliberate silence with reason in the SFX ledger; QC fails missing declarations.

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

## Motion-Graphics Style Clone (owner order 2026-12-19)

Reference-video style extraction lives at `skills/motion-graphics-style-clone/SKILL.md` (forensic Phase 1 -> reusable style package Phase 2 -> validation Phase 3). Pipeline rule: when the owner sends a reference video and asks for its style (انسخ الستايل / اعمل زي الفيديو ده), run this skill first — measure HEX palette, type %H, motion ms+easing/stagger/overshoot, scene table, parameterized templates — then produce inside this repo's pipeline. Viral Stage 0, bounded hill-climbing tournaments, proof frame, captions-artistry, Arabic RTL words-only, SFX per transition. Style only; never copyrighted characters/logos/music.

## Abdo Builds Things skills in this pipeline (owner order 2026-12-19)

Extracted by studying the Abdo Builds Things channel; canonical source: https://github.com/moaazroushdy/abdo-builds-things-skills (money figures there are the creator's claims pre-expenses, never profit promises). Invoke each skill at its pipeline stage, not as parked files:

- `skills/abdo-builds-things/code-cartoon-channel/SKILL.md` — idea/script stage: measured style + approved start frame + voice-first before any animation/render.
- `skills/abdo-builds-things/agent-qc-before-delivery/SKILL.md` — pre-delivery gate: contact sheet, reference comparison, invented-items file before owner sees output.
- `skills/abdo-builds-things/design-system-from-reference/SKILL.md` — style-lock/proof-frame stage: one reference image -> measured design system for every screen/scene.
- `skills/abdo-builds-things/content-money-math/SKILL.md` — Stage 0 greenlight: RPM/break-even after subscription+time before producing content.
- `skills/abdo-builds-things/ai-editing-chatcut/SKILL.md` — edit/montage stage: chat-driven editing, Arabic captions as motion graphics.

Hard gates stay: approved start/proof frame before render, agent QC before delivery, break-even math before production spend, no invented numbers.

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

<!-- text-placement-reel-2026-12-21 -->
## Text Placement — أماكن الكتابة (owner order 2026-12-21, reel عبدالرحمن خالد)
Mandatory at plan + QC via `07-voice-and-sound/skills/platform-text-safe-zones/SKILL.md` (all video repos EXCEPT explainer;
reel gave positions qualitatively, pixels = measured MASTER 1080x1920):
- TEXT HOOK at TOP: pill/banner x140-760, y300-420; 2-line hook may extend
  to y560 only if pill zone insufficient — declare which; never below eye line.
- EYE-LINE LOCK: eyes y≈640 (band y600-700, face y560-900), eye y within
  ±20px across cuts AND zoom/punch-in; zoom scales around the eye line.
- CAPTIONS lower-middle: x140-760, y990-1240, word-by-word synced.
- GREEN SAFE ZONE: MASTER x120-888, y288-1248 (below y840 x120-780).
- RED ERROR ZONE = HARD VETO / QC hard fail: top y<288, bottom y1248-1920,
  right rail x780-1080 below y840 — no text, no eyes/face-critical, no
  product-critical content there under any circumstances.
Source: https://www.facebook.com/reel/1546305397326050/ (2026-12-14 as shown).
