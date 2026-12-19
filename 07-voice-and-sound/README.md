# ٠٧ · الصوت (G4)

## الخطوات
1. `voice/lines.json`: كل سطر بمتكلم + انفعال + طاقة (١-٥).
2. كاستينج: ≥٢ أصوات بفرق ≥٣ نصف نغمة أو ≥٢٠ كلمة/دقيقة (`animation_gate`).
3. تسجيل/توليد كل صوت لوحده.
4. `python3 tools/voice_check.py voice.wav --lines lines.json` — لازم يعدّي.
5. **لو فيه آية:** `tools/ayah_audio.py` ← `tools/mix_verse.py` ← `tools/verse_gate.py` (خطوة إلزامية، `skills/quran-and-hadith`).
6. الأمبيانس بيتولّد أو مرخّص؛ بيتخفّض تحت الكلام وتحت الآية.

## السكيلز
- `skills/voice-casting-and-narration`
- `skills/emotional-voice-storytelling` — الصوت بيحسّ وهو بيحكي: قوس مشاعر لكل نبضة + ورقة توجيه صوت (إلزامي في السكريبت والصوت)
- `skills/quran-and-hadith`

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
