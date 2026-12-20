---
name: arabic-ai-voice-pronunciation
description: Make Arabic AI voice (Egyptian dialect first, MSA when chosen) pronounce correctly and naturally — selective tashkeel, dialect-as-spoken spelling, numbers/names expansion, pronunciation lexicon, engine-specific controls (ElevenLabs, Gemini TTS, Azure ar-EG, Google Chirp), and a transcribe-back verification gate before any Arabic voice ships. MANDATORY beside emotional-voice-storytelling and arabic-video-typography for every Arabic VO/dialogue/ad/documentary. One Arabic quality system: this skill owns what is heard, arabic-video-typography owns what is read.
---

# Arabic AI Voice Pronunciation — النطق العربي الصح من غير تكلّف

User order 2026-12-15: Arabic speech must come out correct; tashkeel
matters, but full tashkeel makes it overdone/robotic. Study the best
YouTube creators on Arabic + AI, build the skill, put it in every video
repo. Companion: `arabic-video-typography` (what is read). Together =
**the Arabic Quality System**: one script, two renderings, one gate.

**Honesty law:** no engine guarantees 100% correct Arabic pronunciation.
Anyone claiming it is selling. What we guarantee is a measurable loop:
prepare → generate → transcribe back → diff → fix only the failed words
→ regenerate only failed lines → human listen. Ship only when the gate
in §8 passes. Report the measured score, never "100%".

## 1. The core insight — two scripts, always

Never send the caption script to the voice engine. Keep two synchronized
files per video:

| File | Purpose | Spelling |
|---|---|---|
| `voice.txt` (TTS phonetic script) | fed to the engine only | written as spoken: dialect spelling, selective tashkeel, numbers as words |
| `captions.srt` (on-screen) | burned/uploaded captions | correct standard spelling, clean punctuation, no phonetic hacks |

Every pronunciation hack lives in `voice.txt` only. The viewer never
sees ينطأ or أُدّامك; the viewer reads ينطق وقدامك. Typography rules
for the caption file: `arabic-video-typography`.

## 2. Selective tashkeel — the precision tool, not the default

Arabic hides short vowels; the engine guesses them from context and
sometimes lands on a different real word (عِلْم knowledge vs عَلَم flag;
كَتَبَ he wrote vs كُتُب books). Full tashkeel forces formal MSA
pronunciation, stiffens rhythm, can confuse engines trained mostly on
undiacritized text, and every mark is a billed character.

Rules:
1. **Mark only where the reading can change**: ambiguous words, names
   (people/places/brands), rare/technical terms, minimal pairs, and
   words a previous take misread. Partial marking is the norm.
2. **Shadda is the highest-value mark** in dialect: it carries meaning
   engines miss (علّم teach vs علم know; قدّام in front). Mark shadda
   on dialect words that need it even when vowels stay unmarked.
3. **Case endings (إعراب) only in MSA register** and only where the
   ending is actually pronounced; in Egyptian dialect, final-vowel
   marks make it sound like a news bulletin — omit.
4. **Never auto-tashkeel the whole script blindly.** Automatic
   diacritizers still err on roughly 1 in 5 words (harder sets worse),
   and each error is spoken confidently. If used, human-review every
   marked word that carries meaning.
5. **Escalation ladder per failed word**: (a) add the one critical
   mark → (b) full tashkeel on that word only → (c) respell as spoken
   → (d) pronunciation-dictionary alias / SSML phoneme → (e) rephrase
   the line. Stop at the first rung that passes the gate.

## 3. Dialect-as-spoken spelling (Egyptian first)

Engines are trained mostly on MSA; dialect text in standard spelling
gets read with MSA phonetics. In `voice.txt` only:

- **قاف عامية → همزة** in everyday words: قدامك→أُدّامك، فوق→فوء،
  ورق→ورأ، حقيقية→حئيئية، دلوقتي stays دلوقتي (test; some voices
  already soften it). **Protect learned/MSA words** where Egyptians
  keep the qaf: قرار، قانون، تقنية، دقة، القاهرة — keep ق + light
  tashkeel so the engine does not soften them.
