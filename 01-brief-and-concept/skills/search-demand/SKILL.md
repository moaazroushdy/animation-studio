---
name: search-demand
description: Pull what parents in Egypt type into YouTube and Google when they look for stories for their children, then use it twice: to choose the story's subject at step ٠ (brief, gate G0), and to choose the phrase the title leads with at step ١٠ (release). Free, no key, dated. It owns the demand evidence. It does not own the story, the virtue, the look or the voice.
---

# Search demand — إيه اللي الأهل بيدوروا عليه

**Run it from the repo root:**

```
python3 01-brief-and-concept/skills/search-demand/pull_search_demand.py pull  --seed "قصص اطفال" --out 01-brief-and-concept/search-demand/<sketch>-2026-12-16.json
python3 01-brief-and-concept/skills/search-demand/pull_search_demand.py rank  --pull 01-brief-and-concept/search-demand/<sketch>-2026-12-16.json
python3 01-brief-and-concept/skills/search-demand/pull_search_demand.py check --pull 01-brief-and-concept/search-demand/<sketch>-2026-12-16.json --title "..."
```

**Where it sits.** Step ٠, the idea and the brief, gate **G0**: `brief.json` gains the `demand` block below, and G0 is not passed without it. Again at step ١٠, the release, for the phrase the title leads with.

**Artifact.** `01-brief-and-concept/search-demand/<sketch>-<YYYY-MM-DD>.json`, plus in `brief.json`:

```json
"demand": {
  "phrase": "<the pulled phrase this story is about>",
  "pull": "01-brief-and-concept/search-demand/<sketch>-2026-12-16.json",
  "pulled_at": "<copied from the file, never typed from memory>",
  "evidence": {"hits": 0, "best_position": 0, "in_eg_trends": false},
  "can_this_story_deliver_it": "<one line>",
  "title_phrase": "<the phrase the title leads with>",
  "check": "PASS: <the pulled phrase it matched>"
}
```

**A hypothesis that belongs in this lane, not in the others.** **[فرضية]** On YouTube Kids the feed browses more than it searches, so search demand is weaker evidence for a children's story than for a sales or motivation channel. The pull is still worth doing, because the person who searches is the parent and the person who reads the title is the parent, and the title is what the parent decides on. Register this in `research/SOURCES.md` as a hypothesis. Do not act as if it were measured, and do not use it as a reason to skip the pull.

**Seeds for this lane.** The parent's words, not the story's: `قصص اطفال`, `قصص قبل النوم`, `حواديت`, `قصص للاطفال ٣ سنين`, and the value the story stages (`الصبر للاطفال`). The virtue is the story's spine; it is not usually the phrase a parent types.

## 1. What this skill owns

Two decisions, and only these two.

- **Which episode to make.** Chosen from what people in Egypt are typing into YouTube and Google now, not from what we find interesting.
- **Which words the title leads with.** The phrase a viewer would type, taken from the same pull.

It sits upstream of the script. A topic nobody searches for cannot be rescued by a title, a hook, or a better first frame.

Evidence marks used throughout, as `studio-standard` defines them: **[مصدر]** measured or read from a named source with a date, **[ممارسة]** practitioner consensus, **[فرضية]** hypothesis, registered as unproven, never a gate threshold.

## 2. The limit, in the same place as the promise

**Keywords do not make a film get watched.** [مصدر - Closa Studio retention card for bWMD6wibkIM, read 16 Dec 2026]

On the channel's own numbers: the one film the feed served held **69.3%** of the people shown it. Every other film held between **2.9% and 29.2%**. Once someone was in, the films held an audience about equally: 0:13 average view duration on the film with 2.8K unique viewers and 0:13 on the one with 92 views. The gap between 6.8K and 92 was whether the opening second held, not the words in the title.

So what this skill buys: a better chance the subject is one somebody wants, and a name for it in words they already use. What it does not buy: a single extra second of watch time. The opening second is a separate, harder job, owned by `story-and-hook` and the shot and edit stages.

A brief that reads "this topic has demand, therefore it will travel" has learned the wrong lesson from this file. Write both sentences into the brief.

## 3. Sources, and which of them are measured

