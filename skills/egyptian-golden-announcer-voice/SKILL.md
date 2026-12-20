---
name: egyptian-golden-announcer-voice
description: Egyptian TV/ad golden announcer voice for ads, promos, explainers and brand films — deep resonant male authority without shouting, Cairo dialect as spoken, announcer pacing/pauses/emphasis, selective tashkeel and phonetic spelling for TTS, emotion arc, audition and transcribe-back gate. MANDATORY with arabic-ai-voice-pronunciation + emotional-voice-storytelling whenever user asks golden voice, announcer, TV ad voice, strong male Arabic VO, or viral Egyptian ad delivery.
---

# Egyptian Golden Announcer Voice — صوت المعلّق الذهبي المصري

User order 2026-12-17: analyse the people who voice strong/viral Egyptian
TV ads, learn *why* the voice lands, save it as a reusable skill, and apply
it — not merely pick a deep TTS voice and call it golden.

Companions (one system, three owners):
- `arabic-ai-voice-pronunciation` owns correct heard Arabic.
- `emotional-voice-storytelling` owns the feeling arc beat by beat.
- **This skill owns announcer performance**: authority, cadence, pause,
  emphasis, register, and the final brand landing.

## 1. What “golden” actually is

Golden is not maximum bass. It is **controlled authority the ear trusts**:

| Trait | Golden announcer | Failure mode |
|---|---|---|
| Pitch | Low-mid chest register, stable; drops slightly at verdicts | Forced bass / pitch-shifted monster |
| Resonance | Warm, round vowels, clear consonant attacks | Muddy, swallowed endings |
| Pace | Deliberate but alive; details move, verdicts slow | One flat speed, or rushed breathlessness |
| Pauses | Placed before numbers, turns, brand and payoff | Random gaps or no breath at all |
| Emphasis | ONE word per sentence, by pause + length + clarity | Shouting / stressing everything |
| Dialect | Cairo Egyptian as spoken, light formal words kept clean | Fusha bulletin or caricature slang |
| Emotion | Confidence with a smile; concern, then relief | Announcer grin over every line |
| Ending | Pitch settles down; brand + slogan land like a seal | Upward, unfinished, salesy tail |

The viral mechanism is memorability, not volume: a recognisable cadence,
a repeatable phrase shape, contrast (fast setup → slow verdict), and a
final line the listener can imitate. Voice is a fingerprint; keep one
voice + cadence per brand long enough to be recognised.

## 2. The announcer cadence (the core pattern)

Write and direct in **breath groups**, not paragraphs:

1. **Hook (0–3s):** short, concrete, already moving. Name the person or
   problem; no greeting, no throat-clearing.
2. **Escalation:** parallel short clauses with rising stakes. Numbers get
   their own beat: `قال: ... اتنين مليون.` Each number lands separately.
3. **Turn:** a real pause before the contradiction/question. Silence is
   the drumroll; do not fill it with music or filler.
4. **Explanation:** slightly quicker, clean, teacherly — authority comes
   from clarity, not loudness.
5. **Proof/list:** even rhythm, each item separated by a comma-beat;
   accelerate only if the picture accelerates.
6. **Verdict/brand:** slowest line in the piece. Pause → brand alone →
   slogan in two halves with the second half lower and final.

Pace guide `[ASSUMPTION — tune per film]`: Arabic announcer delivery
about 120–150 words/min overall; hook and lists toward the top, verdict
and brand well below it. Contrast is mandatory: if every line has the
same pace, the take fails even if the voice is beautiful.

## 3. Emphasis without shouting

- Mark **one emphasis word per sentence** in the direction sheet.
- Emphasise by, in order: (1) short pause before it, (2) slight vowel
  lengthening, (3) cleaner consonants, (4) small pitch drop for trust
  or rise for surprise. Volume is the last tool, never the first.
- Numbers, brand, negation (`مش`, `ما...ش`) and the payoff verb are the
  usual emphasis candidates. Emphasising the brand in every line kills
  the offer; save full weight for the final landing.
- A question rises; a verdict falls. If the final slogan rises, retake.

## 4. Egyptian register for TTS (voice.txt only)

Follow `arabic-ai-voice-pronunciation` fully; announcer additions:

- Write as a Cairene announcer speaks: `عايزة، كده، أوي، لسه، برضه،
  عشان، إزاي، دلوقتي`. Keep learned words clean (`قرار، تقنية، لجنة،
  قيمة`) — authority needs some formal spine inside the dialect.
