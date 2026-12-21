# البوابات: إيه معنى "موافق عليه" في كل خطوة

الخط الواحد: **فكرة ← قصة ← مراقبة ← مراجعة ← تصميم ← block-out ← صوت ← حركة/مونتاج ← بناء ← QA ← نشر.**
كل بوابة ليها **سؤال واحد**، و**دليل مكتوب**، و**آمر واحد**. "تمام" من غير دليل = مش موافق عليه.

| البوابة | السؤال | مين بيوافق | الدليل المطلوب | الرفض |
|---|---|---|---|---|
| **G0 فكرة** | فكرة واحدة بجملة واحدة، وقيمتها واضحة؟ | المنتج/صاحب المشروع | `brief.json` فيه `one_line` + `virtue` + `age_band` + `refrain` + `demand` (من `skills/search-demand`، وفيه `pulled_at` ونتيجة `check`) | جملة فيها "وكمان" = فكرتين |
| **G1 قصة** | القصة بتحكي الوسط بين طرفين وتخلي الطفل يحس بالنتيجة؟ | مراقب القصة + صاحب المشروع | `episode.spec.json` + `story_check.py PASSED` + `sketch.md` | `story_check` رافض، أو مفيش `consequence`، أو فيه وعظ |
| **G2 تصميم** | الشخصية تتعرّف عليها في لحظة وتفضل هي هي؟ | مدير التصميم | شيت شخصية معتمد + `character-bible` مكتمل + فحص تباين ≥٣:١ | السيلويت مش مقروء، أو الألوان بتخبط |
| **G3 animatic** | القصة بتشتغل بالصوت المؤقت والوقت الحقيقي؟ | مراقب القصة | animatic + `animation_gate.py PASSED` + `story_check.py PASSED` | لقطة > الحد، مفيش سكتة، مفيش منعطف |
| **G4 صوت** | كل شخصية ليها صوت، والراوي مش مسطّح، والآية بصوت العفاسي؟ | مدير الصوت | `voice_check.py PASSED` + `verse_gate.py PASSED` (لو فيه آية) | صوت واحد، آية بصوت راوي، تخفيض ناقص |
| **G5 QA** | الملف الناتج بيتفرج عليه من غير ما نفكر فيه؟ | QA | `motion_check.py PASSED` + كل بنود `qa-gate` مسجّلة بأرقام | إطارات متجمدة، صوت مسطّح، كابشن مش مقروء |
| **G6 نشر** | العنوان والوصف والصورة صادقين؟ | صاحب المشروع | `10-release/pack.md` + الاعتمادات | عنوان بيوعد بحاجة مش موجودة |

## اللي **مش** بوابة
- الذوق الشخصي في لون أو شكل: بيتناقش في G2، مش بيفضّل حد.
- "الملف اتولد" مش دليل. الدليل هو **رقم اتقاس**.

## Fine-Arts Character Drawing wiring (2026-12-17)
Skill: `skills/fine-arts-character-drawing/SKILL.md` — user conditional order ("ولو طلعت حلوة حطها فى البايبلاين بتاع كل الفيديو ريبوز واعمل كومييت"), condition MET: v3 character art passed the beauty rubric (Sami avg ~8.8, Leila ~8.9; appeal/anatomy/silhouette/expression/color/consistency all ≥8). **Character-art QC gate — mandatory whenever a film/explainer has drawn or generated characters, before render/publish:** the character sheet is scored on the beauty rubric (appeal / anatomy / silhouette / expression / color / consistency), **avg ≥8 and no axis <7**, else regenerate/rework — no publish below the bar. **Kindergarten Figure ban:** crude code-drawn figures are banned as final art; generated/painted art at the beauty bar is mandatory (code may composite, rig and animate approved art, never originate final character drawing below the bar). Never lowers existing rules.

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