Nothing here gives Arabic search volume for free. Google's own volume lives in Keyword Planner behind an Ads account, and keywordtool.io and its peers sell the number. **This skill never prints a volume it did not read from a source, and never estimates one.** What it reports is what it did measure: that a phrase is completed by autocomplete, how many different seeds produced it, where it sat in the list, and whether it appeared in today's Trends for Egypt.

Tested on 16 December 2026, from this machine, with no account and no key:

| Source | What it gives | Key or account | Status 16 Dec 2026 | Scriptable |
|---|---|---|---|---|
| YouTube autocomplete, `suggestqueries.google.com` with `hl=ar&gl=EG` | the phrases people type into YouTube, in YouTube's own order | none | **works**, returned Arabic suggestions for every seed tried | **yes**, in `pull` |
| Google autocomplete, same endpoint with `client=firefox` | what people type into Google | none | **works** | **yes**, in `pull` |
| Google Trends daily RSS, `trends.google.com/trending/rss?geo=EG` | today's top searches in Egypt with approximate traffic bands | none | **works**, 10 items for EG on the day | **yes**, in `pull` |
| shawwayt.com/en/tools/keyword-finder | YouTube autocomplete per Arab country, filters (most searched / questions / long tail), CSV export | none | **run end to end, works**: 18 keywords for `اقناع العميل` in Egypt on 16 Dec 2026, no signup. The result lives in the URL (`?q=...&c=EG`), so a pull can be linked and reproduced. Its "strength" is described on the page as an estimate from suggestion rank and frequency, **not volume** | no API (`/api/kw` returns 404); a person runs it in a browser |
| ajebhom.com | Google / YouTube / Noon / Amazon suggestions, plus Google search volume | account for the numbers | **run end to end: words free, numbers paid**: 35 suggestions for `اقناع العميل` in Egypt on 16 Dec 2026 with no account, and volume, difficulty, CPC and 12-month trend each read "available with the subscription" | no API |
| kalimatmiftahia.com | Google / YouTube / Bing Arabic suggestions, Excel export | none claimed | page loads and claims live data with no signup; **not run end to end** | no documented endpoint |
| keywordautocomplete.com | autocomplete across Google / YouTube / Bing / Amazon, intent and clustering computed locally | none | page loads and states no paid keyword API needed; **not run end to end** | no documented endpoint |
| keywordtool.io/youtube | YouTube suggestions free; search volume and competition paid | paid for the numbers | page loads; **not run end to end** | no |

Read the third-party rows honestly, and read the difference between "page loads" and "run end to end". Two of the five were driven all the way through a search on 16 Dec 2026; three were only loaded, and a row that says "not run end to end" is not a claim that the tool works. What the two that were run established: the words are free everywhere, and **the numbers are the paid part**, on both of them, in their own wording. That is the same wall as keywordtool.io, and it is why this skill carries no volume.

Those tools are still worth a person's two minutes: shawwayt gives a country-scoped list with a CSV and a link that reproduces the pull, and that is faster than reading the script's JSON when the question is a quick one. None of them is allowed to become a dependency of the pipeline, because none of them is stable enough to be one. The three scriptable sources above are the core, and they need nothing but a network.

**Autocomplete is the right core.** It is not a sample or an estimate: it is the list the platform itself puts in front of a viewer as they type, in their own dialect, ordered by what people type most. It gives no volume, and it gives no demand for a phrase nobody types. That is the honest shape of the signal.

## 4. The method

1. **Write the seeds in the viewer's words.** Not the lesson's words, not ours. For a sales film: `اقناع العميل`, `ازاي ابيع`, `التعامل مع العميل`. For a values film: `الصبر`, `ازاي اصبر على الضغط`. Eight to fifteen seeds. A seed in our own vocabulary returns our own vocabulary back.
2. **Pull once, dated.** One file per decision, never a list passed around in chat.
3. **Rank for the topic.** Which phrase should this episode be about. Judgement, with evidence under it.
4. **Rank for the title.** Which phrase leads the title. A different question, from the same file.
5. **Record both in the artifact the next stage reads.** The phrase, the pull file, the date, and the reason.

## 5. The pull

```
python3 pull_search_demand.py pull \
  --seed "اقناع العميل" --seed "ازاي ابيع" --seed "التعامل مع العميل" \
  --geo EG --hl ar --out <where this repo keeps it>/2026-12-16-eg.json
```

