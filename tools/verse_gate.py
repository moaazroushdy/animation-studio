#!/usr/bin/env python3
"""verse_gate.py: بوابة الآيات والأحاديث في الـ spec. أي إنتاج فيه آية لازم يعدّي منها.

    python3 tools/verse_gate.py spec.json [--assets assets/verses] [--stem mix.versestem.wav]

الـ spec بيحتاج:
  "verses": [{"ref":"5:11","start_s":12.0,"caption":{"text":"...","frames":[a,b]},
              "duck_db":14,"time_stretch":false}]
  "credits": ["تلاوة الشيخ مشاري بن راشد العفاسي", ...]
  "hadith":  [{"text":"...","source":"الكتاب والرقم","url":"...","audio":"none"}]   (اختياري)
بيفحص: الملف والـ meta، النص مطابق حرف بحرف لنص الـ API، الكابشن بيغطي مدة التلاوة كلها،
ما فيش تمطيط ولا موسيقى خلفية، الأمبيانس متخفّض ≥١٢dB، ما فيش راوي بيتكلم فوق الآية أو بيقراها،
الاعتماد موجود، والـ stem (لو اتدّى) صوته مطابق للأصل. الأحاديث: مصدر إلزامي وما تتقراش بصوت الراوي.
الخروج: 0 عدّى، 1 اترفض، 2 مدخل غلط.
"""
import json, sys, argparse, pathlib, hashlib, re, subprocess
import numpy as np

CREDIT_KEY = "العفاسي"
DIAC = re.compile(r'[\u0610-\u061A\u064B-\u065F\u0670\u06D6-\u06ED\u0640]')


def skel(t):
    """هيكل الحروف: من غير مسافات ولا ألف، وة=ت: عشان الرسم العثماني والإملائي يتطابقوا."""
    return norm(t).replace(' ', '').replace('ا', '').replace('ة', 'ت')


def norm(t):
    t = DIAC.sub('', t)
    t = t.replace('ٱ', 'ا').replace('أ', 'ا').replace('إ', 'ا').replace('آ', 'ا').replace('ى', 'ي')
    return re.sub(r'\s+', ' ', t).strip()


def decode(path, sr=44100):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(path), '-ac', '1', '-ar', str(sr), '-f', 's16le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768


