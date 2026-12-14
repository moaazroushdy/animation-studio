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
