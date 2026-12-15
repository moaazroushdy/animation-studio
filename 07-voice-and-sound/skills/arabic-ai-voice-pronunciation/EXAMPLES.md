# Test lines — before/after (run before first production with any engine/voice)

Intended meaning is fixed; only `voice.txt` form changes. Generate each
pair, transcribe back, diff (SKILL.md §8), keep the winning form in the
pronunciation lexicon.

| # | Captions (screen) | voice.txt v1 (naive) | voice.txt v2 (prepared) | Failure it tests |
|---|---|---|---|---|
| 1 | التعب من قلة النوم موجود | التعب من قلة النوم موجود | التَّعَب من قِلّة النوم موجود | shadda/قلة misread |
| 2 | بصحى تعبانة قبل ما اليوم يبدأ | بصحى تعبانة قبل ما اليوم يبدأ | بَصْحى تعبانة... قبل ما اليوم يبدأ | first vowel, breath |
| 3 | العلبة بمية وتلاتين جنيه | العلبة بـ130 جنيه | العلبة بمية وتلاتين جنيه | number reading |
| 4 | قدامك دقيقة واحدة | قدامك دقيقة واحدة | أُدّامك دئيئة واحدة | dialect qaf |
| 5 | لسه فيّا حيل يا ولاد | لسه فيا حيل يا ولاد | لسه فيّا حيل يا ولاد | shadda meaning |
| 6 | ابعتها لأبوك اللي بيقول أنا تمام وهو ماسك ركبته | same, one line | ابعتها لأبوك، اللي بيقول أنا تمام... وهو ماسك رُكبته | breath lines |
| 7 | ميباتندو وميبابل من ميدل إيست فارما | same | ميباتندو وميبابل، من ميدل إيست فارما | brand names |
| 8 | العلم نور والجهل ظلام | العلم نور | العِلْم نور، والجهل ظلام | minimal pair علم |
| 9 | الساعة أربعة ونص العصر | الساعة 4:30 العصر | الساعة أربعة ونص العصر | time reading |
| 10 | طاقتي رجعت لعيالي | طاقتي رجعت لعيالي | طاقتي رجعت... لعيالي | emotional pause |

Pass bar: zero meaning-changing substitutions in ASR round-trip +
human listen (SKILL.md §8). Record engine, voice, settings, date and
score beside each kept form — pronunciation results are engine+voice
specific, never universal.