def check(spec, assets, stem=None):
    errs = []
    fps = spec.get('fps', 30)
    total_s = spec['shots'][-1]['frames'][1] / fps
    assets = pathlib.Path(assets)
    verses = spec.get('verses', [])
    credits = ' '.join(spec.get('credits', []))
    if verses and CREDIT_KEY not in credits:
        errs.append("الاعتماد ناقص: لازم 'تلاوة الشيخ مشاري بن راشد العفاسي' في credits (وتظهر في الـ end card)")
    for v in verses:
        ref = v['ref']
        s, a = [int(x) for x in ref.split(':')]
        base = assets / f"{s:03d}{a:03d}"
        mp3, js = base.with_suffix('.mp3'), base.with_suffix('.json')
        if not js.exists():
            errs.append(f"{ref}: ملف الـ meta {js.name} مش موجود. شغّل tools/ayah_audio.py {ref}")
            continue
        meta = json.loads(js.read_text(encoding='utf-8'))
        if meta.get('audio_edition') != 'ar.alafasy' or not meta.get('md5_matches_everyayah_list'):
            errs.append(f"{ref}: الـ meta مش من إصدار العفاسي المتحقق منه")
        if mp3.exists():
            if hashlib.sha256(mp3.read_bytes()).hexdigest() != meta['sha256']:
                errs.append(f"{ref}: ملف الصوت اتغيّر عن اللي اتحقق منه (sha256)")
        else:
            errs.append(f"{ref}: ملف الصوت {mp3.name} مش موجود (نزّله بـ ayah_audio.py، مش بيتحط في الريبو)")
        d = meta['duration_s']
        st = v['start_s']
        if st + d > total_s + 0.01:
            errs.append(f"{ref}: التلاوة ({st}+{d:.1f}s) بتعدّي نهاية الفيلم {total_s:.1f}s: ما تتقصّش")
        cap = v.get('caption', {})
        if cap.get('text') != meta['text']:
            errs.append(f"{ref}: نص الكابشن مش مطابق حرف بحرف لنص الـ API (بالتشكيل). انسخه من الـ meta")
        try:
            f0, f1 = cap['frames']
            if f0 > st * fps + 3 or f1 < (st + d) * fps - 3:
                errs.append(f"{ref}: الكابشن [{f0},{f1}] لازم يغطي التلاوة كلها [{st*fps:.0f},{(st+d)*fps:.0f}]")
        except KeyError:
            errs.append(f"{ref}: caption.frames ناقص")
        if v.get('time_stretch', False) or v.get('pitch_shift', False) or v.get('loop', False):
            errs.append(f"{ref}: ممنوع تمطيط أو تغيير جين أو تكرار صوت الآية")
        if v.get('role', 'recitation') != 'recitation':
            errs.append(f"{ref}: الآية دور 'recitation' بس، مش موسيقى خلفية")
        if v.get('duck_db', 0) < 12:
            errs.append(f"{ref}: duck_db={v.get('duck_db',0)} أقل من ١٢dB للأمبيانس")
        w0, w1 = st, st + d
        for sh in spec['shots']:
            a0, a1 = sh['frames'][0] / fps, sh['frames'][1] / fps
            if a0 < w1 and a1 > w0:
                if sh.get('voice'):
                    errs.append(f"{ref}: اللقطة {sh['id']} فيها كلام شخصيات/راوي فوق وقت التلاوة")
                for sn in sh.get('sound', []):
                    if str(sn.get('cue', '')).startswith('music') or sn.get('role') == 'music':
                        errs.append(f"{ref}: موسيقى في اللقطة {sh['id']} أثناء التلاوة")
        vflat = skel(meta['text'])
        for sh in spec['shots']:
            for l in sh.get('voice', []):
                words = norm(l['text']).split()
                for i in range(len(words) - 3):
                    if skel(' '.join(words[i:i + 4])) in vflat:
                        errs.append(f"{ref}: سطر الراوي/الشخصية في {sh['id']} بيقرا جزء من الآية. الآية بصوت العفاسي بس")
                        break
        if stem and mp3.exists():
            try:
                orig = decode(mp3)
                mix = decode(stem)
                o = int(round(st * 44100))
                seg = mix[o:o + len(orig)]
                if len(seg) < len(orig) * 0.98:
                    errs.append(f"{ref}: الـ stem أقصر من التلاوة")
                else:
                    n = min(len(seg), len(orig))
                    err = float(np.abs(seg[:n] - orig[:n]).max())
                    if err > 0.02:
                        errs.append(f"{ref}: صوت الآية في الـ stem مختلف عن الأصل (أقصى فرق {err:.3f}): تمطيط أو إزاحة أو تعديل")
            except Exception as e:
                errs.append(f"{ref}: ما قدرتش أقارن الـ stem: {e}")
    for h in spec.get('hadith', []):
        if not h.get('source') or not h.get('url'):
            errs.append("حديث من غير مصدر/رابط: ممنوع")
        if h.get('audio', 'none') != 'none':
            errs.append("الحديث ما بيتقراش بصوت الراوي الافتراضي: audio لازم 'none' (نص على الشاشة) أو تسجيل بشري معتمد بقرار صاحب المشروع")
    return errs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('spec')
    ap.add_argument('--assets', default='assets/verses')
    ap.add_argument('--stem')
    a = ap.parse_args()
    try:
        spec = json.load(open(a.spec, encoding='utf-8'))
        errs = check(spec, a.assets, a.stem)
    except Exception as e:
        print('مدخل غلط:', repr(e))
        return 2
    if errs:
        print(f'REFUSED: {len(errs)} خطأ')
        for e in errs:
            print('  ✗', e)
        return 1
    n = len(spec.get('verses', []))
    print(f'PASSED: {n} آية: الصوت والنص والكابشن والاعتماد والتخفيض تمام. (راجع بالأذن والعين، والتلاوة مراجعة بشرية إلزامية.)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