- **Selective tashkeel only**: names/brands, shadda that carries meaning,
  ambiguous vowels. Full tashkeel turns the announcer into a newsreader.
  Examples: `شُقّة جِدّتها`, `بصّ للسقف`, `مُقيِّم`, `موحّدة`, `البَنا`,
  `ما يألّفش`, `يتفتح تاني`.
- Numbers as spoken words, each isolated by punctuation:
  `اتنين مليون. خمسة. سبعة! ستة ونص.`
- Punctuation is the score: `،` short beat, `.` full stop, `...`
  held suspense before a reveal (max ~2 per 30s or it becomes parody),
  `؟` rising question, `!` one rationed peak.
- One stretched word maximum per line, and only the emphasis word.
- Direction (deep, confident, smiling) goes in voice choice/settings,
  never inside spoken text.

## 5. Emotion arc for a trust ad

Default arc: **curiosity → disbelief → concern → clarity → confidence**.
Intensity rises to one peak at the contradiction or proof, then settles;
the brand line is calm certainty, not the loudest line. Concern is low
and close; relief opens the vowels and slows down. Never perform
“excitement” over a trust/finance/government message — Egyptians read
that as selling, and selling kills trust.

## 6. Audition protocol (never choose by label)

1. Shortlist 4–8 deep/resonant male voices; labels like “announcer” or
   “very deep” are hypotheses, not evidence.
2. Same hardest test line for all: a name, a family word, three numbers,
   a brand, and the slogan (e.g. Sara/grandmother/2-5-7/brand/slogan).
3. Score: Egyptian plausibility, consonant clarity, number separation,
   pause obedience, final-line settle, absence of foreign accent bleed.
4. Transcribe-back every audition; reject meaning-changing errors.
5. Pick clarity + cadence over raw depth. A slightly lighter voice that
   lands every word beats a booming voice that swallows endings.

## 7. Production rules

- Generate scene/beat by beat, never one flat block; keep good takes.
- Fit each beat to its picture slot by writing shorter lines first;
  time-stretch ≤ ~1.15× only as rescue, never pitch-shift for “gold”.
- No music unless ordered; if present, duck under voice and never fill
  the pre-verdict pause.
- Loudness about −16 LUFS, true peak ≤ −1.5 dBTP `[house target]`;
  check on a phone speaker — golden must survive a small speaker.
- Disclose AI voice where required; clone only with documented consent.

## 8. Verification gate

Ship only when all pass:
- [ ] Transcribe-back: zero meaning-changing errors (names, numbers,
      brand, negation, slogan); ASR artefacts flagged, not hidden.
- [ ] First 3 seconds hook without greeting; numbers separated.
- [ ] One emphasis word per sentence; verdict pitch falls.
- [ ] Pace contrast audible: setup moves, brand lands slow.
- [ ] Egyptian register consistent; no fusha bulletin drift.
- [ ] Human listen: first line, peak, final line, phone speaker.

## 9. Worked pattern (QIMA, 2026-12-17)

`دي سارة... وسارة عايزة تبيع شُقّة جِدّتها. سألت أول سمسار، قال:
اتنين مليون. التاني قال: خمسة. والتالت بصّ للسقف شوية... وقال: سبعة!
وعشان خاطرك... ستة ونص.` → escalation by separated numbers, suspense
pause before the absurd price, then explanation quickens, and the close
slows to a seal: `مُقيِّم. السعر مش كلمة... السعر ليه أصل.`

## Sources / evidence

Practitioner consensus (b): Arabic voiceover craft guides on rhythm,
pauses, one-word emphasis, pitch-drop trust, write-for-the-ear and
selective tashkeel (ahmadshawqi.com/794; felseka-academy.com/blog/word-stress;
filseka.net radio-ad guide; awsan.pro professional voiceover guide;
takalam.net natural Arabic AI voiceover; symplysis.com natural Arabic
AI voiceover tips — accessed 2026-12-17). House measurements (a for our
pipeline): audition + transcribe-back results logged per production.
No claim that any voice guarantees virality; cadence raises memorability,
distribution still decides reach.

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill-Climb Contract

Core mechanics: [skills/bounded-hill-climbing/SKILL.md](../bounded-hill-climbing/SKILL.md). Apply them to **egyptian-golden-announcer-voice** — Egyptian TV/ad golden announcer voice for ads, promos, explainers and brand films — deep resonant male authority without shouting, Cairo dialect as spoken, announcer pacing/pauses/emphasis, selective tashkeel and phoneti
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
