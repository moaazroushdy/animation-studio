# Arabic Voice Pipeline Gate — بوابة الصوت العربي (إلزامية)

الصوت العربي المشوّه = **فيتو**: الفيديو مرفوض مهما كان سكوره. لا نشر ولا صرف إعلاني.

## السكيلز الملزمة
- `skills/egyptian-golden-announcer-voice/SKILL.md` — سلطة هادية، مش باس مصطنع
- `skills/arabic-ai-voice-pronunciation/SKILL.md` — نطق مصري صح
- `skills/emotional-voice-storytelling/SKILL.md` — الصوت بيحسّ وهو بيحكي

## المراحل
1. **سكريبت:** مجموعات نَفَس، تشكيل انتقائي على الكلمات الملتبسة بس، أرقام منفصلة منطوقة، كلمة تأكيد واحدة في الجملة، وقفة قبل الحسم/البراند، طبقة بتنزل في الختام.
2. **أوديشن:** أصعب سطر يتسمع ويتوافق عليه قبل توليد الباقي.
3. **توليد (Flow/TTS):** حوار مصري أصلي باتجاه صوتي مكتوب (سن/نبرة/قرب ميك/عاطفة/وقفات) — ممنوع pitch-shift نهائيًا.
4. **Transcribe-back:** تفريغ الصوت ومقارنته بالنص؛ أي كلمة غلط أو لهجة مش مصرية = إعادة توليد.
5. **QC/جيت:** سمعة كاملة + فحص كابشن عربي سليم؛ فشل أي بند = فيتو.
6. **نشر:** لا نشر بصوت لم يجتز البوابة.

## Flow Native Dialogue Template
`Spoken Egyptian Arabic dialogue, young Egyptian male ~30, deep warm slightly hoarse close-mic voice, natural Cairo dialect, controlled authority not forced bass, one emphasis word per sentence, pause before the verdict, pitch falls at close, NO pitch-shift. Line: «...» Emotion: ... Emphasis: ...`
