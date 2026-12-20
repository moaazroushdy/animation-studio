---
name: audience-persona-per-video
description: One audience persona sheet per video/ad BEFORE scripting — who exactly, generation, dialect/language that works with them, pain/desire/objections, words that work and words to avoid, named share recipient, where they watch and what makes them swipe. Feeds viral-probability-gate persona-fit score (15 pts) and hook sentence writing. MANDATORY in ads-legendary pipeline and every video repo; no script without a persona sheet. Evidence-labelled (a) platform/academic, (b) industry data, (c) practitioner heuristic.
---

# Audience Persona Per Video — برسونا لكل فيديو

User order 2026-12-15: "اعملي سكل البرسونا ودي بتتكتب لكل فيديو لوحده:
انت مستهدف مين وايه الكلام اللي بينفع معاه والجيل دوت ايه اللي ينفع
معاه" — professional accuracy, because a wrong persona makes the right
sentence fail. Recommendation is personal per viewer (a): the same pacing
wins for motivational-story viewers and dies for medical-explainer
viewers. "Who is this for?" comes before "how fast do we cut?"

## 1. Rules
1. **One primary persona per video.** A video for everyone is for no one;
   secondary audiences may benefit but never steer the sentence.
2. **Written before the script**, from evidence where possible (comments,
   analytics demographics, doctor/patient reality, competitor audiences),
   assumptions labelled (c) until data replaces them.
3. **Let the wrong viewer leave early** (Kallaway, c): tricking them
   poisons distribution; a clear Frame 0 that repels the wrong audience
   raises VVSA among the right one.
4. **Dialect is the audience's real speech, not borrowed slang.** No
   evidence that imitating Gen-Z slang raises performance (b); clarity +
   true dialect + simplicity win. 63% of under-30s prefer captions even
   in their own language (YouGov 2023, b) — captions default for youth;
   older/medical audiences: natural Egyptian dialect, calmer pace,
   larger captions (arabic-video-typography), persona fit beats trend.
5. **Paid ≠ organic persona.** How Brands Grow (Sharp, a/b): paid reach
   grows brands through light buyers; do not over-narrow paid targeting
   to the persona — persona steers creative, broad delivery finds buyers.
   Creative is ~47% of ad sales lift (Nielsen Catalina, b): the persona
   sheet is where that 47% is won.

## 2. Persona sheet template (copy per video)
`templates/persona-sheet.md` — fill every field; empty field = gate fail.

- **Who:** age band + generation, gender if relevant, place (governorate/
  village/city, country), job/life stage, income band if it changes words.
- **Generation lens:** what this generation trusts, fears, mocks; media
  habits (platform, sound on/off, caption use, session length); reference
  world (who they quote, what they grew up with).
- **Pain (their words):** the exact sentence they say to themselves at
  2am. **Desire:** the scene they want to live. **Objections:** why they
  would not believe/buy/act — answered inside the video, not after.
- **Language that works:** dialect level (Egyptian عامية / فصحى مبسطة /
  English), sentence length, reading level (~grade 5 for Shorts, c),
  words/phrases they use, **words to avoid** (too formal, too slang,
  medical terms unexplained, foreign brand mispronunciations).
- **Hook sentence test:** write the first sentence AS the persona would
  say the problem; if they would never say it, rewrite.
- **Named share recipient:** "ابعتها لـ___ اللي ___" — one specific
  person-type in their life (Berger STEPPS: social currency + practical
  value + emotion, a/b; Meta sends-per-reach, a).
- **Swipe triggers:** what makes THIS persona swipe in 1s (slow intro,
  wrong dialect, lecture tone, giant product, fake claim).
- **Trust proof they accept:** doctor, neighbour story, numbers, demo,
  religious/cultural frame — and proof they reject.
- **Watch context:** phone, muted?, night scroll?, WhatsApp forward?,
  search intent? → caption size, loudness, length decisions.
- **Success definition for this persona:** share / save / comment /
  clinic visit / purchase / subscribe — one primary.

## 3. Worked personas (our current lines, refine with data)
- **Mepatendo:** rural man 55–70, knees/stairs, dignity pain ("لسه فيّا
  حيل"), Egyptian عامية slow-clear, share recipient = his son/daughter
  ("ابعتها لأبوك اللي بيقول أنا تمام وهو ماسك ركبته"), swipe trigger =
  lecture tone or giant family-size box, trust = pharmacy + neighbour.
- **Mepapple:** mother 25–40, wakes exhausted, kids energy pain, warm
  عامية, share = sister ("ابعتها لأختك اللي بتصحى تعبانة"), trust =
  complete formula + price clarity 130 EGP, avoid cure claims.
- **EverydayMindanimation:** English-speaking 18–35 America/Europe,
  self-improvement, muted feed, captions on, share = friend who
  procrastinates, fingerprint + Basa'ir balance line, avoid lecture.
- **Doctor leads (B2B):** rising doctor 2–6 years, popular-area clinic,
  income/reputation pain, respectful professional Arabic, proof =
  patient demand not gifts, share = colleague in same specialty.

## 4. Gate integration
Persona sheet filed with the viral-probability-gate sheet; persona-fit
scored 0–10 ×1.5 weight with evidence lines (hook sentence quoted vs
persona words). Post-publish: compare actual audience demographics +
comments language vs sheet; update sheet library — personas are living
documents, recalibrated like the probability model.

## Sources (essence, own words)
Berger Contagious/STEPPS + Berger & Milkman (a/b); Meta sends-per-reach
(a); YouTube per-viewer satisfaction matching (a); Sharp How Brands Grow
(a/b); Nielsen Catalina creative share (b); YouGov caption preference
(b); Kallaway hook clarity/wrong-viewer (c); Hoyos reading level (c);
Heath Made to Stick — curse of knowledge, concrete language (b/c).

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill-Climb Contract

Core mechanics: [skills/bounded-hill-climbing/SKILL.md](../../../skills/bounded-hill-climbing/SKILL.md). Apply them to **audience-persona-per-video** — One audience persona sheet per video/ad BEFORE scripting — who exactly, generation, dialect/language that works with them, pain/desire/objections, words that work and words to avoid, named share recipient, where they wat
- **Candidates:** generate diverse audience/angle candidates differing by seed viewer, demand evidence, promise, format, and distribution surface; screen cheaply before expensive production/judging.
- **Objective (frozen before scoring):** seed fit 30, demand evidence 25, promise clarity 20, repeatability 15, measurement quality 10.
- **Hard gates:** exact seed declared; no borrowed/poisoned audience; no invented platform thresholds; calibrated claims only.
- **Evidence:** demand/reference evidence, seed sheet, packaging silent test, outcome ledger with minimum evidence; proposer and judge stay separate where feasible, with blind randomised pairwise finalists for subjective choices.
- **Budget:** micro = 3 candidates, beam 2, 1 refinement + 1 final round; standard = 5–8 screened to beam 3, max 2 refinement rounds here + max 3 final-whole rounds; deep only by explicit owner order with a written cap.
- **Refinement:** keep a diverse beam/Pareto set, change one lever at a time (declare coupled surfaces), accept only improvement above evaluator noise with no hard-gate/guardrail regression, and revert losers.
- **Stop:** target reached, 2 no-keep rounds, marginal gain inside noise/below threshold, evaluator disagreement dominates, or time/cost/render cap reached; one bounded bold jump only if budget remains.
- **Final whole:** compare outcomes by seed/format batch, not one noisy post; then run the repo final-whole climb before ship/publish.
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