- **جيم مصرية** is /g/ (جمل = gamal). Egyptian voices usually know;
  MSA voices say /dʒ/. If wrong: respell with گ only if the engine
  supports it, else switch voice/engine — test, don't assume.
- **ذ/ث/ظ in dialect** often surface as د/ت/ض (ذهب→دهب، ثانية→تانية).
  Spell as spoken when the character would say it that way.
- **Write the dialect word, not the MSA synonym**: عايز، كده، أوي،
  علشان، لسه، برضه. A dialect voice reading MSA vocabulary sounds
  dubbed; an MSA voice reading dialect spelling sounds broken. Match
  script register to voice register — decide both before writing.
- **Elongation for emphasis sparingly**: واااي works; every word
  stretched reads as shouting. Max one stretched word per line.

## 4. Numbers, money, dates, names, Latin words

- **Numbers as spoken words, always**, in dialect form: 130 جنيه →
  مية وتلاتين جنيه; 20 ثانية → عشرين ثانية; 4:30 → أربعة ونص;
  phone/OTP digit-by-digit with commas. Arabic number grammar
  (gender, counted noun) is exactly what engines get wrong.
- **Percent/currency/units spelled**: 50% → خمسين في المية.
- **Names get tashkeel + lexicon entry** on first use: معاذ رشدي
  حجازي، ميباتندو، ميبابل — brand names are pronunciation assets;
  lock them in the lexicon (§6) and reuse verbatim forever.
- **Latin words**: test both ways. Keep Latin script (AI, Flow) when
  the voice handles code-switching; respell in Arabic (إيه آي) when it
  doesn't. One convention per video, decided by a 5-second test take.
- **Abbreviations expanded**: د. → دكتور, م. → متر where meant.

## 5. Breath, punctuation, line length

- One breath per line: **6–10 words per line** for dialect ads;
  short sentences beat long ones. If you can't say it in one breath,
  the engine will fake the breath in the wrong place.
- Punctuation is the pause control: ، short pause, . full stop,
  … hesitation/weight, — interruption, ؟ rising question. Arabic
  punctuation (، ؛ ؟) in captions; engines accept either — test.
- Generate **line by line / scene by scene**, never one giant block:
  failed lines regenerate alone, good takes are kept, and prosody
  stays controllable. Stitch with 80–150ms gaps, not zero.
- Emotion/direction goes in the engine's style field or audio tags,
  **never inside the spoken text** (it will be read aloud or distort
  pronunciation). Emotional arc itself: `emotional-voice-storytelling`.

## 6. Pronunciation lexicon — the compounding asset

Maintain `pronunciation-lexicon.tsv` per channel/brand:
`written form | voice.txt form | IPA (optional) | engine notes | verified take`.
Seed entries: ميباتندو، ميبابل، الحاج محمود، أم يوسف، معاذ، بصائر،
كلوزا. Every misread word that gets fixed enters the lexicon the same
day; every new script is checked against it before generation. This is
how pronunciation quality compounds instead of resetting per video.

## 7. Engine specifics (verify current docs before production)

- **ElevenLabs**: dialect comes from the voice, language from the
  text — pick a voice recorded in Egyptian Arabic, audition 3–4 with a
  real line. Pronunciation dictionaries (alias form; IPA needs newer
  models). v3/v4: punctuation + audio tags, no SSML break; v2 models
  accept break tags. Stability mid for ads; too low = drift/misreads,
  too high = flat. Free tier = no commercial licence.
