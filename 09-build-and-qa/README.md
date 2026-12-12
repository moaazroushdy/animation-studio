# ٠٩ · البناء والـ QA (G5)

## الترتيب
1. رندر اللقطات من الـ block-out المولّد.
2. مونتاج على الـ timeline في الـ spec (الإطارات هي المصدر).
3. مزج الصوت (`mix.wav`).
4. **الفحص:**
```bash
python3 tools/animation_gate.py  sketches/<dir>/episode.spec.json
python3 tools/story_check.py     sketches/<dir>/episode.spec.json
python3 tools/motion_check.py    film.mp4 --spec sketches/<dir>/episode.spec.json
python3 tools/voice_check.py     voice.wav --lines voice/lines.json
python3 tools/verse_gate.py      episode.spec.json --stem mix.versestem.wav   # لو فيه آية
```
5. سجّل النتيجة في `records/<film>-gate.md` بأرقام.

## السكيلز
- `skills/qa-gate`
- `skills/safety-and-ethics`

## الفشلان المرفوضان (دايماً أول فحصين)
1. **صور ثابتة من غير حركة.**
2. **راوي واحد مسطّح.**