- `--expand letters` adds a sweep of all 28 Arabic letters after each seed, 28 extra queries per seed. Use it when a seed is broad and the first pull comes back thin. Keep `--sleep` at 0.3 s or more; this is somebody else's endpoint.
- The file records `pulled_at`, every query, every source outcome, the trends rows, and a `failures` list.
- **A failed read is not absence.** Only `no-results` means the source answered and had nothing. `rate-limited`, `unreachable`, `timeout` and `layout-changed` establish nothing, and a pull that is mostly failures must be reported as a failed pull, not as "low demand".

## 6. Question one: which episode

```
python3 pull_search_demand.py rank --pull <file> --top 25
```

The table gives hits, best position, whether the phrase is in today's Egyptian trends, and a score. Five things decide the topic, and only two of them are in the table:

| Decides | Where it comes from |
|---|---|
| Is the phrase typed at all, and in how many contexts | `hits` and `best_position` |
| Is it live today in Egypt | the trends column |
| **Can this film deliver it** | judgement, written down |
| **Is it in the lane** | `studio-standard` and the brief |
| Does the promise survive the film's length | judgement, written down |

**The rule that outranks the score: a phrase the film cannot pay off is the wrong choice however high it ranks.** A title promises; the first frame has to start paying within a second. Picking `ازاي ابيع على امازون` for a 30-second film about closing on a time is a promise the film will break in its first second, and a broken promise costs more than a quiet topic.

So the brief names its phrase and writes one line on why the film can deliver it. If that line is hard to write, the topic is wrong, not the phrasing.

## 7. Question two: which phrase leads the title

Same file, different question. Question one chooses the subject; question two chooses the words.

The house title rule [ممارسة - from the studio's own read of a 16-subscriber channel that put the buyer's phrase first and took 212 views in two days against this channel's median of 4.7; one case, not a law]:

1. **The phrase someone types comes first**, in their words, not ours.
2. **The story comes second**, after a separator, as the curiosity half.
3. **Three Arabic hashtags at the end**, specific, not generic.
4. **The first line of the description repeats the phrase in the same words.** Same words, because the match is what the platform reads.

The subject phrase and the title phrase need not be the same. A film about a seller losing a deal can lead with `اقناع العميل`, and often should: the phrase that gets typed is rarely the phrase that describes the lesson.

## 8. The check, before anything is built on the phrase

```
python3 pull_search_demand.py check --pull <file> --title "اقناع العميل؟ الرد اللي بيقفل البيعة"
```

It prints the leading phrase, the pulled phrase it matched, the evidence behind that phrase, and PASS or FAIL. A title whose leading words are not in the pull is a guess, and the stage says so in its artifact rather than shipping it quietly. Arabic matching folds alef, yeh, teh marbuta, diacritics and Arabic-Indic digits, so a typographic difference does not fail a real match.

`check` proves the phrase was measured. It cannot prove the film delivers the phrase. That stays a written judgement in the brief.

## 9. What it must never do

- Print a search volume, or a number that looks like one, unless it was read from a named source on a named date.
- Hand over a keyword list with no pull date. An undated list is a guess by the time it is used. `rank` warns past 7 days.
- Treat a failed read as evidence of no demand.
- Put a phrase in the title the film does not deliver.
- Choose a topic from trends alone when the film cannot pay it off.
- Reuse a pull across films without saying which film it was taken for.
- Let a third-party site become a dependency. They are research tools for a person, not pipeline inputs.

## 10. Where the output goes

One pull file per decision, in the repo, dated in the name, committed with the artifact that used it. The brief stage reads the ranking for the topic; the package stage reads the same file for the title phrase. Neither stage writes the other's decision into the file.

## 11. What is not proven here

The claim this whole skill rests on, **that choosing a topic from search demand raises views on this channel**, is **[فرضية]**. It is registered as unproven in the repo's own register, and it is not a gate. It becomes [ممارسة] when a film chosen this way is measured against the channel's median, and not before.

The channel's stay-rate numbers in section 2 are [مصدر] for one film and one read. One film is one case.

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill-Climb Contract

Core mechanics: [skills/bounded-hill-climbing/SKILL.md](../../../skills/bounded-hill-climbing/SKILL.md). Apply them to **search-demand** — Pull what parents in Egypt type into YouTube and Google when they look for stories for their children, then use it twice: to choose the story's subject at step ٠ brief, gate G0, and to choose the phrase the title leads w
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