- **Gemini TTS (AI Studio)**: style/scene instructions carry dialect
  + persona + pace ("Egyptian Arabic, Cairo dialect, warm neighbor,
  unhurried"); keep directions out of the spoken text. Strong at
  instruction-following; test numbers/names explicitly.
- **Azure Speech ar-EG** (Salma/Shakir): true Egyptian locale +
  SSML `<phoneme alphabet="ipa">`, `<sub alias>`, custom lexicon,
  `<say-as>`. The most deterministic control; voice can sound more
  formal — best when correctness beats emotion.
- **Google Cloud Chirp 3 HD**: SSML subset incl. `<phoneme>`, `<sub>`,
  custom pronunciations (IPA/X-SAMPA); ar-XA is MSA-leaning.
- **Arabic-first tools** (Lahajati/Vocla class): dialect control is
  the selling point; verify licence, stability and export before
  building a pipeline on them.
- **Voice cloning** carries accent from the reference recording and
  fixes dialect identity, but word-level pronunciation is still
  guessed — §§2–6 still apply. Clone only your own voice or with
  documented consent; disclose AI voice.

## 8. Verification gate — transcribe back, then decide

No Arabic voice ships on vibes. For every take:
1. **ASR round-trip**: transcribe the generated audio (Whisper /
   Gemini transcribe / Azure STT, ar-EG where available).
2. **Diff** transcript vs intended `captions.srt` text (normalize:
   strip tashkeel, unify ة/ه and ي/ى only for scoring, expand digits).
   Score word accuracy; list every substituted word.
3. **Pass bar**: zero meaning-changing errors (names, numbers, brand,
   negation, CTA) and ≥95% word accuracy on the round-trip
   `[ASSUMPTION — house bar, tighten with data]`. ASR itself errs, so
   a flagged word gets a human listen before it counts as failure.
4. **Human listen** of first 3 seconds + every flagged word + final
   line, on phone speaker, before montage. Garbled/non-Arabic speech
   in any second = reject the take, not the video.
5. Fix via §2 ladder, regenerate **only failed lines**, re-run gate.
   Log fixes into the lexicon (§6).

## 9. Before/after examples (voice.txt form)

| Intended (captions) | Weak voice.txt | Fixed voice.txt | Why |
|---|---|---|---|
| التعب من قلة النوم موجود | التعب من قلة النوم موجود | التَّعَب من قِلّة النوم موجود | shadda + قلة vocalized; meaning locked |
| بصحى تعبانة قبل ما اليوم يبدأ | بصحى تعبانة قبل ما اليوم يبدأ | بَصْحى تعبانة... قبل ما اليوم يبدأ | first vowel + breath pause |
| ابعتها لأبوك اللي بيقول أنا تمام وهو ماسك ركبته | same | ابعتها لأبوك، اللي بيقول أنا تمام... وهو ماسك رُكبته | breath lines + ركبة vowel |
| العلبة بـ130 جنيه | العلبة بـ130 جنيه | العلبة بمية وتلاتين جنيه | number as spoken |
| قدامك دقيقة واحدة | قدامك دقيقة واحدة | أُدّامك دئيئة واحدة | qaf→hamza dialect spelling (voice.txt only) |
| لسه فيّا حيل يا ولاد | لسه فيا حيل يا ولاد | لسه فيّا حيل يا ولاد | shadda carries the word |
| طاقتي رجعت لعيالي | same | طاقتي رجعت... لعيالي | pause = emotional beat |

## 10. Checklist (copy into every Arabic production)

- [ ] Register decided: Egyptian dialect / MSA; voice matches register
- [ ] `voice.txt` and `captions.srt` separated; hacks only in voice.txt
- [ ] Selective tashkeel: ambiguous words, names, shadda where needed
- [ ] Dialect spelling applied; learned qaf words protected
- [ ] Numbers/money/dates/percent as spoken words
- [ ] Lexicon checked; new names added
- [ ] Lines 6–10 words; punctuation = breath plan
- [ ] Direction in style field/tags, not in spoken text
- [ ] Test take of hardest line before full generation
- [ ] ASR round-trip diff passed; zero meaning-changing errors
- [ ] Human listen: first 3s, flagged words, last line, phone speaker
- [ ] Fixes logged to lexicon; score reported honestly

## Sources studied (2026-12-15)

YouTube creators (descriptions/chapters inspected, essence distilled,
nothing copied): Jarrab Tech — ElevenLabs Arabic test, Egyptian/Gulf,
with/without tashkeel, numbers/English names, 3 voices
(youtube.com/watch?v=SV6_sHb3Nbg); OSHA Ai — ElevenLabs + Google AI
Studio, partial vs full tashkeel, dialect trials
(youtube.com/watch?v=2q7tpz_UlSM); الذكاء العربي — professional AI
voiceover, script-to-be-spoken, foreign words/numbers
(youtube.com/watch?v=Eo4jLgWOqHk); Ayman Ghazaly — realistic AI voice,
punctuation/diacritics/settings (youtube.com/watch?v=VTCNlKqFwIE);
Google AI Studio Arabic TTS tutorial — scene/context, emotional tags
(youtube.com/watch?v=e9I21hO8ax0); 5 free Arabic TTS tools incl.
Azure (youtube.com/watch?v=C6fBOwZr2rc); Arabic voice in Google AI
Studio — style instructions + smart tashkeel
(youtube.com/shorts/gCd1G2seyuw); Eleven v4 complete Arabic guide,
dialects incl. Egyptian (youtube.com/watch?v=kJzqH_43FFg). Prior
creator study: Gamal Farag Abdel Nasser (Facebook reel, 2026-12-14) —
write as you speak, 6–10 word breaths, light tashkeel, comment gate.

Technical/practitioner: AIWizard — Egyptian/Gulf pronunciation fixes,
two-script split, qaf matrix; The AI City — 4-tool Arabic test
(ElevenLabs/Lahajati/Gemini/Fish); FutureMindAI — ElevenLabs Arabic
prep sheet; Samar/8frame/NOBE — selective tashkeel, character cost,
numbers as words; Microsoft Learn — Azure SSML phonemes ar-EG;
Google Cloud — Chirp SSML/custom pronunciations; Moknah research
summary — partial diacritization, CATT error rates; XTTS Arabic
stress test — full/partial synthetic tashkeel gave no stable gain
over raw text, unseen pause tokens catastrophic (use only controls
the engine was trained/documented for).

Evidence grades: engine docs and measured tests (a); creator consensus
across independent channels (b); single-creator claims (c) — test on
our lines before trusting.

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill-Climb Contract

Core mechanics: [skills/bounded-hill-climbing/SKILL.md](../../../skills/bounded-hill-climbing/SKILL.md). Apply them to **arabic-ai-voice-pronunciation** — Make Arabic AI voice Egyptian dialect first, MSA when chosen pronounce correctly and naturally — selective tashkeel, dialect-as-spoken spelling, numbers/names expansion, pronunciation lexicon, engine-specific controls El
- **Candidates:** generate diverse voice/audio candidates differing by performer/voice, emotion direction, pace, pause map, music/SFX, and mix; screen cheaply before expensive production/judging.
- **Objective (frozen before scoring):** intelligibility 30, emotion fit 25, dialect/pronunciation 20, rhythm 15, mix/loudness 10.
- **Hard gates:** Egyptian dialect where required; no meaning-changing pronunciation error; gender/character match; no music unless ordered/appropriate.
- **Evidence:** hardest-line audition, transcribe-back, loudness/true-peak, first-3s and closing listen; proposer and judge stay separate where feasible, with blind randomised pairwise finalists for subjective choices.
- **Budget:** micro = 3 candidates, beam 2, 1 refinement + 1 final round; standard = 5–8 screened to beam 3, max 2 refinement rounds here + max 3 final-whole rounds; deep only by explicit owner order with a written cap.
- **Refinement:** keep a diverse beam/Pareto set, change one lever at a time (declare coupled surfaces), accept only improvement above evaluator noise with no hard-gate/guardrail regression, and revert losers.
- **Stop:** target reached, 2 no-keep rounds, marginal gain inside noise/below threshold, evaluator disagreement dominates, or time/cost/render cap reached; one bounded bold jump only if budget remains.
- **Final whole:** check voice against picture beats, captions, emotion arc, and ending; then run the repo final-whole climb before ship/publish.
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
